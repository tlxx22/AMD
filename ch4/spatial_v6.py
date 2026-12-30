"""Globalroute-v6: factorized all-node B and receiver/message-conditioned D.

No N*N allocation, graph support, forecast axis or batch mixing in production.
The implicit per-head relation is alpha @ beta, not softmax(QK.T).
"""
import torch
from torch import nn
from torch.nn import functional as F


def source_softmax(logits, available):
    """logits [B,H,R,N], mask [B,K,N]; finite guard BEFORE softmax."""
    legal = available[:, :, None, None, :]
    has_source = legal.any(-1, keepdim=True)
    scores = logits[:, None].expand(-1, available.shape[1], -1, -1, -1)
    guarded = torch.where(has_source, scores.masked_fill(~legal, -torch.inf), torch.zeros_like(scores))
    return torch.softmax(guarded, -1).masked_fill(~legal, 0)


class GlobalRouteSpatialResponse(nn.Module):
    def __init__(self, nodes, state_dim, seed=2024, *, self_only=False, static_response=False):
        super().__init__()
        if seed != 2024 or state_dim not in (20, 11, 9, 18, 10) or nodes < 1:
            raise ValueError('fixed v6 seed/profile/nodes')
        self.nodes, self.state_dim = nodes, state_dim
        self.self_only, self.static_response = self_only, static_response
        with torch.random.fork_rng(devices=[]):
            torch.random.default_generator.manual_seed(39028)
            self.history = nn.Linear(12 * (64 + state_dim + 1), 32)
            self.receiver_embedding = nn.Embedding(nodes, 16)
            self.source_embedding = nn.Embedding(nodes, 16)
            self.query = nn.Linear(48, 64, bias=False)
            self.key = nn.Linear(48, 64, bias=False)
            self.value = nn.Linear(64 + state_dim, 64, bias=False)
            self.condition = nn.Sequential(nn.Linear(144 + state_dim, 32), nn.GELU(), nn.Linear(32, 8), nn.Tanh())
            self.w0 = nn.Linear(64, 64, bias=False)
            self.left = nn.Linear(64, 8, bias=False)
            self.right = nn.Linear(8, 64, bias=False)
            self.output = nn.Linear(64, 64, bias=False)
            for module in self.modules():
                if isinstance(module, nn.Linear):
                    nn.init.xavier_uniform_(module.weight)
                    if module.bias is not None: nn.init.zeros_(module.bias)
            nn.init.normal_(self.receiver_embedding.weight, 0, .02)
            nn.init.normal_(self.source_embedding.weight, 0, .02)
            nn.init.eye_(self.w0.weight)
            nn.init.zeros_(self.output.weight)

    def inputs(self, s, c, available, node_indices):
        b, k, n, d = s.shape
        if (k, n, d) != (12, self.nodes, 64) or c.shape != (b, k, n, self.state_dim):
            raise ValueError('v6 stem/state shape')
        if available.shape != (b, k, n) or available.dtype != torch.bool:
            raise ValueError('target availability bool[B,12,N]')
        if not torch.isfinite(s).all() or not torch.isfinite(c).all():
            raise ValueError('finite processed hidden/state required')
        if node_indices is None: node_indices = torch.arange(n, device=s.device)
        if node_indices.shape != (n,) or node_indices.dtype != torch.long or not torch.equal(torch.sort(node_indices).values, torch.arange(n, device=s.device)):
            raise ValueError('node identity permutation required')
        return self.receiver_embedding(node_indices), self.source_embedding(node_indices)

    def relation(self, s, c, available, receiver, source):
        b, k, n, _ = s.shape
        summary_input = torch.cat((torch.where(available[..., None], s, torch.zeros_like(s)), c, available[..., None].to(s.dtype)), -1)
        summary = F.gelu(self.history(summary_input.permute(0, 2, 1, 3).reshape(b, n, -1)))
        q = self.query(torch.cat((summary, receiver[None].expand(b, -1, -1)), -1)).reshape(b, n, 4, 16)
        key = self.key(torch.cat((summary, source[None].expand(b, -1, -1)), -1)).reshape(b, n, 4, 16).permute(0, 2, 3, 1)
        return torch.softmax(q, -1), source_softmax(key, available)

    def aggregate(self, s, c, available, node_indices=None):
        receiver, source = self.inputs(s, c, available, node_indices)
        b, k, n, _ = s.shape
        # Evaluate each historical slice once; this avoids one long B*K*N
        # weight-gradient reduction across all k while preserving WV and FP32.
        value = torch.stack([self.value(torch.cat((s[:, ki], c[:, ki]), -1))
                             for ki in range(k)], 1).reshape(b, k, n, 4, 16)
        if self.self_only:
            message = value.reshape(b, k, n, 64)
        else:
            alpha, beta = self.relation(s, c, available, receiver, source)
            # Keep each k/head contraction separate; no flattening of k with value
            # channels in the distribute GEMM (also bounds its reverse reductions).
            context = torch.matmul(beta, value.permute(0, 1, 3, 2, 4))
            message = torch.matmul(alpha.permute(0, 2, 1, 3)[:, None], context)
            message = message.permute(0, 1, 3, 2, 4).reshape(b, k, n, 64)
        # Mask receiver separately; no claim that c is a full-variable validity mask.
        return message.masked_fill(~available[..., None], 0), receiver

    def forward(self, s, c, available, node_indices=None):
        message, receiver = self.aggregate(s, c, available, node_indices)
        response = self.w0(message)
        if not self.static_response:
            b, k, _, _ = s.shape
            gamma = self.condition(torch.cat((s, message, c, receiver[None, None].expand(b, k, -1, -1)), -1))
            response = response + self.right(self.left(message) * gamma)
        return self.output(response).masked_fill(~available[..., None], 0), available

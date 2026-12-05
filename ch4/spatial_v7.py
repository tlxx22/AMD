"""Context-read B; unchanged v6 collector, per-k WV, D and masking.

Full always builds the content-score graph, including at Wc=0. The explicit
no_context control invokes the unchanged v6 aggregate/relation path instead.
"""
import torch
from torch import nn
from torch.nn import functional as F
from .spatial_v6 import GlobalRouteSpatialResponse, source_softmax


class ContextReadSpatialResponse(GlobalRouteSpatialResponse):
    def __init__(self, nodes, state_dim, seed=2024, *, no_context=False, static_response=False):
        super().__init__(nodes, state_dim, seed, static_response=static_response)
        self.no_context = no_context
        # Public parameters and their order have already been initialized by v6.
        with torch.random.fork_rng(devices=[]):
            torch.random.default_generator.manual_seed(39029)
            self.context_query = nn.Linear(64 + state_dim, 64, bias=False)
            nn.init.zeros_(self.context_query.weight)

    def raw_relation(self, s, c, available, receiver, source):
        """Original receiver logits ell (not log softmax), and original beta."""
        b, k, n, _ = s.shape
        packed = torch.cat((torch.where(available[..., None], s, torch.zeros_like(s)),
                            c, available[..., None].to(s.dtype)), -1)
        summary = F.gelu(self.history(packed.permute(0, 2, 1, 3).reshape(b, n, -1)))
        ell = self.query(torch.cat((summary, receiver[None].expand(b, -1, -1)), -1)).reshape(b, n, 4, 16)
        key = self.key(torch.cat((summary, source[None].expand(b, -1, -1)), -1)).reshape(b, n, 4, 16).permute(0, 2, 3, 1)
        return ell, source_softmax(key, available)

    def distribute(self, ell, query, context):
        # [B,K,H,N,D] @ [B,K,H,D,R]; no N*N or forecast P dimension.
        score = ell.permute(0, 2, 1, 3)[:, None] + torch.matmul(
            query.permute(0, 1, 3, 2, 4), context.transpose(-1, -2)) / 4
        alpha = torch.softmax(score, -1)
        return torch.matmul(alpha, context), alpha

    def aggregate(self, s, c, available, node_indices=None):
        if self.no_context:
            return super().aggregate(s, c, available, node_indices)
        receiver, source = self.inputs(s, c, available, node_indices)
        b, k, n, _ = s.shape
        # Preserve v6's numerical repair: one WV projection per historical slice.
        value = torch.stack([self.value(torch.cat((s[:, ki], c[:, ki]), -1))
                             for ki in range(k)], 1).reshape(b, k, n, 4, 16)
        ell, beta = self.raw_relation(s, c, available, receiver, source)
        context = torch.matmul(beta, value.permute(0, 1, 3, 2, 4))
        query = self.context_query(torch.cat((s, c), -1)).reshape(b, k, n, 4, 16)
        message, _ = self.distribute(ell, query, context)
        message = message.permute(0, 1, 3, 2, 4).reshape(b, k, n, 64)
        return message.masked_fill(~available[..., None], 0), receiver

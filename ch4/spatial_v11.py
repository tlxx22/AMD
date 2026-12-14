"""Shared route and window pair reads, with one conditional response and two outputs."""
import torch
from torch import nn
from torch.nn import functional as F

from .spatial_v6 import source_softmax
from .spatial_v8 import CalendarReadSpatialResponse


def phi(x):
    return x / torch.sqrt(1 + x.square().sum(dim=-1, keepdim=True))


def packed_sum(kernel, value, available):
    """Apply one [B,H,N,N] kernel to twelve concatenated [value, validity] records."""
    b, k, n, heads, width = value.shape
    valid = available[..., None, None]
    masked = torch.where(valid, value, 0.)
    records = torch.cat((masked, valid.expand(-1, -1, -1, heads, 1).to(value.dtype)), -1)
    packed = records.permute(0, 3, 2, 1, 4).reshape(b, heads, n, k * (width + 1))
    summed = (kernel @ packed).reshape(b, heads, n, k, width + 1).permute(0, 3, 2, 1, 4)
    return summed[..., :-1], summed[..., -1:]


def pair_read(q, key, value, available):
    kernel = (8 * (phi(q) @ phi(key).transpose(-1, -2))).exp()
    numerator, den = packed_sum(kernel, value, available)
    empty = den == 0
    return (numerator / den.masked_fill(empty, 1.)).masked_fill(empty, 0.)


class PairScaleSpatialResponse(CalendarReadSpatialResponse):
    def __init__(self, nodes, state_dim, seed, *, slots, pred_len, no_pair, reference):
        super().__init__(nodes, state_dim, seed, slots=slots)
        self.no_pair = no_pair
        self.reference = reference
        with torch.random.fork_rng(devices=[]):
            torch.random.default_generator.manual_seed(39034)
            self.pair_query = nn.Linear(48, 64, bias=False)
            self.pair_key = nn.Linear(48, 64, bias=False)
            self.gate = nn.Linear(64 + state_dim, 4)
            self.contrast = nn.Linear(96, pred_len, bias=False)
            nn.init.xavier_uniform_(self.pair_query.weight)
            nn.init.xavier_uniform_(self.pair_key.weight)
            nn.init.zeros_(self.gate.weight)
            nn.init.zeros_(self.gate.bias)
            nn.init.zeros_(self.contrast.weight)

    def messages(self, s, c, available, receiver, source, g):
        b, k, n, _ = s.shape
        value = torch.stack([self.value(torch.cat((s[:, t], c[:, t]), -1))
                             for t in range(k)], 1).reshape(b, k, n, 4, 16)
        packed = torch.cat((torch.where(available[..., None], s, torch.zeros_like(s)),
                            c, available[..., None].to(s.dtype)), -1)
        pre = self.history(packed.permute(0, 2, 1, 3).reshape(b, n, -1))
        summary = F.gelu(pre + self.calendar_B(g[:, 11])[:, None, :])
        rx = torch.cat((summary, receiver[None].expand(b, -1, -1)), -1)
        sx = torch.cat((summary, source[None].expand(b, -1, -1)), -1)
        ell = self.query(rx).reshape(b, n, 4, 16)
        key = self.key(sx).reshape(b, n, 4, 16).permute(0, 2, 3, 1)
        beta = source_softmax(key, available)
        context = torch.matmul(beta, value.permute(0, 1, 3, 2, 4))
        x = torch.cat((s, c), -1)
        routed, _ = self.distribute(ell, self.context_query(x).reshape(b, k, n, 4, 16), context)
        message = routed.transpose(2, 3)
        if not self.no_pair:
            q = self.pair_query(rx).reshape(b, n, 4, 16).transpose(1, 2)
            key = self.pair_key(sx).reshape(b, n, 4, 16).transpose(1, 2)
            direct = pair_read(q, key, value, available)
            gate = self.gate(x).sigmoid().unsqueeze(-1)
            message = (1 - gate) * message + gate * direct
        return message.flatten(-2).masked_fill(~available[..., None], 0), value.flatten(-2)

    def forward(self, s, c, available, node_indices=None, history_calendar=None):
        if self.reference:
            return super().forward(s, c, available, node_indices, history_calendar)
        receiver, source = self.inputs(s, c, available, node_indices)
        g = self.calendar(history_calendar, s.shape[0])
        message, own = self.messages(s, c, available, receiver, source, g)
        gamma = self.calendar_gamma(s, message, c, receiver, g)
        response = self.w0(message) + self.right(self.left(message) * gamma)
        hidden = self.output(response).masked_fill(~available[..., None], 0)
        z = torch.where(available[..., None], (1 + gamma) * self.left(message - own), 0.)
        return hidden, self._readout(z.transpose(1, 2).flatten(2))

    def _readout(self, features):
        return self.contrast(features)

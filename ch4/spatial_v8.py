"""Explicit legal history-calendar conditioning; unchanged v7 collector/readout."""
import torch
from torch import nn
from torch.nn import functional as F
from .spatial_v7 import ContextReadSpatialResponse
from .spatial_v6 import source_softmax


class CalendarReadSpatialResponse(ContextReadSpatialResponse):
    def __init__(self, nodes, state_dim, seed=2024, *, slots, no_calendar=False):
        super().__init__(nodes, state_dim, seed)
        if slots not in (24, 288): raise ValueError('fixed daily slots')
        self.slots, self.no_calendar = slots, no_calendar
        # All common v7 parameters already exist; no new parameter enters its init loop.
        with torch.random.fork_rng(devices=[]):
            torch.random.default_generator.manual_seed(39031)
            self.tod_embedding = nn.Embedding(slots, 8)
            self.dow_embedding = nn.Embedding(7, 8)
            self.calendar_B = nn.Linear(16, 32, bias=False)
            self.calendar_D = nn.Linear(16, 32, bias=False)
            nn.init.normal_(self.tod_embedding.weight, 0, .02)
            nn.init.normal_(self.dow_embedding.weight, 0, .02)
            nn.init.zeros_(self.calendar_B.weight)
            nn.init.zeros_(self.calendar_D.weight)

    def calendar(self, history_calendar, batch):
        if history_calendar is None or history_calendar.shape != (batch, 12, 2):
            raise ValueError('history_calendar [B,12,2] required')
        tod, dow = history_calendar.unbind(-1)
        index = torch.round(tod * self.slots)
        if (not torch.isfinite(history_calendar).all() or
            not ((tod >= 0) & (tod < 1)).all() or
            not ((index >= 0) & (index < self.slots)).all() or
            not ((tod*self.slots-index).abs() <= 1e-4).all() or
            not ((dow == torch.round(dow)) & (dow >= 0) & (dow <= 6)).all()):
            raise ValueError('invalid historical TOD/DOW; no clipping or modulo repair')
        return torch.cat((self.tod_embedding(index.long()), self.dow_embedding(dow.long())), -1)

    def calendar_relation(self, s, c, available, receiver, source, g):
        b, k, n, _ = s.shape
        packed = torch.cat((torch.where(available[..., None], s, torch.zeros_like(s)),
                            c, available[..., None].to(s.dtype)), -1)
        pre = self.history(packed.permute(0, 2, 1, 3).reshape(b, n, -1))
        summary = F.gelu(pre + self.calendar_B(g[:, 11])[:, None, :])
        ell = self.query(torch.cat((summary, receiver[None].expand(b, -1, -1)), -1)).reshape(b, n, 4, 16)
        key = self.key(torch.cat((summary, source[None].expand(b, -1, -1)), -1)).reshape(b, n, 4, 16).permute(0, 2, 3, 1)
        return ell, source_softmax(key, available)

    def calendar_aggregate(self, s, c, available, g, node_indices=None):
        receiver, source = self.inputs(s, c, available, node_indices)
        b, k, n, _ = s.shape
        value = torch.stack([self.value(torch.cat((s[:, ki], c[:, ki]), -1))
                             for ki in range(k)], 1).reshape(b, k, n, 4, 16)
        ell, beta = self.calendar_relation(s, c, available, receiver, source, g)
        context = torch.matmul(beta, value.permute(0, 1, 3, 2, 4))
        query = self.context_query(torch.cat((s, c), -1)).reshape(b, k, n, 4, 16)
        message, _ = self.distribute(ell, query, context)
        message = message.permute(0, 1, 3, 2, 4).reshape(b, k, n, 64)
        return message.masked_fill(~available[..., None], 0), receiver

    def calendar_gamma(self, s, message, c, receiver, g):
        b, k, _, _ = s.shape
        pre = self.condition[0](torch.cat((s, message, c, receiver[None, None].expand(b, k, -1, -1)), -1))
        pre = pre + self.calendar_D(g)[:, :, None, :]
        return self.condition[3](self.condition[2](self.condition[1](pre)))

    def forward(self, s, c, available, node_indices=None, history_calendar=None):
        if self.no_calendar:
            # Direct unchanged v7 aggregate and v6 D; new parameters remain grad=None.
            return super().forward(s, c, available, node_indices)
        g = self.calendar(history_calendar, s.shape[0])
        message, receiver = self.calendar_aggregate(s, c, available, g, node_indices)
        gamma = self.calendar_gamma(s, message, c, receiver, g)
        response = self.w0(message) + self.right(self.left(message) * gamma)
        return self.output(response).masked_fill(~available[..., None], 0), available

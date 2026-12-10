"""Slot-specific source selection and centered time interaction within each route."""
import torch
from torch import nn
from torch.nn import functional as F
from .spatial_v8 import CalendarReadSpatialResponse


def masked_weights(scores, legal):
    guarded = scores.masked_fill(~legal, -torch.inf)
    guarded = torch.where(legal.any(-1, keepdim=True), guarded, 0.)
    return guarded.softmax(-1).masked_fill(~legal, 0.)


class SlotRouteSpatialResponse(CalendarReadSpatialResponse):
    def __init__(self, *args, no_slot_key=False, no_route_time=False, **kwargs):
        super().__init__(*args, **kwargs)
        self.no_slot_key = no_slot_key
        self.no_route_time = no_route_time
        self.slot_key = nn.Parameter(torch.zeros(4, 16, 16))
        self.time_matrix = nn.Parameter(torch.zeros(4, 16, 16))
        self.relative_bias = nn.Parameter(torch.zeros(4, 16, 11))

    def slot_weights(self, key, values, available):
        shift = torch.einsum('hrd,bkhjd->bkhrj', self.slot_key, values)
        return masked_weights(key[:, None] + shift / 4, available[:, :, None, None, :])

    def time_context(self, context, available):
        # [batch, head, route, query slot, feature]
        c = context.permute(0, 2, 3, 1, 4)
        live = available.any(-1)
        slots = torch.arange(c.shape[-2], device=c.device)
        lag = slots[:, None] - slots[None, :]
        past = lag >= 0
        legal = (past & live[:, :, None] & live[:, None, :])[:, None, None]
        bias = F.pad(self.relative_bias, (1, 0))
        scores = (c @ self.time_matrix[:, None]) @ c.transpose(-1, -2) / 4
        scores = scores + bias[..., torch.where(past, lag, 0)]
        weights = masked_weights(scores, legal) - masked_weights(torch.zeros_like(scores), legal)
        return (c + weights @ c).permute(0, 3, 1, 2, 4).masked_fill(~live[:, :, None, None, None], 0.)

    def calendar_aggregate(self, s, c, available, g, node_indices=None):
        if self.no_slot_key and self.no_route_time:
            return super().calendar_aggregate(s, c, available, g, node_indices)
        receiver, source = self.inputs(s, c, available, node_indices)
        b, k, n, _ = s.shape
        values = torch.stack([self.value(torch.cat((s[:, i], c[:, i]), -1))
                              for i in range(k)], 1).reshape(b, k, n, 4, 16).permute(0, 1, 3, 2, 4)
        if self.no_slot_key:
            ell, beta = self.calendar_relation(s, c, available, receiver, source, g)
        else:
            packed = torch.cat((torch.where(available[..., None], s, 0.), c,
                                available[..., None].to(s.dtype)), -1)
            pre = self.history(packed.permute(0, 2, 1, 3).reshape(b, n, -1))
            summary = F.gelu(pre + self.calendar_B(g[:, -1])[:, None])
            ell = self.query(torch.cat((summary, receiver.expand(b, -1, -1)), -1)).reshape(b, n, 4, 16)
            key = self.key(torch.cat((summary, source.expand(b, -1, -1)), -1)).reshape(b, n, 4, 16)
            beta = self.slot_weights(key.permute(0, 2, 3, 1), values, available)
        context = torch.matmul(beta, values)
        if not self.no_route_time:
            context = self.time_context(context, available)
        query = self.context_query(torch.cat((s, c), -1)).reshape(b, k, n, 4, 16)
        message, _ = self.distribute(ell, query, context)
        message = message.permute(0, 1, 3, 2, 4).reshape(b, k, n, 64)
        return message.masked_fill(~available[..., None], 0), receiver

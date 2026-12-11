"""Source-identity payload and receiver-specific history read over v8 routes."""
import torch
from torch import nn
from torch.nn import functional as F

from .spatial_v8 import CalendarReadSpatialResponse


def history_softmax(scores, legal):
    masked = scores.masked_fill(~legal, -torch.inf)
    finite = torch.where(legal.any(-1, keepdim=True), masked, 0.)
    return finite.softmax(-1).masked_fill(~legal, 0.)


class SourceLagSpatialResponse(CalendarReadSpatialResponse):
    def __init__(self, nodes, state_dim, seed, *, slots, no_source_value=False,
                 no_receiver_lag=False):
        super().__init__(nodes, state_dim, seed, slots=slots)
        self.no_source_value = no_source_value
        self.no_receiver_lag = no_receiver_lag
        self.F_s = nn.Parameter(torch.zeros(64, 16))
        self.F_b = nn.Parameter(torch.zeros(64, 16))
        self.W_R = nn.Parameter(torch.zeros(64, 64 + state_dim))
        self.L_R = nn.Parameter(torch.zeros(4, 11, 16))

    def source_payload(self, values, source):
        # values [B,K,N,4,16]; each source has the same affine map at every slot.
        scale = (1 + F.linear(source, self.F_s).tanh()).reshape(-1, 4, 16)
        shift = F.linear(source, self.F_b).reshape(-1, 4, 16)
        return values * scale + shift

    def receiver_read(self, x, receiver, control, payload, alpha, available):
        batch, slots, nodes, _ = x.shape
        query = F.linear(x, self.W_R).reshape(batch, slots, nodes, 4, 16)
        # [H,N,12], indexed by lag; zero lag has no trainable parameter.
        bias = F.pad(torch.einsum('ne,hle->hnl', receiver, self.L_R), (1, 0))
        live = available.any(-1)
        corrections = []
        for k in range(slots):
            t = k + 1
            # [B,H,R*T,D]. These keys/values have no receiver axis.
            keys = control[:, :t].permute(0, 2, 3, 1, 4).reshape(batch, 4, 16*t, 16)
            values = payload[:, :t].permute(0, 2, 3, 1, 4).reshape_as(keys)
            content = query[:, k].transpose(1, 2) @ keys.transpose(-1, -2)
            scores = (content.reshape(batch, 4, nodes, 16, t) +
                      bias[..., :t].flip(-1)[None, :, :, None, :]) / 4
            legal = live[:, None, None, None, :t]
            centered = history_softmax(scores, legal) - history_softmax(torch.zeros_like(scores), legal)
            weights = alpha[:, k, :, :, :, None] * centered
            corrections.append(weights.flatten(-2) @ values)
        return torch.stack(corrections, dim=1)

    def calendar_aggregate(self, s, c, available, g, node_indices=None):
        if self.no_source_value and self.no_receiver_lag:
            return super().calendar_aggregate(s, c, available, g, node_indices)
        receiver, source = self.inputs(s, c, available, node_indices)
        b, k, n, _ = s.shape
        values = torch.stack([self.value(torch.cat((s[:, t], c[:, t]), -1))
                              for t in range(k)], 1).reshape(b, k, n, 4, 16)
        ell, beta = self.calendar_relation(s, c, available, receiver, source, g)
        control = torch.matmul(beta, values.permute(0, 1, 3, 2, 4))
        x = torch.cat((s, c), -1)
        query = self.context_query(x).reshape(b, k, n, 4, 16)
        scores = ell.permute(0, 2, 1, 3)[:, None] + torch.matmul(
            query.permute(0, 1, 3, 2, 4), control.transpose(-1, -2)) / 4
        alpha = torch.softmax(scores, -1)
        payload = control if self.no_source_value else torch.matmul(
            beta, self.source_payload(values, source).permute(0, 1, 3, 2, 4))
        message = torch.matmul(alpha, payload)
        if not self.no_receiver_lag:
            message = message + self.receiver_read(x, receiver, control, payload, alpha, available)
        message = message.permute(0, 1, 3, 2, 4).reshape(b, k, n, 64)
        return message.masked_fill(~available[..., None], 0), receiver

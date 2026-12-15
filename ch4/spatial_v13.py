"""Window relations, position-aligned forecast transport and centered response."""
import torch
from torch import nn
from torch.nn import functional as F
from .spatial_v6 import GlobalRouteSpatialResponse
from .spatial_v8 import CalendarReadSpatialResponse


def heads(x):
    return x.unflatten(-1, (4, 16)).transpose(-2, -3)


def phi(x):
    return x / (1 + x.square().sum(-1, keepdim=True)).sqrt()


def collect(logits, live):
    legal = live[:, None, None, :]
    guarded = torch.where(legal.any(-1, keepdim=True),
                          logits.masked_fill(~legal, -torch.inf), 0.)
    return torch.softmax(guarded, -1).masked_fill(~legal, 0.)


def direct(kernel, v, live):
    # v [B,P,H,N,d]. One denominator shared by all positions and channels.
    payload = v.permute(0, 2, 3, 1, 4).flatten(3)
    mask = live[:, None, :, None].expand(-1, 4, -1, 1)
    packed = torch.cat((payload, mask.to(payload.dtype)), -1)
    sums = kernel @ packed
    den = sums[..., -1:]
    empty = den == 0
    result = sums[..., :-1] / torch.where(empty, 1., den)
    return torch.where(empty, 0., result).unflatten(-1, (v.size(1), 16)).permute(0, 3, 1, 2, 4)


def aggregate(value, live, beta, alpha, kernel, gate):
    own = torch.where(live[:, None, :, None], value, 0.)
    v = heads(own)
    route = alpha @ (beta[:, None] @ v)
    pair = direct(kernel, v, live)
    message = (1 - gate) * route + gate * pair
    return message.transpose(2, 3).flatten(3), own


class ForecastTransport(nn.Module):
    inputs = GlobalRouteSpatialResponse.inputs
    calendar = CalendarReadSpatialResponse.calendar

    def __init__(self, nodes, state_dim, seed, slots, mode):
        super().__init__()
        if seed != 2024 or mode not in ('full', 'history_transport', 'linear_response'):
            raise ValueError('v13 mode or seed')
        self.nodes, self.state_dim, self.mode, self.slots = nodes, state_dim, mode, slots
        with torch.random.fork_rng(devices=[]):
            torch.random.default_generator.manual_seed(39035)
            self.history = nn.Linear(12 * (65 + state_dim), 32)
            self.receiver_embedding = nn.Embedding(nodes, 16)
            self.source_embedding = nn.Embedding(nodes, 16)
            self.tod_embedding = nn.Embedding(slots, 8)
            self.dow_embedding = nn.Embedding(7, 8)
            self.calendar_B = nn.Linear(16, 32, bias=False)
            for name in ('ell', 'collector', 'pair_Q', 'pair_K', 'route_key'):
                setattr(self, name, nn.Linear(48, 64, bias=False))
            self.value = nn.Linear(49, 64)
            self.output_query = nn.Linear(50, 64, bias=False)
            self.pair_gate = nn.Linear(48, 4)
            self.D_condition = nn.Linear(50, 32)
            self.D_message = nn.Linear(64, 32, bias=False)
            self.D_output = nn.Linear(32, 1, bias=False)
            torch.random.default_generator.manual_seed(39035)
            for layer in self.children():
                if isinstance(layer, nn.Embedding):
                    nn.init.normal_(layer.weight, 0, .02)
                else:
                    if layer in (self.calendar_B, self.pair_gate, self.D_output):
                        nn.init.zeros_(layer.weight)
                    else:
                        nn.init.xavier_uniform_(layer.weight)
                    if layer.bias is not None:
                        nn.init.zeros_(layer.bias)

    def transport(self, rx, sx, q, live, diagnostics=None):
        b, p, n = q.shape
        u = q.new_zeros(1) if p == 1 else -1 + 2 * torch.arange(p, device=q.device, dtype=q.dtype) / (p-1)
        qu = torch.stack((torch.where(live[:, None, :], q, 0.), u[None, :, None].expand_as(q)), -1)
        receiver = rx[:, None].expand(-1, p, -1, -1)
        condition = torch.cat((receiver, qu), -1)
        signal = torch.zeros_like(qu) if self.mode == 'history_transport' else qu
        source = sx[:, None].expand(-1, p, -1, -1)
        value = F.gelu(self.value(torch.cat((source, signal[..., :1]), -1)))
        beta = collect(heads(self.collector(sx)).transpose(-1, -2), live)
        keys = beta @ heads(self.route_key(sx))
        xi = heads(self.output_query(torch.cat((receiver, signal), -1)))
        alpha = torch.softmax(heads(self.ell(rx))[:, None] +
                              (xi @ keys.transpose(-1, -2)[:, None]) / 4, -1)
        kernel = torch.exp(8 * (phi(heads(self.pair_Q(rx))) @
                                phi(heads(self.pair_K(sx))).transpose(-1, -2)))
        gate = self.pair_gate(rx).sigmoid().transpose(1, 2)[:, None, :, :, None]
        message, own = aggregate(value, live, beta, alpha, kernel, gate)
        if diagnostics is not None:
            diagnostics.update(alpha=alpha, beta=beta, message=message, own=own, condition=condition)
        return message, own, condition

    def respond(self, message, own, condition):
        if self.mode == 'linear_response':
            diff = self.D_message(message - own)
        else:
            r = self.D_condition(condition)
            diff = F.gelu(r + self.D_message(message)) - F.gelu(r + self.D_message(own))
        return self.D_output(diff).squeeze(-1)

    def forward(self, s, c, a, node_indices, history_calendar, q, diagnostics=None):
        er, es = self.inputs(s, c, a, node_indices)
        g = self.calendar(history_calendar, s.size(0))
        data = torch.cat((torch.where(a[..., None], s, 0.), c, a[..., None].to(s.dtype)), -1)
        t = F.gelu(self.history(data.transpose(1, 2).flatten(2)) + self.calendar_B(g[:, 11])[:, None])
        rx = torch.cat((t, er.expand(t.size(0), -1, -1)), -1)
        sx = torch.cat((t, es.expand(t.size(0), -1, -1)), -1)
        return self.respond(*self.transport(rx, sx, q, a.any(1), diagnostics))

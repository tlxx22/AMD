"""Same-slot signed basis transport and node-wise three-view response."""
import math
import torch
from torch import nn
from torch.nn import functional as F
from .spatial_v18 import private, initialize, calendar_indices


def frame(raw):
    q, r = torch.linalg.qr(raw, mode='reduced')
    diag = r.diagonal().detach()
    return q * torch.where(diag < 0, -1., 1.), diag


def masked(a, x):
    return torch.where(a[..., None], x, 0.)


def mean_message(z, a, den):
    return masked(a, (z.sum(2) / den).unsqueeze(2))


class Basis(nn.Module):
    def __init__(self, n, d, slots):
        super().__init__()
        with private(39081):
            self.theta_p = nn.Parameter(nn.init.orthogonal_(torch.empty(n, 16)))
            self.theta_q = nn.Parameter(nn.init.orthogonal_(torch.empty(n, 16)))
            self.sigma = nn.Parameter(torch.randn(5, 16))
            self.tod = initialize(nn.Embedding(slots, 8))
            self.dow = initialize(nn.Embedding(7, 8))
            self.query = initialize(nn.Linear(145+d, 16))
            self.key = initialize(nn.Linear(16, 16, bias=False))

    def conditions(self, s, c, a, den, rho, clock):
        # Inputs have already been sanitized. One query per sample and slot.
        avg = s.sum(2) / den
        var = masked(a, s-avg.unsqueeze(2)).square().sum(2) / den
        std = torch.where(rho > 0, (var+1e-6).sqrt(), 0.)
        g = torch.cat((avg, std, c.sum(2)/den, rho, self.tod(clock[0]), self.dow(clock[1])), -1)
        query = F.gelu(self.query(g))
        modes = self.sigma.tanh()
        keys = self.key(modes)
        alpha = (query @ keys.T / 4).softmax(-1)
        return query, keys, alpha, alpha @ modes

    def forward(self, z, s, c, a, ids, clock, count, den, rho, observer):
        p, rp = frame(self.theta_p)
        q, rq = frame(self.theta_q)
        _, _, alpha, gain = self.conditions(s, c, a, den, rho, clock)
        mu = (z.sum(2)/den).unsqueeze(2)
        x = masked(a, z-mu)
        # Flatten only the batch/slot axes for the shared right contraction.
        g = (x.transpose(-2, -1) @ q[ids]).transpose(-2, -1)
        scaled = gain.unsqueeze(-1) * g
        t = masked(a, (scaled.transpose(-2, -1) @ p[ids].T).transpose(-2, -1))
        m = masked(a, (mu+t)-(t.sum(2)/den).unsqueeze(2))
        if observer is not None:
            observer.basis(count, rho, alpha, gain, z, mu, x, g, m, a, den, p, q, rp, rq)
        return m


class Views(nn.Module):
    def __init__(self, d, slots):
        super().__init__()
        self.slots = slots
        with private(39082):
            self.transport = initialize(nn.Linear(64, 64))
            self.difference = initialize(nn.Linear(64, 64))
            self.local = initialize(nn.Linear(64, 64))
            self.first = initialize(nn.Linear(133+d, 32))
            self.last = initialize(nn.Linear(32, 3), zero=True)

    def forward(self, z, m, c, a, rho, clock, observer):
        h = (masked(a, F.gelu(self.transport(m))),
             masked(a, F.gelu(self.difference(z-m))),
             masked(a, F.gelu(self.local(z))))
        t = 2*math.pi*clock[0].float()/self.slots
        w = 2*math.pi*clock[1].float()/7
        time = torch.stack((t.sin(), t.cos(), w.sin(), w.cos()), -1)
        cond = torch.cat((rho, time), -1).unsqueeze(2).expand(-1, -1, z.size(2), -1)
        gate = torch.cat((z, m, c, cond), -1)
        beta = self.last(F.gelu(self.first(gate))).softmax(-1)
        u = tuple(weight * view for weight, view in zip(beta.split(1, -1), h))
        r = masked(a, (u[0]+u[1])+u[2])
        if observer is not None:
            observer.views(a, beta, h, u, r)
        return r


class BasisView(nn.Module):
    def __init__(self, nodes, d, slots, mode):
        super().__init__()
        if nodes < 16 or mode not in ('full', 'no_B', 'no_D'):
            raise ValueError('basis size or mode')
        self.nodes, self.d, self.slots, self.mode = nodes, d, slots, mode
        with private(39070):
            self.value = initialize(nn.Linear(64+d, 64, bias=False))
            self.output = initialize(nn.Linear(64, 64, bias=False), zero=True)
        if mode != 'no_B':
            self.B = Basis(nodes, d, slots)
        if mode != 'no_D':
            self.D = Views(d, slots)

    def forward(self, s, c, available, ids, calendar, observer=None):
        b, k, n, width = s.shape
        if (n, k, width) != (self.nodes, 12, 64) or c.shape != (b,k,n,self.d):
            raise ValueError('spatial axes')
        if available.dtype != torch.bool or available.shape != (b,k,n):
            raise ValueError('target availability')
        natural = torch.arange(n, device=s.device)
        if ids is None:
            ids = natural
        elif ids.dtype != torch.long or not torch.equal(ids.sort().values, natural):
            raise ValueError('identity permutation')
        clock = calendar_indices(calendar, self.slots, b)
        a = available
        safe_s, safe_c = masked(a, s), masked(a, c)
        z = masked(a, self.value(torch.cat((safe_s, safe_c), -1)))
        count = a.sum(2, keepdim=True).float()
        den, rho = count.clamp_min(1), count / n
        if self.mode == 'no_B':
            m = mean_message(z, a, den)
        else:
            m = self.B(z, safe_s, safe_c, a, ids, clock, count, den, rho, observer)
        r = m if self.mode == 'no_D' else self.D(z, m, safe_c, a, rho, clock, observer)
        return masked(a, self.output(r))

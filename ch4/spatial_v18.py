"""Window routing, followed by receiver-conditioned differences at the source time."""
from contextlib import contextmanager

import torch
from torch import nn
from torch.nn import functional as F


@contextmanager
def private(seed):
    state = torch.get_rng_state()
    try:
        torch.random.default_generator.manual_seed(seed)
        yield
    finally:
        torch.set_rng_state(state)


def initialize(module, zero=False):
    if isinstance(module, nn.Embedding):
        nn.init.normal_(module.weight, std=.02)
    else:
        (nn.init.zeros_ if zero else nn.init.xavier_uniform_)(module.weight)
        if module.bias is not None:
            nn.init.zeros_(module.bias)
    return module


def calendar_indices(calendar, slots, b):
    if calendar is None or calendar.shape != (b, 12, 2):
        raise ValueError('historical TOD/DOW required')
    tod, dow = calendar.unbind(-1)
    idx = torch.round(tod * slots)
    if not ((tod >= 0) & (tod < 1) & (idx < slots) & ((tod*slots-idx).abs() <= 1e-4)
            & (dow >= 0) & (dow <= 6) & (dow == dow.round())).all():
        raise ValueError('invalid historical calendar')
    return idx.long(), dow.long()


def phi(x):
    return x / (1 + x.square().sum(-1, keepdim=True)).sqrt()


class Routing(nn.Module):
    def __init__(self, n, d, slots):
        super().__init__()
        with private(39071):
            self.receiver = initialize(nn.Embedding(n, 16))
            self.source = initialize(nn.Embedding(n, 16))
            self.tod = initialize(nn.Embedding(slots, 8))
            self.dow = initialize(nn.Embedding(7, 8))
            self.summary = initialize(nn.Linear(12*(65+d), 32))
            self.cal = initialize(nn.Linear(16, 32, bias=False))
            self.rc = initialize(nn.Linear(48, 32, bias=False))
            self.sc = initialize(nn.Linear(48, 32, bias=False))
            self.q = initialize(nn.Linear(96+d, 64, bias=False))
            self.key = initialize(nn.Linear(96+d, 64, bias=False))

    def forward(self, x, a, ids, clock):
        b, n, k, _ = x.shape
        g = torch.cat((self.tod(clock[0]), self.dow(clock[1])), -1)
        packed = torch.cat((x, a.unsqueeze(-1).float()), -1).flatten(2)
        u = F.gelu(self.summary(packed) + self.cal(g[:, -1])[:, None])
        er, es = (emb(ids).expand(b, -1, -1) for emb in (self.receiver, self.source))
        qr = self.rc(torch.cat((u, er), -1))
        kr = self.sc(torch.cat((u, es), -1))
        score = 8 * (phi(qr) @ phi(kr).transpose(1, 2))
        # Only membership is discrete. Gather the original differentiable score below.
        with torch.no_grad():
            overlap = a.float() @ a.float().transpose(1, 2)
            self_idx = torch.arange(n, device=x.device).view(1, n, 1).expand(b, -1, -1)
            order = ids.argsort()
            legal = overlap > 0
            legal.scatter_(2, self_idx, False)
            ranked = score.masked_fill(~legal, -torch.inf).index_select(2, order)
            top = torch.argsort(
                ranked, dim=-1, descending=True, stable=True)
            other = order[top[..., :min(n, 16)-1]]
            keep = legal.gather(2, other)
            indices = torch.cat((self_idx, other.masked_fill(~keep, 0)), -1)
            enabled = torch.cat((a.any(-1, keepdim=True), keep), -1)
            count = overlap.gather(2, indices)
        prior = score.gather(2, indices) - count.clamp_min(1).log()
        def embed(projection, identity):
            feat = torch.cat((x, g[:, None].expand(-1,n,-1,-1),
                              identity[:, :, None].expand(-1,-1,k,-1)), -1)
            return projection(feat).unflatten(-1, (4, 16))
        return indices, enabled, prior, embed(self.q, er), embed(self.key, es)

    @staticmethod
    def weights(q, key, prior, legal, query_valid):
        # [batch, receiver, head, query history, candidate * source history]
        z = key.flatten(2, 3).transpose(2, 3)
        logits = (q.transpose(2, 3) @ z.transpose(-1, -2)) / 4
        logits = (logits.unflatten(-1, legal.shape[-2:]) + prior[:, :, None, None, :, None]).flatten(-2)
        mask = query_valid[:, :, None, :, None] & legal.flatten(2)[:, :, None, None, :]
        safe = logits.masked_fill(~mask, -torch.inf).masked_fill(~mask.any(-1, keepdim=True), 0.)
        return safe.softmax(-1).masked_fill(~mask, 0.)


class Center(nn.Module):
    def __init__(self, n, d, slots):
        super().__init__()
        with private(39072):
            self.receiver = initialize(nn.Embedding(n, 16))
            self.tod = initialize(nn.Embedding(slots, 8))
            self.dow = initialize(nn.Embedding(7, 8))
            self.first = initialize(nn.Linear(97+d, 32))
            self.second = initialize(nn.Linear(32, 128), zero=True)

    def forward(self, x, a, ids, clock):
        g = torch.cat((self.tod(clock[0]), self.dow(clock[1])), -1)
        count = a.sum(2, keepdim=True).float()
        den = count.clamp_min(1)
        state = torch.cat((x.sum(2)/den, self.receiver(ids).expand(x.size(0),-1,-1),
                           (a.float() @ g)/den, count/12), -1)
        p, shift = self.second(F.gelu(self.first(state))).chunk(2, -1)
        return 1 + p.tanh(), shift

    @staticmethod
    def edges(value, gamma, shift, center):
        return F.gelu(gamma * value + shift) - center

    def uniform(self, v, a, start, stop, gamma, shift, center):
        # Source order is fixed. Only reduced blocks survive as partial sums.
        total = 0.
        for j in range(0, v.size(1), 64):
            edges = self.edges(v[:, None, j:j+64], gamma, shift, center)
            total = total + edges.masked_fill(~a[:, None, j:j+64, :, None], 0.).sum(2)
        return (total / a.sum(1)[:, None, :, None].clamp_min(1)).masked_fill(
            ~a[:, start:stop, :, None], 0.)


class RoutedCenter(nn.Module):
    def __init__(self, nodes, d, slots, mode):
        super().__init__()
        if mode not in ('full', 'no_B', 'no_D'):
            raise ValueError('routing mode')
        self.nodes, self.d, self.slots, self.mode = nodes, d, slots, mode
        with private(39070):
            self.value = initialize(nn.Linear(64+d, 64, bias=False))
            self.output = initialize(nn.Linear(64, 64, bias=False), zero=True)
        if mode != 'no_B':
            self.B = Routing(nodes, d, slots)
        if mode != 'no_D':
            self.D = Center(nodes, d, slots)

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
        a = available.transpose(1, 2)
        x = torch.cat((s, c), -1).transpose(1, 2).masked_fill(~a[..., None], 0.)
        v = self.value(x)
        if self.mode != 'no_B':
            idx, keep, prior, q, key = self.B(x, a, ids, clock)
            batch = torch.arange(b, device=x.device)[:, None, None]
        if self.mode != 'no_D':
            scale, bias = self.D(x, a, ids, clock)
            own = F.gelu(scale[:, :, None] * v + bias[:, :, None])
        blocks = []
        for i in range(0, n, 16):
            sl = slice(i, i+16)
            if self.mode != 'no_D':
                pars = (scale[:, sl, None, None], bias[:, sl, None, None], own[:, sl, None])
            if self.mode == 'no_B':
                blocks.append(self.D.uniform(v, a, i, i+16, *pars))
                continue
            take = (batch, idx[:, sl])
            legal = keep[:, sl, :, None] & a[:, sl, None] & a[take]
            alpha = self.B.weights(q[:, sl], key[take], prior[:, sl], legal, a[:, sl])
            if observer is not None:
                observer.routing(alpha, legal, a[:, sl])
            values = v[take]
            if self.mode != 'no_D':
                values = self.D.edges(values, *pars)
            heads = values.flatten(2, 3).unflatten(-1, (4, 16)).transpose(2, 3)
            blocks.append((alpha @ heads).transpose(2, 3).flatten(-2))
        m = torch.cat(blocks, 1)
        return self.output(m).masked_fill(~a[..., None], 0.).transpose(1, 2)

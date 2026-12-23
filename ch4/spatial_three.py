"""Disjoint spatial modules for the three frozen D19 routes."""
import itertools
import math

import torch
from torch import nn
from torch.nn import functional as F
from torch.utils.checkpoint import checkpoint

from .spatial_v18 import calendar_indices, initialize, private


def linear(i, o, bias=False):
    return initialize(nn.Linear(i, o, bias=bias))


def mask(a, x):
    return torch.where(a[..., None], x, 0.)


def recompute(enabled, fn, *args):
    if enabled and torch.is_grad_enabled():
        return checkpoint(fn, *args, use_reentrant=False, preserve_rng_state=False)
    return fn(*args)


def select(scores, valid, ids, k):
    """Stable score order on semantic IDs. Keep support in ID order for extrema."""
    canonical = ids.argsort()
    ranked = scores.masked_fill(~valid, -torch.inf).index_select(-1, canonical)
    index = canonical[ranked.argsort(dim=-1, descending=True, stable=True)[..., :k]]
    return index.gather(-1, ids[index].argsort(-1))


class Segments(nn.Module):
    def __init__(self, n, d):
        super().__init__()
        self.P = linear(64, 16)
        self.E = initialize(nn.Embedding(n, 8))
        self.query = linear(63+d, 16, True)
        self.key = linear(63+d, 16, True)
        self.att = nn.Parameter(nn.init.xavier_uniform_(torch.empty(1, 16))[0])

    def score(self, q, k, allowed, ids):
        e = F.leaky_relu(q.unsqueeze(2) + k.unsqueeze(1), .2) @ self.att / 4
        j = select(e, allowed, ids, min(32, len(ids)-1))
        return j, allowed.gather(-1, j), e.gather(-1, j)

    def forward(self, s, c, a, ids, psi, chunk, use_cp):
        b, _, n = a.shape
        p = mask(a, self.P(F.layer_norm(s, (64,))))
        count = a.reshape(b, 3, 4, n).sum(2).transpose(1, 2)
        pooled = p.reshape(b, 3, 4, n, 16).sum(2).transpose(1, 2)
        segments = pooled / count.clamp_min(1)[..., None]
        f = torch.cat((segments.flatten(2), c.sum(1)/a.sum(1).clamp_min(1)[..., None],
                       count/4, self.E(ids).expand(b, -1, -1),
                       psi[:, -1:, :].expand(-1, n, -1)), -1)
        q, k = self.query(f), self.key(f)
        valid = a.any(1)
        blocks = []
        for i in range(0, n, chunk):
            allowed = valid[:, None] & (ids[i:i+chunk, None] != ids)
            blocks.append(recompute(use_cp, self.score, q[:, i:i+chunk], k, allowed, ids))
        return tuple(torch.cat(parts, 1) for parts in zip(*blocks))


def moments(values, alpha, good, mu):
    # The gather uses the first valid maximum in semantic ID order.
    def extreme(sign):
        idx = (sign * values).masked_fill(~good[..., None], -torch.inf).argmax(-2, keepdim=True)
        return values.gather(-2, idx).squeeze(-2)
    var = (alpha[..., None] * (values - mu.unsqueeze(-2)).square()).sum(-2)
    sigma = (var + 1e-6).sqrt() - math.sqrt(1e-6)
    return sigma, extreme(1)-mu, mu-extreme(-1)


class Distribution(nn.Module):
    def __init__(self, d):
        super().__init__()
        self.W1, self.W2 = linear(256, 64), linear(64, 64)
        self.C1 = linear(71+d, 16, True)
        self.C2 = initialize(nn.Linear(16, 64), zero=True)
        nn.init.constant_(self.C2.bias, -2.)

    def forward(self, z, c, psi, mu, statistics, rho, entropy, eta):
        t = torch.cat((mu-z, *statistics), -1)
        x = torch.cat((z, c, psi, torch.stack((rho, entropy, eta), -1)), -1)
        g = self.C2(F.gelu(self.C1(x))).sigmoid()
        return g * self.W2(F.gelu(self.W1(t))), g


def peer_block(d, z, a, local, c, recv, psi, j, allowed, logits):
    b = torch.arange(len(z), device=z.device)[:, None, None]
    # Gather on [batch,node] without expanding the full source tensor per receiver.
    values = z.transpose(1, 2)[b, j].permute(0, 3, 1, 2, 4)
    good = a.transpose(1, 2)[b, j].permute(0, 3, 1, 2)
    good = good & allowed[:, None] & recv[..., None]
    size = good.sum(-1)
    ok = size > 0
    safe = logits[:, None].masked_fill(~good, -torch.inf)
    alpha = torch.where(ok[..., None], safe, 0.).softmax(-1).masked_fill(~good, 0.)
    mu = (values * alpha[..., None]).sum(-2)
    if d is None:
        return mu, alpha
    stats = tuple(mask(ok, x) for x in moments(values, alpha, good, mu))
    entropy = -(alpha * torch.where(alpha > 0, alpha, 1.).log()).sum(-1)
    h = torch.where(size > 1, entropy / size.clamp_min(2).float().log(), 0.)
    rho = size / allowed.sum(-1)[:, None].clamp_min(1)
    eta = ok.float() / torch.where(ok, size*alpha.square().sum(-1), 1.)
    change, gate = d(local, c, psi, mu, stats, rho, h, eta)
    return mask(ok, mu+change), alpha, mu, *stats, mask(ok, change), mask(ok, gate)


class Bands(nn.Module):
    def __init__(self, n):
        super().__init__()
        self.E = nn.Parameter(nn.init.normal_(torch.empty(n, 16), std=.25))
        self.omega = nn.Parameter(torch.tensor([0., math.log(5/7), math.log(.5),
                                                math.log(1/3)])[:, None].repeat(1, 64))

    def graph(self, ids, a):
        n = len(ids)
        q = F.normalize(self.E[ids], dim=-1, eps=1e-6)
        score = q @ q.T
        i = torch.arange(n, device=a.device)
        j = select(score, i[:, None] != i, ids, min(16, n-1))
        row = i[:, None].expand_as(j)
        edge = torch.cat(((row*n+j).flatten(), (j*n+row).flatten(), i*n+i)).unique()
        r, s = edge // n, edge % n
        w = torch.where(r == s, 1., score[r, s].exp())
        w = (a[..., r] & a[..., s]) * w
        degree = w.new_zeros(a.shape).index_add(2, r, w)
        inv = torch.where(a, degree, 1.).rsqrt()
        return r, s, w * inv[..., r] * inv[..., s], degree

    @staticmethod
    def edge_block(x, r, s, weight):
        messages = x.index_select(2, s)*weight[..., None]
        return torch.zeros_like(x).index_add(2, r, messages)

    def forward(self, z, a, ids, chunk, use_cp, observer):
        r, s, weight, degree = self.graph(ids, a)
        def propagate(x):
            total = 0
            for rows, cols, w in zip(r.split(chunk), s.split(chunk), weight.split(chunk, -1)):
                total = total + recompute(use_cp, self.edge_block, x, rows, cols, w)
            return total
        x1 = propagate(z)
        x2 = propagate(x1)
        x3 = propagate(x2)
        bands = ((z+3*x1+3*x2+x3)/8, 3*(z+x1-x2-x3)/8,
                 3*(z-x1-x2+x3)/8, (z-3*x1+3*x2-x3)/8)
        theta = 2*self.omega.sigmoid()
        m = sum(t*f for t, f in zip(theta, bands))
        if observer is not None:
            observer.graph(a, degree, weight, r, s, theta)
        return m, bands


PAIRS = tuple(itertools.combinations(range(4), 2))


class Products(nn.Module):
    def __init__(self):
        super().__init__()
        self.U = nn.ModuleList(linear(64, 32) for _ in range(4))
        self.W = nn.ModuleList(linear(32, 64) for _ in PAIRS)

    def forward(self, bands, observer):
        g = [u(f) for u, f in zip(self.U, bands)]
        t = [v.tanh() for v in g]
        total = 0
        for (i, j), w in zip(PAIRS, self.W):
            y = w(.5*(t[i]*g[j]+t[j]*g[i]))
            total = total + y
            if observer is not None:
                observer.energy('pair_%s%s' % (i, j), y)
        return total / math.sqrt(6)


def exclusive(x):
    if x.shape[2] < 2:
        return x*0
    zero = torch.zeros_like(x[:, :, :1])
    left = torch.cat((zero, x[:, :, :-1].cumsum(2)), 2)
    right = torch.cat((x[:, :, 1:].flip(2).cumsum(2).flip(2), zero), 2)
    return left + right


class Scores(nn.Module):
    def __init__(self):
        super().__init__()
        self.W1, self.W2 = linear(64, 32, True), linear(32, 4, True)

    def forward(self, z):
        return 2*self.W2(F.gelu(self.W1(F.layer_norm(z, (64,))))).tanh()


def peers(z, a, scores, observer):
    logits = scores(z) if scores is not None else z.new_zeros((*a.shape, 4))
    u = mask(a, logits.exp())
    denom = exclusive(u)
    num = exclusive(u[..., None]*z.unflatten(-1, (4, 16)))
    valid = a[..., None] & (denom > 0)
    result = mask(valid, num / torch.where(valid, denom, 1.)[..., None])
    if observer is not None:
        observer.peers(a, u, logits)
    return result.flatten(-2)


class Interaction(nn.Module):
    def __init__(self, d):
        super().__init__()
        self.q = linear(64+d, 32, True)
        self.Wm = linear(64, 32)
        self.A = nn.ModuleList(linear(32, 32) for _ in range(4))
        self.B = nn.ModuleList(linear(32, 32) for _ in range(4))
        self.WJ = linear(32, 64)

    def forward(self, s, c, m, observer):
        q = self.q(torch.cat((F.layer_norm(s, (64,)), c), -1)).tanh()
        v = self.Wm(m).tanh()
        total = 0
        for i, (a, b) in enumerate(zip(self.A, self.B)):
            term = a(q).tanh()*b(v).tanh()
            total = total + term
            if observer is not None:
                observer.energy('rank_%d' % i, term)
        return self.WJ(total/2)


class Spatial(nn.Module):
    def __init__(self, nodes, d, slots, route, mode):
        super().__init__()
        if mode not in ('full', 'no_B', 'no_D'):
            raise ValueError('mode')
        self.nodes, self.d, self.slots = nodes, d, slots
        self.route, self.mode = route, mode
        self.score_chunk, self.stat_chunk, self.edge_chunk = 64, (8 if mode=='no_B' else 32), 4096
        self.use_cp = True
        with private(39070):
            self.value = initialize(nn.Linear(64+d, 64, bias=False))
            self.output = initialize(nn.Linear(64, 64, bias=False), zero=True)
        seed, make_b, make_d = {
            'peerstat_v20': (42020, lambda: Segments(nodes,d), lambda: Distribution(d)),
            'bandpoly_v21': (42120, lambda: Bands(nodes), Products),
            'peerinteract_v22': (42220, Scores, lambda: Interaction(d))
        }[route]
        if mode != 'no_B':
            with private(seed):
                self.B = make_b()
        if mode != 'no_D':
            with private(seed+1):
                self.D = make_d()

    def peerstat(self, s, c, z, a, ids, calendar, obs, cp):
        b, _, n = a.shape
        tod, dow = calendar_indices(calendar, self.slots, b)
        x, y = 2*math.pi*(tod/self.slots), 2*math.pi*(dow/7)
        psi = torch.stack((x.sin(), x.cos(), y.sin(), y.cos()), -1)
        if n <= 1:
            return z*0
        if self.mode != 'no_B':
            index, valid, logits = self.B(s, c, a, ids, psi, self.score_chunk, cp)
        else:
            eligible = a.any(1)
        parts = []
        for i in range(0, n, self.stat_chunk):
            t = slice(i, i+self.stat_chunk)
            if self.mode == 'no_B':
                j = ids.argsort().expand(b, len(ids[t]), n)
                allowed = (ids[t, None] != ids[j]) & eligible[:, None].expand_as(j).gather(2, j)
                e = z.new_zeros(j.shape)
            else:
                j, allowed, e = index[:, t], valid[:, t], logits[:, t]
            clock = psi[:, :, None].expand(-1, -1, len(ids[t]), -1)
            args = (getattr(self,'D',None), z, a, z[:, :, t], c[:, :, t], a[:, :, t],
                    clock, j, allowed, e)
            result = recompute(cp, peer_block, *args)
            parts.append(result[0])
            if obs is not None:
                obs.relation(a[:, :, t], a, j, allowed, result)
        return torch.cat(parts, 2)

    def forward(self, s, c, available, ids, calendar, observer=None):
        b,k,n,w = s.shape
        a = available
        if (k,n,w)!=(12,self.nodes,64) or c.shape!=(b,k,n,self.d) or a.dtype!=torch.bool or a.shape!=(b,k,n):
            raise ValueError('axes or mask')
        natural = torch.arange(n, device=s.device)
        if ids is None:
            ids = natural
        elif ids.dtype!=torch.long or not torch.equal(ids.sort().values, natural):
            raise ValueError('node identity')
        s, c = mask(a, s), mask(a, c)
        z = mask(a, self.value(torch.cat((s,c), -1)))
        cp = self.use_cp and self.training
        if self.route == 'peerstat_v20':
            r = self.peerstat(s, c, z, a, ids, calendar, observer, cp)
        elif self.route == 'bandpoly_v21':
            if self.mode == 'no_B':
                m, bands = z, (z/4,)*4
            else:
                m, bands = self.B(z, a, ids, self.edge_chunk, cp, observer)
            r = m if self.mode == 'no_D' else m+self.D(bands, observer)
            if observer is not None:
                observer.bands(z, m, bands)
        else:
            m = peers(z, a, getattr(self,'B',None), observer)
            if self.mode == 'no_D':
                r = m
            else:
                interaction = self.D(s, c, m, observer)
                r = mask(a, m+interaction)
                if observer is not None:
                    observer.energy('I', interaction)
                    observer.dot('M_I', m, interaction)
            if observer is not None:
                observer.energy('M', m)
        delta = mask(a, self.output(r))
        if observer is not None:
            observer.response(s, r, delta)
        return delta

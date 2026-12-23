"""One target injection after the original encoder; validation-only sufficient statistics."""
import math
import torch

from .model_v8 import Chapter4CalendarReadModel
from .spatial_three import Spatial, exclusive, PAIRS


class ThreePaths(Chapter4CalendarReadModel):
    def __init__(self, channels, pred_len, nodes, *, route, mode='full', domain, state_profile,
                 features, target_idx=0, seed=2024):
        self.mode, self.route = mode, route
        self.observer = None
        super().__init__(channels, pred_len, nodes, domain=domain, state_profile=state_profile,
                         features=features, target_idx=target_idx, seed=seed)

    def _make_spatial(self, nodes, seed):
        return Spatial(nodes, self.state_dim, 288 if self.domain.startswith('PEMS') else 24,
                       self.route, self.mode)

    def forward(self, x, *, available, history_calendar, node_indices=None, return_diagnostics=False):
        b, k, n, c = x.shape
        if (k, n, c) != (12, self.nodes, len(self.features)):
            raise ValueError('synchronous window shape')
        flat = x.permute(0, 2, 1, 3).reshape(b*n, k, c)
        native = self.temporal.model
        z = native.revin_layer(flat, 'norm').transpose(1, 2)
        stem = native.downsample_layers[0](z.reshape(b*n*c, 1, k))
        encoded = self.temporal._block(stem.reshape(b*n,c,64,k), flat, z, None)
        def target(t):
            return t[:, self.target_idx].reshape(b,n,64,k).permute(0,3,1,2)
        source = target(encoded)
        obs = None if self.training else self.observer
        delta = self.spatial(source, self._receiver_state(x, flat), available, node_indices,
                             history_calendar, obs)
        h = encoded.clone()
        h[:, self.target_idx] = encoded[:, self.target_idx] + delta.permute(0,2,3,1).reshape(b*n,64,k)
        if obs is not None:
            obs.hidden(available, source, delta, target(h))
        y0 = native.head(h).permute(0,2,1)
        y = y0.clone()
        y[:, :, self.target_idx] = y0[:, :, self.target_idx] + self.temporal.u(
            h[:, self.target_idx].reshape(b*n,64*k), None)
        y = native.revin_layer(y, 'denorm')
        pred = y[:, :, self.target_idx].reshape(b,n,-1).transpose(1,2)
        if return_diagnostics:
            return pred, dict(encoded=encoded, joined=h, delta=delta)
        return pred


class Totals:
    def __init__(self, mode, route):
        self.mode, self.route = mode, route
        self.sums = {}

    def add(self, key, values):
        self.sums[key] = self.sums.get(key, 0) + torch.stack(values, -1)

    @torch.no_grad()
    def hidden(self, mask, carrier, delta, joined):
        def select(x):
            return torch.where(mask[..., None], x.detach(), 0.).double()
        c, d, j = map(select, (carrier, delta, joined))
        self.add('hidden', [mask.sum((0,2)).double()] +
                 [t.sum((0,2,3)) for t in (c*c, d*d, c*d, j*j)])

    @torch.no_grad()
    def total(self, key, x):
        v = x.detach().double().transpose(0,1).reshape(12, -1).sum(-1)
        self.sums[key] = self.sums.get(key, 0) + v

    @torch.no_grad()
    def energy(self, key, x):
        self.total(key+'_sq', x.detach().double().square())

    @torch.no_grad()
    def dot(self, key, x, y):
        self.total(key+'_dot', x.detach().double()*y.detach().double())

    def response(self, s, r, delta):
        self.energy('R', r)
        self.dot('S_R', s, r)
        self.dot('R_delta', r, delta)

    @torch.no_grad()
    def relation(self, recv, a, j, valid, result):
        batch = torch.arange(len(a), device=a.device)[:,None,None]
        good = a.transpose(1,2)[batch,j].permute(0,3,1,2) & valid[:,None] & recv[...,None]
        q = good.sum(-1)
        self.total('window_support', valid.sum(-1)[:,None]*recv)
        self.total('window_empty', (~valid.any(-1))[:,None] & recv)
        self.total('support', q)
        self.total('empty', (q == 0) & recv)
        self.total('nonempty', q > 0)
        r, prob, *stats = result
        p = prob.double()
        self.total('entropy', -torch.special.xlogy(p,p))
        self.total('effective', torch.where(q>0, p.square().sum(-1).clamp_min(1e-100).reciprocal(), 0.))
        self.total('top1', p.amax(-1))
        if stats:
            mu, sigma, upper, lower, change, gate = stats
            self.dot('mu_Delta', mu, change)
            self.total('gate', gate)
            self.energy('gate', gate)
            for key, val in zip(('sigma','upper','lower','Delta'), stats[1:5]):
                self.energy(key, val)
        self.energy('mu', stats[0] if stats else r)

    @torch.no_grad()
    def graph(self, a, degree, weight, rows, cols, theta):
        self.total('degree', degree)
        self.total('edges', weight > 0)
        other = ((weight > 0) & (rows != cols)).long()
        self.total('only_self', a & (torch.zeros_like(a, dtype=torch.long).index_add(2, rows, other)==0))
        t = theta.double()
        self.theta = torch.stack((t.amin(1), t.mean(1), t.amax(1)), 1)

    @torch.no_grad()
    def bands(self, z, m, bands):
        self.energy('M', m)
        for i, x in enumerate(bands):
            self.energy('F%d'%i, x)
        for i, j in PAIRS:
            self.dot('F%d_F%d'%(i,j), bands[i], bands[j])
        self.energy('reconstruction', sum(bands)-z)

    @torch.no_grad()
    def peers(self, a, u, logits):
        w = u.double()
        den = exclusive(w)
        live = a[...,None] & (den > 0)
        safe = torch.where(live, den, 1.)
        h = safe.log() - exclusive(torch.special.xlogy(w,w))/safe
        concentration = exclusive(w*w)/safe.square()
        q = exclusive(a.long())*a
        self.total('support', q)
        self.total('nonempty', q>0)
        self.total('empty', a & (q==0))
        for k, value in [('entropy',h),('concentration',concentration)]:
            for i,v in enumerate(torch.where(live,value,0.).unbind(-1)):
                self.total(k+'_%d'%i, v)

    @torch.no_grad()
    def outputs(self, y, target, mask):
        err = torch.where(mask, y.detach().double()-target.detach().double(), 0.)
        self.add('nodes', [mask.sum((0,1)).double(), err.abs().sum((0,1)), err.square().sum((0,1))])

    def summary(self):
        for key, t in self.sums.items():
            if not torch.isfinite(t).all():
                raise ValueError('nonfinite validation statistics')
        def slots(t):
            return zip([*range(1,13),'all'], torch.cat((t,t.sum(0,keepdim=True))).tolist())
        hidden = []
        for slot, (n,c,d,dot,j) in slots(self.sums['hidden']):
            hidden.append(dict(history_slot=slot, context_count=int(n), element_count=int(n)*64,
                carrier_sq_sum=c, delta_sq_sum=d, carrier_delta_sum=dot, joined_sq_sum=j,
                ratio=math.sqrt(d/c) if c else None, cosine=dot/math.sqrt(c*d) if c and d else None,
                ratio_reason=None if c else 'zero carrier', cosine_reason=None if c and d else 'zero norm'))
        fields = {k: v for k,v in self.sums.items() if k not in ('hidden','nodes')}
        rows = []
        for (slot, vals), h in zip(slots(torch.stack(list(fields.values()), -1)), hidden):
            n = h['context_count']
            row = dict(zip(fields, vals))
            count = row.get('nonempty', n)
            rows.append(dict(history_slot=slot, context_count=n, sums=row,
                             reason=None if count else 'no valid support'))
        theta = self.theta.tolist() if hasattr(self,'theta') else None
        if theta is not None and not torch.isfinite(self.theta).all():
            raise ValueError('nonfinite filter')
        bridge = 'local_quarters' if self.mode=='no_B' and self.route=='bandpoly_v21' else None
        nodes = [dict(count=int(n), sum_abs_error=sae, sum_squared_error=sse)
                 for n,sae,sse in self.sums['nodes'].tolist()]
        return dict(hidden=hidden, slots=rows, theta=theta, bridge=bridge), nodes


def observed_validation(evaluate, model, validation, task, arrays, device, access, stop, epoch, binding):
    if model.observer is not None:
        raise RuntimeError('nested validation')
    model.observer = Totals(model.mode, model.route)
    try:
        metrics = evaluate(model, validation, task, arrays, device, access, stop, 'validation')
        stats, nodes = model.observer.summary()
        identity = dict(schema=model.route+'-1', mode=model.mode, task_id=task['id'],
                        epoch=epoch, commit=binding['commit'], config_sha256=binding['config_sha256'])
        hidden = stats.pop('hidden')
        metrics['hidden_fusion'] = dict(**identity, source='Henc', injection='post_block_target',
                                        slots=hidden[:-1], all=hidden[-1])
        metrics['threepaths'] = dict(**identity, **stats)
        metrics['best_node_aggregate'] = dict(**identity, node_identity='tasks[id].node_order',
                                              metadata_sha256=task['metadata_sha256'], nodes=nodes)
        return metrics
    finally:
        model.observer = None


def keep_best_nodes(metrics, improved):
    if not improved:
        del metrics['best_node_aggregate']

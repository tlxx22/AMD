"""One target injection after the original encoder; validation-only sufficient statistics."""
import math
import torch

from .model_v8 import Chapter4CalendarReadModel
from .spatial_v19 import BasisView


class Chapter4BasisViewModel(Chapter4CalendarReadModel):
    def __init__(self, channels, pred_len, nodes, *, mode='full', domain, state_profile,
                 features, target_idx=0, seed=2024):
        self.mode = mode
        self.observer = None
        super().__init__(channels, pred_len, nodes, domain=domain, state_profile=state_profile,
                         features=features, target_idx=target_idx, seed=seed)

    def _make_spatial(self, nodes, seed):
        return BasisView(nodes, self.state_dim, 288 if self.domain.startswith('PEMS') else 24,
                            self.mode)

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
    def __init__(self, mode):
        self.mode = mode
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
    def basis(self, count, rho, alpha, gain, z, mu, x, g, m, a, den, p, q, rp, rq):
        n, r = count.squeeze(-1).double(), rho.squeeze(-1).double()
        ok = n > 0
        def total(t):
            return torch.where(ok, t, 0.).sum(0)
        def energy(t):
            return total(t.double().square().sum((-2,-1)))
        prob, d = alpha.double(), gain.double()
        err = (m.double().sum(2)/den - z.double().sum(2)/den)
        sums = [total(ok.double()), total(n), total(n*n), total(r), total(r*r)]
        sums += [total(v) for matrix in (prob, prob.square()) for v in matrix.unbind(-1)]
        sums += [total(-torch.special.xlogy(prob, prob).sum(-1)),
                 total(d.abs().sum(-1)), total(d.square().sum(-1))]
        sums += [energy(t) for t in (z, x, g, m, torch.where(a[...,None], m-mu, 0.), m-z)]
        sums.append(total(err.norm(dim=-1)))
        self.add('basis', sums)
        def extremes(values, minimum):
            op = torch.minimum if minimum else torch.maximum
            key = 'lo' if minimum else 'hi'
            batch = torch.stack([torch.where(ok, t, math.inf).amin(0) if minimum
                                 else torch.where(ok, t, 0.).amax(0) for t in values], -1)
            self.sums[key] = op(batch, self.sums.get(key, batch))
        extremes([n, r], True)
        extremes([n, r, d.abs().amax(-1), err.abs().amax(-1)], False)
        def residual(u):
            u = u.double()
            return (u.T @ u - torch.eye(16, device=u.device)).norm()
        if not hasattr(self, 'qr'):
            self.qr = []
        self.qr.append(torch.stack([rp.abs().min(), rq.abs().min(), residual(p), residual(q)]))

    @torch.no_grad()
    def views(self, a, beta, h, u, response):
        gate = torch.where(a[...,None], beta, 0.).double()
        values = [a.sum((0,2)).double()]
        values += [v.sum((0,2)) for t in (gate,gate.square()) for v in t.unbind(-1)]
        values += [v.double().square().sum((0,2,3)) for v in (*h,*u,response)]
        values += [(u[i].double()*u[j].double()).sum((0,2,3)) for i,j in ((0,1),(0,2),(1,2))]
        self.add('views', values)

    @torch.no_grad()
    def outputs(self, y, target, mask):
        err = torch.where(mask, y.detach().double()-target.detach().double(), 0.)
        self.add('nodes', [mask.sum((0,1)).double(), err.abs().sum((0,1)), err.square().sum((0,1))])

    def summary(self):
        for key, t in self.sums.items():
            if key == 'lo':
                t = t[self.sums['basis'][:, 0] > 0]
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
        basis = views = qr = None
        if self.mode != 'no_B':
            qr = []
            records = torch.stack(self.qr)
            if not torch.isfinite(records).all():
                raise ValueError('nonfinite QR statistics')
            for batch, (dp,dq,ep,eq) in enumerate(records.tolist(), 1):
                qr.append(dict(batch=batch, min_abs_diag_R=[dp,dq], orthogonal_fro=[ep,eq]))
            basis = []
            lower = self.sums['lo']
            upper = self.sums['hi']
            lows = torch.cat([lower,lower.amin(0,keepdim=True)]).tolist()
            highs = torch.cat([upper,upper.amax(0,keepdim=True)]).tolist()
            for (slot,v),lo,hi in zip(slots(self.sums['basis']), lows, highs):
                n = int(v[0])
                if not n:
                    lo,hi = [None]*2,[None]*4
                basis.append(dict(history_slot=slot, context_count=n, n_sum=v[1], n_sum2=v[2],
                    rho_sum=v[3], rho_sum2=v[4], n_min=lo[0], rho_min=lo[1], n_max=hi[0],
                    rho_max=hi[1], alpha_sum=v[5:10], alpha_sum2=v[10:15], entropy_sum=v[15],
                    d_abs_sum=v[16], d_sq_sum=v[17], d_max_abs=hi[2], sum_Z2=v[18], sum_X2=v[19],
                    sum_G2=v[20], sum_M2=v[21], sum_M_minus_mu2=v[22], sum_M_minus_Z2=v[23],
                    mean_error_norm_sum=v[24], mean_error_max_abs=hi[3],
                    reason=None if n else 'no valid sample-slot'))
        if self.mode != 'no_D':
            views = []
            for slot,v in slots(self.sums['views']):
                n = int(v[0])
                views.append(dict(history_slot=slot, beta_count=n, element_count=64*n,
                    beta_sum=v[1:4], beta_sum2=v[4:7], view_sq_sum=v[7:10],
                    weighted_sq_sum=v[10:13], response_sq_sum=v[13], weighted_inner=v[14:17],
                    reason=None if n else 'no valid node'))
        nodes = [dict(count=int(n), sum_abs_error=sae, sum_squared_error=sse)
                 for n,sae,sse in self.sums['nodes'].tolist()]
        return dict(hidden=hidden, basis=basis, qr=qr, views=views), nodes


def observed_validation(evaluate, model, validation, task, arrays, device, access, stop, epoch, binding):
    if model.observer is not None:
        raise RuntimeError('nested validation')
    model.observer = Totals(model.mode)
    try:
        metrics = evaluate(model, validation, task, arrays, device, access, stop, 'validation')
        stats, nodes = model.observer.summary()
        identity = dict(schema='basisview-v19-1', mode=model.mode, task_id=task['id'],
                        epoch=epoch, commit=binding['commit'], config_sha256=binding['config_sha256'])
        hidden = stats.pop('hidden')
        metrics['hidden_fusion'] = dict(**identity, source='Henc', injection='post_block_target',
                                        slots=hidden[:-1], all=hidden[-1])
        metrics['basis_view'] = dict(**identity, **stats)
        metrics['best_node_aggregate'] = dict(**identity, node_identity='tasks[id].node_order',
                                              metadata_sha256=task['metadata_sha256'], nodes=nodes)
        return metrics
    finally:
        model.observer = None


def keep_best_nodes(metrics, improved):
    if not improved:
        del metrics['best_node_aggregate']

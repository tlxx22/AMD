"""One target injection after the original encoder; validation-only sufficient statistics."""
import math
import torch

from .model_v8 import Chapter4CalendarReadModel
from .spatial_v18 import RoutedCenter


class Chapter4RoutedCenterModel(Chapter4CalendarReadModel):
    def __init__(self, channels, pred_len, nodes, *, mode='full', domain, state_profile,
                 features, target_idx=0, seed=2024):
        self.mode = mode
        self.observer = None
        super().__init__(channels, pred_len, nodes, domain=domain, state_profile=state_profile,
                         features=features, target_idx=target_idx, seed=seed)

    def _make_spatial(self, nodes, seed):
        return RoutedCenter(nodes, self.state_dim, 288 if self.domain.startswith('PEMS') else 24,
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
    def routing(self, alpha, legal, valid):
        p = alpha.detach().double()
        k = torch.arange(12, device=p.device)
        lag = (k[:, None] - k.repeat(legal.size(2))).abs()
        count = valid.double()
        nodes = legal.any(-1).sum(-1, keepdim=True)
        pairs = legal.sum((-2,-1))[..., None]
        shared = [z.sum((0,1)).expand(4,-1) for z in (count,count*nodes,count*pairs)]
        self.add('route', shared + [z.sum((0,1)) for z in (
            -torch.special.xlogy(p, p).sum(-1), p[..., :12].sum(-1),
            (p * lag.ne(0)).sum(-1), (p * lag).sum(-1))])

    @torch.no_grad()
    def outputs(self, y, target, mask):
        err = torch.where(mask, y.detach().double()-target.detach().double(), 0.)
        self.add('nodes', [mask.sum((0,1)).double(), err.abs().sum((0,1)), err.square().sum((0,1))])

    def summary(self):
        for t in self.sums.values():
            if not torch.isfinite(t).all():
                raise ValueError('nonfinite validation statistics')
        def slots(t):
            return zip([*range(1,13),'all'], torch.cat((t,t.sum(0,keepdim=True))).tolist())
        hidden, route = [], []
        for slot, (n,c,d,dot,j) in slots(self.sums['hidden']):
            hidden.append(dict(history_slot=slot, context_count=int(n), element_count=int(n)*64,
                carrier_sq_sum=c, delta_sq_sum=d, carrier_delta_sum=dot, joined_sq_sum=j,
                ratio=math.sqrt(d/c) if c else None, cosine=dot/math.sqrt(c*d) if c and d else None,
                ratio_reason=None if c else 'zero carrier', cosine_reason=None if c and d else 'zero norm'))
        if self.mode != 'no_B':
            for h, head in enumerate(self.sums['route']):
                for slot, (n,*values) in slots(head):
                    fields = ['candidate_nodes','candidate_pairs','entropy','self_mass','cross_mass','abs_lag']
                    route.append(dict(head=h, history_slot=slot, queries=int(n),
                        means={k:x/n if n else None for k,x in zip(fields,values)},
                        reason=None if n else 'no valid query'))
        nodes = [dict(count=int(n), sum_abs_error=sae, sum_squared_error=sse)
                 for n,sae,sse in self.sums['nodes'].tolist()]
        return dict(hidden=hidden, routing=route or None,
                    routing_status='observed' if route else 'not applicable: no_B'), nodes


def observed_validation(evaluate, model, validation, task, arrays, device, access, stop, epoch, binding):
    if model.observer is not None:
        raise RuntimeError('nested validation')
    model.observer = Totals(model.mode)
    try:
        metrics = evaluate(model, validation, task, arrays, device, access, stop, 'validation')
        stats, nodes = model.observer.summary()
        identity = dict(schema='routedcenter-v18-1', mode=model.mode, task_id=task['id'],
                        epoch=epoch, commit=binding['commit'], config_sha256=binding['config_sha256'])
        metrics['routed_center'] = dict(**identity, **stats)
        metrics['best_node_aggregate'] = dict(**identity, node_identity='tasks[id].node_order',
                                              metadata_sha256=task['metadata_sha256'], nodes=nodes)
        return metrics
    finally:
        model.observer = None


def keep_best_nodes(metrics, improved):
    if not improved:
        del metrics['best_node_aggregate']

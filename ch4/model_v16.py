"""Signed historical contrast, conditioned on target and prediction position."""
import torch
from torch import nn
from torch.nn import functional as F

from .model_v8 import Chapter4CalendarReadModel
from .model_v11 import Chapter4PairScaleModel
from .model_v14 import HiddenPairSpatial
from .spatial_v11 import PairScaleSpatialResponse


class HistoricalRead(nn.Module):
    def __init__(self, ds, positions, mode):
        super().__init__()
        self.mode = mode
        with torch.random.fork_rng(devices=[]):
            torch.random.default_generator.manual_seed(39039)
            self.read_query = nn.Parameter(torch.empty(16, 48))
            self.read_key = nn.Parameter(torch.empty(16, 144 + ds))
            self.read_position = nn.Parameter(torch.empty(positions, 16))
            self.read_history = nn.Parameter(torch.empty(12, 16))
            torch.random.default_generator.manual_seed(39039)
            nn.init.zeros_(self.read_query)
            nn.init.xavier_uniform_(self.read_key)
            nn.init.zeros_(self.read_position)
            nn.init.normal_(self.read_history, 0., .02)

    def normalize(self, score, valid):
        if valid.dtype != torch.bool or valid.shape != score.shape[:2] + (12,) or score.shape[-1] != 12:
            raise ValueError('historical availability')
        n = valid.sum(-1)[:, :, None, None]
        score = score.masked_fill(~valid[:, :, None, :], -torch.inf)
        if self.mode == 'no_null':
            prob = torch.softmax(score.masked_fill(n == 0, 0.), -1).masked_fill(n == 0, 0.)
            return prob, prob * n.to(score.dtype)
        prob = torch.softmax(torch.cat((score, torch.zeros_like(score[..., :1])), dim=-1), dim=-1)
        return prob, prob[..., :12] * (n.to(score.dtype) + 1.)

    def forward(self, summary, receiver, s, m, c, g, valid, z, weight):
        b, k, nodes, _ = s.shape
        if k != 12 or weight.shape != (len(self.read_position), 96):
            raise ValueError('K or projection shape')
        position = self.read_position
        if self.mode == 'shared_horizon':
            position = position.mean(0).expand_as(position)
        target = torch.cat((summary, receiver[None].expand(b, -1, -1)), -1)
        q = F.linear(target, self.read_query)[:, :, None, :] + position
        fields = torch.cat((s, m, c, g[:, :, None, :].expand(-1, -1, nodes, -1)), -1)
        key = F.linear(fields, self.read_key).transpose(1, 2) + self.read_history
        score = torch.matmul(q, key.transpose(-1, -2)) / 4.0
        prob, gain = self.normalize(score, valid.transpose(1, 2))
        features = z.transpose(1, 2)
        w = weight.view(-1, 12, 8)
        slot = torch.stack([F.linear(features[:, :, j, :], w[:, j, :]) for j in range(12)], -1)
        # The original target correction transposes B,N,P before adding to Ybase.
        return (slot * gain).sum(-1), prob, gain


class NullReadSpatial(PairScaleSpatialResponse):
    read_observer = None

    def forward(self, s, c, available, node_indices=None, history_calendar=None):
        receiver, source = self.inputs(s, c, available, node_indices)
        g = self.calendar(history_calendar, s.shape[0])
        message, own = self.messages(s, c, available, receiver, source, g)
        gamma = self.calendar_gamma(s, message, c, receiver, g)
        response = self.w0(message) + self.right(self.left(message) * gamma)
        hidden = self.output(response).masked_fill(~available[..., None], 0)
        z = torch.where(available[..., None], (1 + gamma) * self.left(message - own), 0.)
        # Recompute just the deterministic receiver summary, never the relation kernels.
        packed = torch.cat((torch.where(available[..., None], s, torch.zeros_like(s)),
                            c, available[..., None].to(s.dtype)), -1)
        pre = self.history(packed.transpose(1, 2).flatten(2))
        summary = F.gelu(pre + self.calendar_B(g[:, 11])[:, None, :])
        r, prob, gain = self.readout(summary, receiver, s, message, c, g, available,
                                      z, self.contrast.weight)
        if self.read_observer is not None and not self.training:
            self.read_observer.reads(prob, gain, available.transpose(1, 2))
        return hidden, r


class Chapter4NullReadModel(Chapter4PairScaleModel):
    def __init__(self, channels, pred_len, nodes, *, mode='full', domain,
                 state_profile, features, target_idx, seed=2024):
        if mode not in ('full','no_null','shared_horizon','v11_reference','v14_reference'):
            raise ValueError('unknown nullread mode')
        self.mode = mode
        super().__init__(channels, pred_len, nodes, domain=domain, state_profile=state_profile,
                         features=features, target_idx=target_idx, seed=seed)
        self.spatial.readout = HistoricalRead(self.state_dim, pred_len, mode)

    def _make_spatial(self, nodes, seed):
        cls = {'v11_reference': PairScaleSpatialResponse,
               'v14_reference': HiddenPairSpatial}.get(self.mode, NullReadSpatial)
        return cls(nodes, self.state_dim, seed, slots=288 if self.domain.startswith('PEMS') else 24,
                   pred_len=self.output_steps, no_pair=False, reference=False)

    def forward(self, x, geo=None, sem=None, available=None, node_indices=None,
                spatial_disabled=False, return_diagnostics=False, history_calendar=None):
        run = (Chapter4CalendarReadModel.forward if self.mode == 'v14_reference'
               else Chapter4PairScaleModel.forward)
        return run(self, x, geo, sem, available, node_indices, spatial_disabled,
                   return_diagnostics, history_calendar)


class ReadTotals:
    """One validation pass. Only O(P) detached sums survive a batch."""
    def __init__(self, positions, no_null):
        self.rows = [dict(position=p+1, null_sum=None if no_null else 0.) for p in range(positions)]
        self.no_null = no_null

    def add(self, **fields):
        sums = torch.stack([x.sum((0, 1)) for x in fields.values()], -1)
        for row, values in zip(self.rows, sums.tolist(), strict=True):
            for key, value in zip(fields, values):
                row[key] = row.get(key, 0) + (int(value) if key.endswith('count') else value)

    @torch.no_grad()
    def reads(self, prob, gain, valid):
        n = valid.sum(-1, keepdim=True)
        keep = n > 0
        options = valid if self.no_null else torch.cat((valid, torch.ones_like(valid[..., :1])), -1)
        prob = prob.detach().double()
        neutral = options.double() / options.sum(-1, keepdim=True).clamp_min(1)
        entropy = -(prob * prob.masked_fill(prob == 0, 1.).log()).sum(-1)
        self.add(context_count=keep.expand_as(entropy), empty_count=(~keep).expand_as(entropy),
                 gain_sum=gain.detach().double().sum(-1) / n.clamp_min(1),
                 entropy_sum=entropy * keep,
                 uniform_distance_sq_sum=(prob-neutral[:, :, None, :]).square().sum(-1) * keep)
        if not self.no_null:
            self.add(null_sum=prob[..., -1] * keep)

    @torch.no_grad()
    def outputs(self, final, base, nominal, y, mask):
        def select(x):
            return x.detach().masked_fill(~mask, 0.).transpose(1, 2).double()
        f, b, r, target = map(select, (final, base, nominal, y))
        e0, e, eff = b-target, f-target, f-b
        self.add(output_count=mask.transpose(1, 2), final_sae=e.abs(), final_sse=e.square(),
                 base_sae=e0.abs(), base_sse=e0.square(), nominal_abs=r.abs(),
                 nominal_sq=r.square(), cross=2*e0*eff, effective_sq=eff.square())

    def summary(self):
        for row in self.rows:
            if not row['context_count']:
                for key in ('null_sum','gain_sum','entropy_sum','uniform_distance_sq_sum'):
                    row[key] = None
            b, f, v, c = (row[k] for k in ('base_sse','final_sse','effective_sq','cross'))
            if not abs(f-b-v-c) <= 1e-10 * max(1., b, f, v, abs(c)):
                raise ValueError('effective correction reconciliation')
        return self.rows


def observed_validation(evaluate, model, validation, task, arrays, device, access, stop, epoch, binding):
    spatial = model.spatial
    if spatial.read_observer is not None or task['id'] != binding['task_id']:
        raise ValueError('null read observation scope')
    spatial.read_observer = ReadTotals(task['P'], model.mode == 'no_null')
    try:
        metrics = evaluate(model, validation, task, arrays, device, access, stop, 'validation')
        metrics['null_read'] = dict(epoch=epoch, task_id=task['id'], commit=binding['commit'],
                                    config_sha256=binding['config_sha256'],
                                    positions=spatial.read_observer.summary())
        return metrics
    finally:
        spatial.read_observer = None

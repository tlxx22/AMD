"""P=1 historical candidates. Retain the producer's temporal path and RNG draws."""
import torch
from torch import nn

from .bd_spec import profile_for
from .model_v4 import Chapter4ForecastConditionedModel
from .model_v5 import Chapter4LagReadoutModel
from .model_v7 import Chapter4ContextReadModel
from .model_v15 import Chapter4MessageGateModel
from .model_v17 import Chapter4InnerPairModel
from .spatial_v5 import joint_and_lag, lag_context, corrected_message

CLASSES = {4: Chapter4ForecastConditionedModel, 5: Chapter4LagReadoutModel,
           7: Chapter4ContextReadModel, 15: Chapter4MessageGateModel, 17: Chapter4InnerPairModel}
RESPONSE = ('condition', 'Wm', 'w0', 'left', 'right', 'wq')


class UniformBranch(nn.Module):
    """Link to the retained D. A support element is a (source, offset) pair."""
    def __init__(self, old):
        super().__init__()
        self.offsets = old.offsets
        for key in RESPONSE:
            setattr(self, key, getattr(old, key))

    def aggregate(self, z, state, neighbors, available):
        b, k, n, _ = z.shape
        if neighbors.ndim != 2 or neighbors.size(0) != n or (neighbors < -1).any() or (neighbors >= n).any():
            raise ValueError('invalid padded support')
        if available.shape != (b, k, n) or available.dtype != torch.bool:
            raise ValueError('invalid receiver mask')
        safe = neighbors.clamp_min(0)
        count = torch.zeros_like(available, dtype=torch.long)
        total = torch.zeros_like(z)
        for offset in self.offsets:
            t = torch.arange(k, device=z.device) - offset
            legal = ((t >= 0)[None, :, None, None] & (neighbors >= 0)[None, None]
                     & available[:, :, :, None] & available[:, t.clamp_min(0)][:, :, safe])
            gathered = z[:, t.clamp_min(0)][:, :, safe]
            total = total + gathered.masked_fill(~legal[..., None], 0).sum(-2)
            count = count + legal.sum(-1)
        return total / count.clamp_min(1)[..., None], count > 0


class LinearReadout(nn.Module):
    """All B messages, no D. Flatten only [relation, history, feature]."""
    def __init__(self, old, version):
        super().__init__()
        if old.pred_len != 1:
            raise ValueError('only single target position approved')
        self.version, self.project = version, old.project
        self.geo, self.sem = old.geo, old.sem
        for branch in (self.geo, self.sem):
            for key in RESPONSE:
                delattr(branch, key)
        with torch.random.fork_rng(devices=[]):
            self.C = nn.Linear(2 * 12 * 64, 1, bias=False)
            nn.init.zeros_(self.C.weight)

    def forward(self, h, state, geo, sem, available, q, node_indices=None):
        if q.shape != (h.size(0), 1, h.size(2)) or not torch.isfinite(q).all():
            raise ValueError('expected finite P1 forecast')
        z = self.project(h)
        messages, masks = [], []
        for branch, ids in ((self.geo, geo), (self.sem, sem)):
            if self.version == 4:
                m, valid = branch.aggregate(z, state, ids, available)
            else:
                base, valid, stats = joint_and_lag(branch, z, state, ids, available)
                a = lag_context(branch, z, state, stats[0])
                m, _ = corrected_message(branch, base, stats, a, q[:, 0], 0.)
            messages.append(m.masked_fill(~valid[..., None], 0))
            masks.append(valid)
        packed = torch.stack(messages, 1).permute(0, 3, 1, 2, 4).flatten(2)
        return self.C(packed).transpose(1, 2), masks[0] | masks[1]


def uniform_hidden(s, available):
    total = s.masked_fill(~available[..., None], 0).sum(2, keepdim=True)
    avg = total / available.sum(2, keepdim=True).clamp_min(1)[..., None]
    return avg.expand_as(s).masked_fill(~available[..., None], 0)


class HiddenDeletion(nn.Module):
    def __init__(self, old, version, mode):
        super().__init__()
        self.version, self.mode = version, mode
        shared = {'receiver_embedding'}
        if version != 7:
            shared.update(('tod_embedding', 'dow_embedding'))
        response = {'Q', 'C_D', 'G', 'O'} if version == 15 else {'condition', 'w0', 'left', 'right', 'output'}
        if version == 17:
            response.add('calendar_D')
        for key, _ in list(old.named_children()):
            if key == 'contrast' or (key not in shared and ((key in response) == (mode == 'no_D'))):
                delattr(old, key)
        self.path = old

    def forward(self, s, c, available, node_indices=None, history_calendar=None):
        layer = self.path
        b, k, n, _ = s.shape
        g = None if self.version == 7 else layer.calendar(history_calendar, b)
        if self.mode == 'no_D':
            if self.version == 7:
                msg, _ = layer.aggregate(s, c, available, node_indices)
            else:
                receiver, source = layer.inputs(s, c, available, node_indices)
                msg, _ = layer.messages(s, c, available, receiver, source, g)
            return msg, available
        ids = torch.arange(n, device=s.device) if node_indices is None else node_indices
        if not torch.equal(ids.sort().values, torch.arange(n, device=s.device)):
            raise ValueError('node permutation')
        receiver = layer.receiver_embedding(ids)
        msg = uniform_hidden(s, available)
        if self.version == 15:
            return layer.response(s, msg, c, receiver, g, available), available
        if self.version == 17:
            gamma = layer.calendar_gamma(s, msg, c, receiver, g)
        else:
            r = receiver[None, None].expand(b, k, -1, -1)
            gamma = layer.condition(torch.cat((s, msg, c, r), -1))
        delta = layer.output(layer.w0(msg) + layer.right(layer.left(msg) * gamma))
        return delta.masked_fill(~available[..., None], 0), available


def build_candidate(version, mode, domain, features, nodes):
    if mode not in ('full', 'no_B', 'no_D'):
        raise ValueError('unregistered deletion')
    model = CLASSES[version](len(features), 1, nodes, domain=domain, state_profile=profile_for(domain),
                             features=features, target_idx=0, seed=2024)
    if mode == 'full':
        return model
    s = model.spatial
    if version in (4, 5):
        if mode == 'no_B':
            s.geo, s.sem = UniformBranch(s.geo), UniformBranch(s.sem)
            if version == 5:
                s.no_lag_correction = True
        else:
            model.spatial = LinearReadout(s, version)
    else:
        model.spatial = HiddenDeletion(s, version, mode)
    return model

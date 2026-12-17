"""Post-fusion message gating at the existing target hidden interface."""
import torch
from torch import nn
from torch.nn import functional as F

from .model_v8 import Chapter4CalendarReadModel
from .spatial_v11 import PairScaleSpatialResponse


class GateMoments:
    """Nonpersistent per-validation moments. Only reduced vectors leave the device."""
    def __init__(self):
        self.count = 0
        self.mean = torch.zeros(64, dtype=torch.float64, device='cpu')
        self.m2 = torch.zeros_like(self.mean)
        self.within = torch.zeros(4, dtype=torch.float64, device='cpu')

    @torch.no_grad()
    def add(self, gate, available):
        if gate is None:  # static
            self.count += int(available.sum().item())
            self.mean.fill_(.5)
            return
        values = gate.detach()[available].double()
        n = values.size(0)
        if not n:
            return
        var, mean = torch.var_mean(values, dim=0, correction=0)
        local = values.reshape(n, 4, 16).var(dim=-1, correction=0).mean(0)
        diff = mean.cpu() - self.mean
        total = self.count + n
        self.m2 += var.cpu() * n + diff.square() * (self.count * n / total)
        self.mean += diff * (n / total)
        self.within += local.cpu() * n
        self.count = total

    def summary(self):
        heads = []
        for i in range(4):
            row = dict(head=i, mean=None, variance=None, within_head_variance=None,
                       conditional_variance=None)
            if self.count:
                channels = slice(i*16, (i+1)*16)
                means = self.mean[channels]
                conditional = self.m2[channels].mean() / self.count
                row.update(mean=means.mean().item(),
                           variance=(conditional + means.var(correction=0)).item(),
                           within_head_variance=(self.within[i] / self.count).item(),
                           conditional_variance=conditional.item())
            heads.append(row)
        return dict(valid_context_count=self.count, heads=heads)


class MessageGateSpatial(PairScaleSpatialResponse):
    def __init__(self, nodes, state_dim, seed, *, slots, pred_len, mode):
        if mode not in ('full', 'static_gate', 'headwise'):
            raise ValueError('unknown message gate')
        # Preserve every draw preceding the original B initialization.
        super().__init__(nodes, state_dim, seed, slots=slots, pred_len=pred_len,
                         no_pair=False, reference=False)
        del self.w0, self.left, self.right, self.condition, self.output
        del self.contrast, self.calendar_D
        self.mode = mode
        self.observer = None
        with torch.random.fork_rng(devices=[]):
            torch.random.default_generator.manual_seed(39038)
            self.Q = nn.Linear(144 + state_dim, 32)
            self.C_D = nn.Linear(16, 32, bias=False)
            self.G = nn.Linear(32, 64)
            self.O = nn.Linear(64, 64, bias=False)
            nn.init.xavier_uniform_(self.Q.weight)
            for p in (self.Q.bias, self.C_D.weight, self.G.weight, self.G.bias, self.O.weight):
                nn.init.zeros_(p)

    def gates(self, s, m, c, receiver, g):
        identity = receiver[None, None].expand(*s.shape[:-1], -1)
        u = torch.cat((s, m, c, identity), dim=-1)
        pre = self.Q(u) + self.C_D(g)[:, :, None, :]
        logits = self.G(F.gelu(pre, approximate='none'))
        if self.mode == 'headwise':
            heads = logits.unflatten(-1, (4, 16))
            return heads.mean(-1, keepdim=True).sigmoid().expand_as(heads).flatten(-2)
        return logits.sigmoid()

    def response(self, s, m, c, receiver, g, available):
        if self.mode == 'static_gate':
            h = None
            weighted = 0.5 * m
        else:
            h = self.gates(s, m, c, receiver, g)
            weighted = h * m
        raw = self.O(weighted)
        if self.observer is not None and not self.training:
            self.observer.add(h, available)
        return torch.where(available[..., None], raw, torch.zeros_like(raw))

    def forward(self, s, c, available, node_indices=None, history_calendar=None):
        g = self.calendar(history_calendar, s.shape[0])
        receiver, source = self.inputs(s, c, available, node_indices)
        m, _ = self.messages(s, c, available, receiver, source, g)
        return self.response(s, m, c, receiver, g, available), available


class Chapter4MessageGateModel(Chapter4CalendarReadModel):
    def __init__(self, channels, pred_len, nodes, *, mode='full', domain,
                 state_profile, features, target_idx, seed=2024):
        self.mode = mode
        self.output_steps = pred_len
        super().__init__(channels, pred_len, nodes, domain=domain, state_profile=state_profile,
                         features=features, target_idx=target_idx, seed=seed)

    def _make_spatial(self, nodes, seed):
        return MessageGateSpatial(nodes, self.state_dim, seed,
                                  slots=288 if self.domain.startswith('PEMS') else 24,
                                  pred_len=self.output_steps, mode=self.mode)


def observed_validation(evaluate, model, validation, task, arrays, device, access, stop, epoch, binding):
    spatial = model.spatial
    if spatial.observer is not None or task['id'] != binding['task_id']:
        raise ValueError('gate observation scope')
    spatial.observer = GateMoments()
    try:
        metrics = evaluate(model, validation, task, arrays, device, access, stop, 'validation')
        metrics['message_gate'] = dict(epoch=epoch, task_id=task['id'], commit=binding['commit'],
                                       config_sha256=binding['config_sha256'],
                                       **spatial.observer.summary())
        return metrics
    finally:
        spatial.observer = None

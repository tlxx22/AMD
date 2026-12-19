"""One original time block, three target-only hidden fusion points."""
import math
import torch
from .model_v14 import Chapter4HiddenPairModel
from .bd_spec_v17 import INSERT


class Chapter4InnerPairModel(Chapter4HiddenPairModel):
    def __init__(self, channels, pred_len, nodes, *, mode='full', **kwargs):
        if mode not in INSERT:
            raise ValueError('unknown fusion point')
        super().__init__(channels, pred_len, nodes, mode='full', **kwargs)
        self.fusion_mode = mode
        self.fusion_observer = None

    def forward(self, x, geo=None, sem=None, available=None, node_indices=None,
                spatial_disabled=False, return_diagnostics=False, history_calendar=None):
        mode = self.fusion_mode
        if spatial_disabled or mode == 'v14_reference':
            return super().forward(x, geo, sem, available, node_indices, spatial_disabled,
                                   return_diagnostics, history_calendar)
        if available is None:
            raise ValueError('explicit availability required')
        if x.ndim != 4: raise ValueError('expected synchronous [B,L,N,C]')
        b, l, n, c = x.shape
        v = self.temporal.spec.value
        if (l, c, n) != (v['L'], v['C'], self.nodes): raise ValueError('task shape changed')
        flat = x.permute(0, 2, 1, 3).reshape(b*n, l, c)
        native = self.temporal.model
        diagnostics = {} if return_diagnostics else None
        z = native.revin_layer(flat, 'norm').permute(0, 2, 1)
        stem = native.downsample_layers[0](z.reshape(b*n*c, 1, l))
        h0 = stem.reshape(b*n, c, 64, 12)

        block = native.stages[0].blocks[0]
        a = block.dw(h0.reshape(b*n, c*64, 12))
        a = block.norm(a.reshape(b*n*c, 64, 12)).reshape(b*n, c*64, 12)
        a = block.ffn1act(block.ffn1drop1(block.ffn1pw1(a)))
        h = block.ffn1drop2(block.ffn1pw2(a)).reshape_as(h0)

        def target(value):
            return value[:, self.target_idx].reshape(b, n, 64, 12).permute(0, 3, 1, 2)

        source = target(h)
        delta, valid = self.spatial(source, self._receiver_state(x, flat), available,
                                    node_indices, history_calendar=history_calendar)

        def inject(carrier):
            joined = carrier.clone()
            joined[:, self.target_idx] = (carrier[:, self.target_idx] +
                                          delta.permute(0, 2, 3, 1).reshape(b*n, 64, 12))
            if self.fusion_observer is not None and not self.training:
                self.fusion_observer.add(available, source, target(carrier), delta, target(joined))
            if return_diagnostics:
                diagnostics.update(carrier=carrier, joined=joined)
            return joined

        u = inject(h) if mode == 'full' else h
        mixed = u + self.temporal.v(u, z, flat, diagnostics)
        if mode == 'post_filter':
            mixed = inject(mixed)
        a = mixed.permute(0, 2, 1, 3).reshape(b*n, 64*c, 12)
        a = block.ffn2act(block.ffn2drop1(block.ffn2pw1(a)))
        a = block.ffn2drop2(block.ffn2pw2(a))
        encoded = h0 + a.reshape(b*n, 64, c, 12).permute(0, 2, 1, 3)
        if return_diagnostics:
            diagnostics.update(H_stem=h0, mid=h, H_encoded=encoded, delta_H=delta, spatial_valid=valid)
        h = inject(encoded) if mode == 'late_injection' else encoded
        y0 = native.head(h).permute(0, 2, 1)
        increment = self.temporal.u(h[:, self.target_idx].reshape(b*n, 64*12), diagnostics)
        y = y0.clone()
        y[:, :, self.target_idx] = y0[:, :, self.target_idx] + increment
        y = native.revin_layer(y, 'denorm')
        prediction = y[:, :, self.target_idx].reshape(b, n, v['pred_len']).permute(0, 2, 1)
        if return_diagnostics:
            diagnostics.update(H_after=h)
            return prediction, diagnostics
        return prediction


class FusionTotals:
    fields = ('sum_h2','sum_t2','sum_delta2','sum_t_delta','sum_joined2')

    def __init__(self):
        self.counts = [0]*12
        self.sums = [[0.]*5 for _ in range(12)]

    @torch.no_grad()
    def add(self, mask, h, t, delta, joined):
        if (mask.dtype != torch.bool or mask.ndim != 3 or mask.size(1) != 12 or
                any(x.shape != (*mask.shape, 64) or x.dtype != torch.float32
                    for x in (h, t, delta, joined))):
            raise ValueError('fusion axes or precision')
        axes = (0, 2, 3)
        invalid = ~mask[..., None]

        def selected(x):
            return x.masked_fill(invalid, 0.).detach().double()

        def norm2(x):
            return x.square().sum(axes)

        hh = norm2(selected(h))
        jj = norm2(selected(joined))
        a, d = selected(t), selected(delta)
        rows = torch.stack((mask.sum((0, 2)), hh, norm2(a), norm2(d),
                            (a*d).sum(axes), jj), dim=1).tolist()
        for k, (count, *values) in enumerate(rows):
            self.counts[k] += int(count)
            self.sums[k] = [x+y for x, y in zip(self.sums[k], values, strict=True)]

    def summary(self):
        def row(slot, count, sums):
            if not all(map(math.isfinite, sums)):
                raise ValueError('nonfinite hidden fusion')
            return dict(history_slot=slot, context_count=count, element_count=64*count,
                        **dict(zip(self.fields, sums, strict=True)))
        return dict(slots=[row(i+1, self.counts[i], self.sums[i]) for i in range(12)],
                    all=row('all', sum(self.counts), list(map(sum, zip(*self.sums)))))


def observed_validation(evaluate, model, validation, task, arrays, device, access, stop, epoch, binding):
    mode = model.fusion_mode
    if (model.fusion_observer is not None or mode == 'v14_reference' or
            task['id'] != binding['task_id'] or mode != (task['ablation'] or 'full')):
        raise ValueError('hidden observation scope')
    model.fusion_observer = FusionTotals()
    try:
        metrics = evaluate(model, validation, task, arrays, device, access, stop, 'validation')
        metrics['hidden_fusion'] = dict(schema='hidden_fusion_v1', source='FFN1_output',
                                        epoch=epoch, mode=mode, insertion=INSERT[mode],
                                        task_id=task['id'], commit=binding['commit'],
                                        config_sha256=binding['config_sha256'],
                                        **model.fusion_observer.summary())
        return metrics
    finally:
        model.fusion_observer = None

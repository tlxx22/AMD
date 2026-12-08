"""Post-time spatial reading with explicit calendar, and original late cache path."""
import torch
from .model_v7 import Chapter4ContextReadModel
from .spatial_v8 import CalendarReadSpatialResponse


class Chapter4CalendarReadModel(Chapter4ContextReadModel):
    def __init__(self, channels, pred_len, nodes, *, no_calendar=False, stem_read=False, **kwargs):
        self.no_calendar, self.stem_read = no_calendar, stem_read
        super().__init__(channels, pred_len, nodes, late_injection=True, **kwargs)

    def _make_spatial(self, nodes, seed):
        return CalendarReadSpatialResponse(nodes, self.state_dim, seed,
            slots=288 if self.domain.startswith('PEMS') else 24, no_calendar=self.no_calendar)

    def forward(self, x, geo=None, sem=None, available=None, node_indices=None, spatial_disabled=False, return_diagnostics=False, history_calendar=None):
        if self.stem_read and self.no_calendar:
            return super().forward(x, geo, sem, available, node_indices, spatial_disabled, return_diagnostics)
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
        h_encoded = None if self.stem_read else self.temporal._block(h0, flat, z, diagnostics)
        delta = None
        valid = None
        if not spatial_disabled:
            if available is None: raise ValueError('explicit target availability required')
            state = self._receiver_state(x, flat)
            read_hidden = h0 if self.stem_read else h_encoded
            s = read_hidden[:, self.target_idx].reshape(b, n, 64, 12).permute(0, 3, 1, 2)
            delta, valid = self.spatial(s, state, available, node_indices, history_calendar=history_calendar)
        def inject(h):
            # Clone protects the original autograd stem view; non-target identical at injection.
            out = h.clone()
            out[:, self.target_idx] = h[:, self.target_idx] + delta.permute(0, 2, 3, 1).reshape(b*n, 64, 12)
            return out
        block_input = h0
        h = self.temporal._block(h0, flat, z, diagnostics) if self.stem_read else h_encoded
        before_late = h
        if delta is not None: h = inject(h)
        y0 = native.head(h).permute(0, 2, 1)
        increment = self.temporal.u(h[:, self.target_idx].reshape(b*n, 64*12), diagnostics)
        y = y0.clone()
        y[:, :, self.target_idx] = y0[:, :, self.target_idx] + increment
        y = native.revin_layer(y, 'denorm')
        prediction = y[:, :, self.target_idx].reshape(b, n, v['pred_len']).permute(0, 2, 1)
        if return_diagnostics:
            diagnostics.update(H_stem=h0, H_block_input=block_input, H_before_late=before_late,
                               H_after=h, delta_H=delta, spatial_valid=valid)
            return prediction, diagnostics
        return prediction

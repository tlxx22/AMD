"""v6 injects a stem-derived spatial increment before the protected time block.

Late-injection ablation computes the SAME definition from stem, then inserts it
once after the block. No second time pass, future q or graph support is used.
"""
import torch
from .model_v2 import Chapter4HistoryStateModel
from .spatial_v6 import GlobalRouteSpatialResponse


class Chapter4GlobalRouteModel(Chapter4HistoryStateModel):
    def __init__(self, channels, pred_len, nodes, *, self_only=False, static_response=False, late_injection=False, **kwargs):
        self.self_only = self_only
        self.static_response = static_response
        self.late_injection = late_injection
        super().__init__(channels, pred_len, nodes, **kwargs)

    def _make_spatial(self, nodes, seed):
        return GlobalRouteSpatialResponse(nodes, self.state_dim, seed, self_only=self.self_only, static_response=self.static_response)

    def forward(self, x, geo=None, sem=None, available=None, node_indices=None, spatial_disabled=False, return_diagnostics=False):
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
        delta = None
        valid = None
        if not spatial_disabled:
            if available is None: raise ValueError('explicit target availability required')
            state = self._receiver_state(x, flat)
            s = h0[:, self.target_idx].reshape(b, n, 64, 12).permute(0, 3, 1, 2)
            delta, valid = self.spatial(s, state, available, node_indices)
        def inject(h):
            # Clone protects the original autograd stem view; non-target identical at injection.
            out = h.clone()
            out[:, self.target_idx] = h[:, self.target_idx] + delta.permute(0, 2, 3, 1).reshape(b*n, 64, 12)
            return out
        block_input = inject(h0) if delta is not None and not self.late_injection else h0
        h = self.temporal._block(block_input, flat, z, diagnostics)
        before_late = h
        if delta is not None and self.late_injection: h = inject(h)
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

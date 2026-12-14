"""One post-block target injection and one standardized target correction."""
from .model_v8 import Chapter4CalendarReadModel
from .spatial_v11 import PairScaleSpatialResponse


class Chapter4PairScaleModel(Chapter4CalendarReadModel):
    def __init__(self, channels, pred_len, nodes, *, no_pair=False, receiver_scaled=False,
                 reference=False, **kwargs):
        self.no_pair = no_pair
        self.receiver_scaled = receiver_scaled
        self.reference = reference
        self.output_steps = pred_len
        super().__init__(channels, pred_len, nodes, **kwargs)

    def _make_spatial(self, nodes, seed):
        return PairScaleSpatialResponse(nodes, self.state_dim, seed,
            slots=288 if self.domain.startswith('PEMS') else 24,
            pred_len=self.output_steps, no_pair=self.no_pair, reference=self.reference)

    def forward(self, x, geo=None, sem=None, available=None, node_indices=None,
                spatial_disabled=False, return_diagnostics=False, history_calendar=None):
        if self.reference or spatial_disabled:
            return super().forward(x, geo, sem, available, node_indices, spatial_disabled,
                                   return_diagnostics, history_calendar)
        b, length, n, channels = x.shape
        spec = self.temporal.spec.value
        if (length, channels, n) != (spec['L'], spec['C'], self.nodes) or available is None:
            raise ValueError('task shape or target availability')
        flat = x.permute(0, 2, 1, 3).reshape(b*n, length, channels)
        native = self.temporal.model
        diagnostics = {} if return_diagnostics else None
        z = native.revin_layer(flat, 'norm').permute(0, 2, 1)
        stem = native.downsample_layers[0](z.reshape(b*n*channels, 1, length))
        h0 = stem.reshape(b*n, channels, 64, 12)
        encoded = self.temporal._block(h0, flat, z, diagnostics)
        target = self.target_idx
        s = encoded[:, target].reshape(b, n, 64, 12).permute(0, 3, 1, 2)
        delta, contrast = self.spatial(s, self._receiver_state(x, flat), available,
                                       node_indices, history_calendar=history_calendar)
        h = encoded.clone()
        h[:, target] = encoded[:, target] + delta.permute(0, 2, 3, 1).reshape(b*n, 64, 12)
        y0 = native.head(h).permute(0, 2, 1)
        increment = self.temporal.u(h[:, target].reshape(b*n, 64*12), diagnostics)
        y = y0.clone()
        y[:, :, target] = y0[:, :, target] + increment
        restored = native.revin_layer(y, 'denorm')
        base = restored[:, :, target].reshape(b, n, self.output_steps).transpose(1, 2)
        correction, raw = self._target_correction(contrast, native, b, n, diagnostics)
        prediction = base + correction
        if return_diagnostics:
            diagnostics.update(H_stem=h0, H_block_input=h0, H_before_late=encoded,
                               H_after=h, delta_H=delta, spatial_valid=available,
                               Ybase=base, contrast=raw)
            return prediction, diagnostics
        return prediction

    def _target_correction(self, contrast, native, b, n, diagnostics):
        raw = contrast.transpose(1, 2)
        if self.receiver_scaled:
            return native.revin_layer.stdev[:, :, self.target_idx].reshape(b, 1, n) * raw, raw
        return raw, raw

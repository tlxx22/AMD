from .model_v2 import Chapter4HistoryStateModel
from .spatial_v13 import ForecastTransport
import torch


class Chapter4ForecastTransportModel(Chapter4HistoryStateModel):
    def __init__(self, channels, pred_len, nodes, *, mode='full', **kwargs):
        self.mode, self.output_steps = mode, pred_len
        super().__init__(channels, pred_len, nodes, **kwargs)

    def _make_spatial(self, nodes, seed):
        return ForecastTransport(nodes, self.state_dim, seed,
                                 288 if self.domain.startswith('PEMS') else 24, self.mode)

    def forward(self, x, geo=None, sem=None, available=None, node_indices=None,
                spatial_disabled=False, return_diagnostics=False, history_calendar=None):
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
        y0 = native.head(encoded).permute(0, 2, 1)
        increment = self.temporal.u(encoded[:, target].reshape(b*n, 64*12), diagnostics)
        y = y0.clone()
        y[:, :, target] = y0[:, :, target] + increment
        restored = native.revin_layer(y, 'denorm')
        base = restored[:, :, target].reshape(b, n, self.output_steps).transpose(1, 2)
        prediction = base
        if not spatial_disabled:
            delta = self.spatial(s, self._receiver_state(x, flat), available, node_indices,
                                 history_calendar, base, diagnostics)
            prediction = base + torch.where(available.any(1)[:, None, :], delta, 0.)
        if diagnostics is not None:
            diagnostics.update(qT=base, encoded=encoded, S=s)
            return prediction, diagnostics
        return prediction

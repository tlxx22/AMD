"""Keep the v11 path, condition only the second D readout on target RevIN scale."""
import torch
from torch import nn
from torch.nn import functional as F

from .model_v11 import Chapter4PairScaleModel
from .spatial_v11 import PairScaleSpatialResponse


def coefficient(sigma, mode):
    if mode is None:
        return (sigma - 1) / (sigma + 1)
    if mode == 'unbounded':
        return sigma - 1
    if mode == 'constant_condition':
        return torch.ones_like(sigma)
    raise ValueError('unsupported scale condition')


class ScaleReadResponse(PairScaleSpatialResponse):
    def __init__(self, *args, mode, **kwargs):
        super().__init__(*args, **kwargs)
        self.mode = mode
        self.A = nn.Parameter(torch.zeros_like(self.contrast.weight))

    def _readout(self, features):
        first = super()._readout(features)
        if self.mode == 'v11_reference':
            return first
        return first, F.linear(features, self.A)

    def combine(self, projections, sigma, diagnostics):
        if sigma.requires_grad or not torch.isfinite(sigma).all() or (sigma <= 0).any():
            raise ValueError('invalid target RevIN scale')
        r0, r1 = (r.transpose(1, 2) for r in projections)
        g = coefficient(sigma, self.mode)
        if diagnostics is not None:
            diagnostics.update(r0=r0, r1=r1, sigma=sigma, g=g)
        correction = r0 + g * r1
        return correction, correction


class Chapter4ScaleReadModel(Chapter4PairScaleModel):
    def __init__(self, channels, pred_len, nodes, *, mode=None, **kwargs):
        if mode not in (None, 'unbounded', 'constant_condition', 'v11_reference'):
            raise ValueError('unknown v12 control')
        self.mode = mode
        super().__init__(channels, pred_len, nodes, no_pair=False,
                         receiver_scaled=False, reference=False, **kwargs)

    def _make_spatial(self, nodes, seed):
        return ScaleReadResponse(nodes, self.state_dim, seed,
            slots=288 if self.domain.startswith('PEMS') else 24,
            pred_len=self.output_steps, no_pair=False, reference=False, mode=self.mode)

    def _target_correction(self, contrast, native, b, n, diagnostics):
        if self.mode == 'v11_reference':
            return super()._target_correction(contrast, native, b, n, diagnostics)
        sigma = native.revin_layer.stdev[:, :, self.target_idx].reshape(b, 1, n)
        return self.spatial.combine(contrast, sigma, diagnostics)

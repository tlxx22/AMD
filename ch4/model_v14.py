"""Hidden-only response to the v11 pair message. Controls keep their producer paths."""
from .model_v8 import Chapter4CalendarReadModel
from .model_v11 import Chapter4PairScaleModel
from .spatial_v8 import CalendarReadSpatialResponse
from .spatial_v11 import PairScaleSpatialResponse


class HiddenPairSpatial(PairScaleSpatialResponse):
    def calendar_aggregate(self, s, c, available, g, node_indices=None):
        receiver, source = self.inputs(s, c, available, node_indices)
        message, _ = self.messages(s, c, available, receiver, source, g)
        return message, receiver

    # Use v8's exact calendar, gamma, hidden response and mask. No contrast graph.
    forward = CalendarReadSpatialResponse.forward


class Chapter4HiddenPairModel(Chapter4PairScaleModel):
    def __init__(self, channels, pred_len, nodes, *, mode='full', domain,
                 state_profile, features, target_idx, seed=2024):
        if mode not in ('full', 'no_pair', 'with_contrast', 'no_pair_with_contrast'):
            raise ValueError('unknown hiddenpair cell')
        self.mode = mode
        super().__init__(channels, pred_len, nodes, domain=domain, state_profile=state_profile,
                         features=features, target_idx=target_idx, seed=seed,
                         no_pair=mode in ('no_pair', 'no_pair_with_contrast'),
                         reference=mode == 'no_pair')

    def _make_spatial(self, nodes, seed):
        if self.mode != 'full':
            return super()._make_spatial(nodes, seed)
        return HiddenPairSpatial(nodes, self.state_dim, seed,
                                 slots=288 if self.domain.startswith('PEMS') else 24,
                                 pred_len=self.output_steps, no_pair=False, reference=False)

    def forward(self, x, geo=None, sem=None, available=None, node_indices=None,
                spatial_disabled=False, return_diagnostics=False, history_calendar=None):
        # E00 uses the original v8 aggregate via v11.reference. E10 replaces
        # only that aggregate. Both use v8's post-block injection and readout.
        run = (Chapter4CalendarReadModel.forward if self.mode in ('full', 'no_pair')
               else Chapter4PairScaleModel.forward)
        return run(self, x, geo, sem, available, node_indices, spatial_disabled,
                   return_diagnostics, history_calendar)

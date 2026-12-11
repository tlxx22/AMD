from .model_v8 import Chapter4CalendarReadModel
from .spatial_v10 import SourceLagSpatialResponse


class Chapter4SourceLagModel(Chapter4CalendarReadModel):
    def __init__(self, *args, no_source_value=False, no_receiver_lag=False, **kwargs):
        self.no_source_value = no_source_value
        self.no_receiver_lag = no_receiver_lag
        super().__init__(*args, **kwargs)

    def _make_spatial(self, nodes, seed):
        return SourceLagSpatialResponse(nodes, self.state_dim, seed,
            slots=288 if self.domain.startswith('PEMS') else 24,
            no_source_value=self.no_source_value, no_receiver_lag=self.no_receiver_lag)

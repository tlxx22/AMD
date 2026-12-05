"""v7 reuses the v6 wrapper unchanged, including early/late stem injection."""
from .model_v6 import Chapter4GlobalRouteModel
from .spatial_v7 import ContextReadSpatialResponse


class Chapter4ContextReadModel(Chapter4GlobalRouteModel):
    def __init__(self, channels, pred_len, nodes, *, no_context=False,
                 static_response=False, late_injection=False, **kwargs):
        self.no_context = no_context
        super().__init__(channels, pred_len, nodes, static_response=static_response,
                         late_injection=late_injection, **kwargs)

    def _make_spatial(self, nodes, seed):
        return ContextReadSpatialResponse(nodes, self.state_dim, seed,
            no_context=self.no_context, static_response=self.static_response)

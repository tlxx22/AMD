"""Explicit msgcond-v3 dispatch; inherit the exact v2 state/temporal wrapper."""
from .model_v2 import Chapter4HistoryStateModel
from .spatial_v3 import MessageSpatialResponse


class Chapter4MessageConditionedModel(Chapter4HistoryStateModel):
    def _make_spatial(self,nodes,seed):
        return MessageSpatialResponse(nodes,self.state_dim,seed)

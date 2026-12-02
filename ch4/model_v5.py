"""v5 leaf: unmodified v4 time/head/U/RevIN and forecast-target insertion."""
from .model_v4 import Chapter4ForecastConditionedModel
from .spatial_v5 import LagReadoutSpatialResponse


class Chapter4LagReadoutModel(Chapter4ForecastConditionedModel):
    def __init__(self,channels,pred_len,nodes,*,no_lag_correction=False,shared_readout=False,**kwargs):
        self.no_lag_correction=no_lag_correction;self.shared_readout=shared_readout
        super().__init__(channels,pred_len,nodes,**kwargs)

    def _make_spatial(self,nodes,seed):
        return LagReadoutSpatialResponse(nodes,self.state_dim,self.forecast_len,seed,
            no_lag_correction=self.no_lag_correction,shared_readout=self.shared_readout)

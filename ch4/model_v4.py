"""Forecast-end spatial increment; native time H/head/U/RevIN remain intact."""
import torch
from .model_v2 import Chapter4HistoryStateModel
from .spatial_v4 import ForecastSpatialResponse


class Chapter4ForecastConditionedModel(Chapter4HistoryStateModel):
    def __init__(self,channels,pred_len,nodes,*,uniform_relation=False,no_forecast_condition=False,**kwargs):
        self.forecast_len=pred_len;self.uniform_relation=uniform_relation
        self.no_forecast_condition=no_forecast_condition
        super().__init__(channels,pred_len,nodes,**kwargs)

    def _make_spatial(self,nodes,seed):
        return ForecastSpatialResponse(nodes,self.state_dim,self.forecast_len,seed,
            uniform_relation=self.uniform_relation,no_forecast_condition=self.no_forecast_condition)

    def forward(self,x,geo=None,sem=None,available=None,node_indices=None,spatial_disabled=False,return_diagnostics=False):
        if x.ndim!=4:raise ValueError('expected synchronous [B,L,N,C]')
        b,l,n,c=x.shape;v=self.temporal.spec.value
        if (l,c,n)!=(v['L'],v['C'],self.nodes):raise ValueError('task shape changed')
        flat=x.permute(0,2,1,3).reshape(b*n,l,c);native=self.temporal.model
        diagnostics={} if return_diagnostics else None
        z=native.revin_layer(flat,'norm').permute(0,2,1)
        stem=native.downsample_layers[0](z.reshape(b*n*c,1,l))
        h=stem.reshape(b*n,c,64,12);h=self.temporal._block(h,flat,z,diagnostics)
        y0=native.head(h).permute(0,2,1)
        increment=self.temporal.u(h[:,self.target_idx].reshape(b*n,64*12),diagnostics)
        y=y0.clone();y[:,:,self.target_idx]=y0[:,:,self.target_idx]+increment
        before=y;valid=None;delta=None
        if not spatial_disabled:
            if geo is None or sem is None or available is None:raise ValueError('bound supports/target availability required')
            if available.shape!=(b,l,n) or available.dtype!=torch.bool:raise ValueError('availability bool[B,L,N]')
            state=self._receiver_state(x,flat)
            ht=h[:,self.target_idx].reshape(b,n,64,12).permute(0,3,1,2)
            q=y[:,:,self.target_idx].reshape(b,n,v['pred_len']).permute(0,2,1)
            delta,valid=self.spatial(ht,state,geo,sem,available,q,node_indices)
            y=y.clone();y[:,:,self.target_idx]=y[:,:,self.target_idx]+delta.permute(0,2,1).reshape(b*n,v['pred_len'])
        standard=y
        y=native.revin_layer(y,'denorm')
        prediction=y[:,:,self.target_idx].reshape(b,n,v['pred_len']).permute(0,2,1)
        if return_diagnostics:
            diagnostics.update(H_before=h,H_after=h,standardized_before=before,standardized_after=standard,delta_q=delta,spatial_valid=valid)
            return prediction,diagnostics
        return prediction

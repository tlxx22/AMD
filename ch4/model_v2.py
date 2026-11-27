"""Explicit v2 wrapper; frozen temporal execution and v1 dispatch remain intact."""
from .model import Chapter4Model
from .bd_spec import validate_profile
from .spatial_v2 import HistorySpatialResponse, history_state


class Chapter4HistoryStateModel(Chapter4Model):
    def __init__(self,channels,pred_len,nodes,*,domain,state_profile,features,target_idx=0,seed=2024):
        self.domain=domain;self.state_profile=state_profile;self.features=tuple(features)
        self.state_dim=validate_profile(domain,state_profile,features,target_idx)
        if channels!=len(features) or pred_len!=(12 if state_profile=='PEMS' else 1):
            raise ValueError('v2 profile/shape mismatch')
        super().__init__(channels,pred_len,nodes,target_idx,spatial=True,seed=seed)

    def _make_spatial(self,nodes,seed):
        return HistorySpatialResponse(nodes,self.state_dim,seed)

    def _receiver_state(self,x,flat):
        return history_state(x,self.domain,self.state_profile,self.features,self.target_idx)

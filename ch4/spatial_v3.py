"""v2 B unchanged; zero-extended D conditions on its own aggregated message."""
import torch
from torch import nn
from torch.nn import functional as F
from .spatial_v2 import HistoryRelationBranch, HistorySpatialResponse


class MessageConditionedBranch(HistoryRelationBranch):
    def condition_gamma(self,context,message):
        a=self.condition[0](context)+F.linear(message,self.Wm)
        return self.condition[3](self.condition[2](self.condition[1](a)))


class MessageSpatialResponse(HistorySpatialResponse):
    def __init__(self,nodes,state_dim,seed=2024):
        # Finish every v2 constructor and initialization draw before registration.
        super().__init__(nodes,state_dim,seed)
        self.geo.Wm=nn.Parameter(torch.zeros(32,64))
        self.sem.Wm=nn.Parameter(torch.zeros(32,64))

    def _make_branch(self,offsets,state_dim):
        return MessageConditionedBranch(offsets,state_dim)

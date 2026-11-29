"""Forecast-end D; shared v3 B raw messages, contracted scalar readout."""
import torch
from torch import nn
from torch.nn import functional as F
from .spatial_v3 import MessageSpatialResponse


def temporal_weights(theta,valid):
    if valid.dtype!=torch.bool or valid.ndim!=3 or theta.shape!=(valid.shape[1],):
        raise ValueError('Theta/valid K identity')
    logits=theta[None,:,None].expand_as(valid)
    any_valid=valid.any(1,keepdim=True)
    safe=torch.where(any_valid,logits.masked_fill(~valid,-torch.inf),torch.zeros_like(logits))
    return torch.softmax(safe,1).masked_fill(~valid,0)


class ForecastSpatialResponse(MessageSpatialResponse):
    def __init__(self,nodes,state_dim,pred_len,seed=2024,*,uniform_relation=False,no_forecast_condition=False):
        if pred_len not in (1,12):raise ValueError('fixed P1/P12')
        super().__init__(nodes,state_dim,seed)
        # Preserve every common v3 initialization draw, then remove old Wo entirely.
        del self.output
        self.pred_len=pred_len;self.no_forecast_condition=no_forecast_condition
        self.theta=nn.Parameter(torch.zeros(pred_len,12))
        self.readout=nn.Parameter(torch.zeros(128))
        with torch.random.fork_rng(devices=[]):
            torch.random.default_generator.manual_seed(39026)
            for branch in (self.geo,self.sem):
                branch.uniform_relation=uniform_relation
                branch.wq=nn.Parameter(torch.zeros(32,1))
                if pred_len>1:
                    branch.wp=nn.Parameter(torch.empty(32,1));nn.init.xavier_uniform_(branch.wp)

    def forward(self,h,state,geo,sem,available,q,node_indices=None):
        b,k,n,d=h.shape
        if (k,d)!=(12,64) or q.shape!=(b,self.pred_len,n):raise ValueError('forecast H/q shape')
        if not torch.isfinite(q).all():raise ValueError('nonfinite forecast condition')
        if node_indices is None:node_indices=torch.arange(n,device=h.device)
        z=self.project(h);embedding=self.embedding(node_indices)
        context=torch.cat((z,embedding[None,None].expand(b,k,-1,-1),state),-1)
        outputs=[];masks=[]
        for j,(branch,neighbors) in enumerate(((self.geo,geo),(self.sem,sem))):
            m,valid=branch.aggregate(z,state,neighbors,available)  # raw B, NOT old D output
            masks.append(valid)
            a=branch.condition[0](context)+F.linear(m,branch.Wm)
            low=branch.left(m)
            w=self.readout[j*64:(j+1)*64]
            base=F.linear(m,(w@branch.w0.weight)[None]).squeeze(-1)
            right_w=branch.right.weight.T@w
            positions=[]
            for p in range(self.pred_len):
                pre=a
                if not self.no_forecast_condition:
                    pre=pre+q[:,p,None,:,None]*branch.wq[:,0]
                    if self.pred_len>1:pre=pre+(-1.+2.*p/(self.pred_len-1))*branch.wp[:,0]
                gamma=branch.condition[3](branch.condition[2](branch.condition[1](pre)))
                scalar=base+((low*gamma)*right_w).sum(-1)
                positions.append((temporal_weights(self.theta[p],valid)*scalar).sum(1))
            outputs.append(torch.stack(positions,1))
        return outputs[0]+outputs[1],masks[0]|masks[1]

"""v4 joint message retained exactly; conditional lag correction and p/k readout.

No P-fold source gather and no explicit B,P,K,N,64 response tensor.
"""
import torch
from torch import nn
from torch.nn import functional as F
from .spatial_v4 import ForecastSpatialResponse, temporal_weights


def safe_softmax(logits, legal, dim):
    valid = legal.any(dim, keepdim=True)
    guarded = torch.where(valid, logits.masked_fill(~legal, -torch.inf), torch.zeros_like(logits))
    return torch.softmax(guarded, dim).masked_fill(~legal, 0)


def joint_and_lag(branch, z, state, neighbors, available):
    # Original v4/v2 joint arithmetic order is retained through m0.
    b,k,n,_=z.shape
    if neighbors.ndim!=2 or neighbors.shape[0]!=n or torch.any(neighbors < -1) or torch.any(neighbors >= n):
        raise ValueError('neighbors outside node order or padding')
    if available.shape!=(b,k,n) or available.dtype!=torch.bool:raise ValueError('target availability')
    if not torch.isfinite(z).all() or not torch.isfinite(state).all():raise ValueError('nonfinite hidden/state')
    query,key,value=branch.projections(z,state);safe=neighbors.clamp_min(0)
    keys=[];values=[];masks=[];biases=[]
    for offset in branch.offsets:
        times=torch.arange(k,device=z.device)-offset
        keys.append(key[:,times.clamp_min(0)][:,:,safe]);values.append(value[:,times.clamp_min(0)][:,:,safe])
        masks.append(available[:,times.clamp_min(0)][:,:,safe] & (times>=0)[None,:,None,None]
                     & (neighbors>=0)[None,None] & available[:,:,:,None])
        biases.append(branch.offset_bias[str(offset)] if offset else z.new_zeros(4))
    key=torch.stack(keys,4);value=torch.stack(values,4);legal=torch.stack(masks,-1)
    logits=torch.einsum('bknhf,bknsohf->bknhso',query,key)/4
    logits=logits+torch.stack(biases,-1)[None,None,None,:,None,:]
    support=legal.unsqueeze(3).expand_as(logits)
    flat_legal=support.flatten(-2);flat_logits=logits.flatten(-2)
    valid=flat_legal.any(-1,keepdim=True)
    safe_logits=torch.where(valid,flat_logits.masked_fill(~flat_legal,-torch.inf),torch.zeros_like(flat_logits))
    weights=torch.softmax(safe_logits,-1).masked_fill(~flat_legal,0).reshape(b,k,n,4,neighbors.shape[1],len(branch.offsets))
    m0=torch.einsum('bknhso,bknsohf->bknhf',weights,value).reshape(b,k,n,64)
    # Guard before logsumexp, not afterwards: empty-lag forward AND backward finite.
    lag_valid=support.any(-2)
    guarded=torch.where(lag_valid.unsqueeze(-2),logits.masked_fill(~support,-torch.inf),torch.zeros_like(logits))
    logz=torch.logsumexp(guarded,-2).masked_fill(~lag_valid,0)
    alpha=torch.softmax(guarded,-2).masked_fill(~support,0)
    mu=torch.einsum('bknhso,bknsohf->bknohf',alpha,value).reshape(b,k,n,len(branch.offsets),64)
    pi0=safe_softmax(logz,lag_valid,-1)
    return m0,valid[...,0].any(-1),(mu,logz,pi0,lag_valid)


def lag_context(branch,z,state,mu):
    return F.linear(torch.cat((z,state),-1),branch.lag_Uz)[...,None,:]+F.linear(mu,branch.lag_Um)+branch.lag_bias


def corrected_message(branch,m0,stats,a,q,u):
    mu,logz,pi0,legal=stats
    pre=a+q[:,None,:,None,None]*branch.lag_wq[:,0]
    if hasattr(branch,'lag_wp'):pre=pre+u*branch.lag_wp[:,0]
    correction=F.linear(F.gelu(pre),branch.lag_E).permute(0,1,2,4,3)
    pip=safe_softmax(logz+correction,legal,-1)
    delta=torch.einsum('bknho,bknohf->bknhf',pip-pi0,mu.reshape(*mu.shape[:-1],4,16)).reshape_as(m0)
    return m0+delta,pip


def omega_scalar(branch,m,low,gamma,omega,projected_base=None):
    # One p at a time; separate FP32 vector projections before scalar reduction.
    # No full T[B,P,K,N,64], no change to the old shared-w contraction.
    # Reordering Omega through W0/R changes FP32 backward reductions; project
    # messages first to retain the explicit-response reference's gradient order.
    if projected_base is None:projected_base=branch.w0(m)
    base=(projected_base*omega[None,:,None,:]).sum(-1)
    response=branch.right(low*gamma)
    return base+(response*omega[None,:,None,:]).sum(-1)


class LagReadoutSpatialResponse(ForecastSpatialResponse):
    def __init__(self,nodes,state_dim,pred_len,seed=2024,*,no_lag_correction=False,shared_readout=False):
        super().__init__(nodes,state_dim,pred_len,seed)
        self.no_lag_correction=no_lag_correction;self.shared_readout=shared_readout
        # Complete ALL v4 common initialization before new registration/draws.
        with torch.random.fork_rng(devices=[]):
            torch.random.default_generator.manual_seed(39027)
            for branch in (self.geo,self.sem):
                for name,shape in [('lag_Uz',(32,64+state_dim)),('lag_Um',(32,64)),('lag_wq',(32,1))]+([('lag_wp',(32,1))] if pred_len>1 else []):
                    parameter=nn.Parameter(torch.empty(shape));nn.init.xavier_uniform_(parameter);branch.register_parameter(name,parameter)
                branch.lag_bias=nn.Parameter(torch.zeros(32));branch.lag_E=nn.Parameter(torch.zeros(4,32))
        self.omega=nn.Parameter(torch.zeros(2,pred_len,12,64))

    def forward(self,h,state,geo,sem,available,q,node_indices=None):
        if self.no_lag_correction and self.shared_readout:
            return super().forward(h,state,geo,sem,available,q,node_indices)
        b,k,n,d=h.shape
        if (k,d)!=(12,64) or q.shape!=(b,self.pred_len,n):raise ValueError('forecast H/q shape')
        if not torch.isfinite(q).all():raise ValueError('nonfinite forecast condition')
        if node_indices is None:node_indices=torch.arange(n,device=h.device)
        z=self.project(h);embedding=self.embedding(node_indices)
        context=torch.cat((z,embedding[None,None].expand(b,k,-1,-1),state),-1)
        outputs=[];masks=[]
        for j,(branch,neighbors) in enumerate(((self.geo,geo),(self.sem,sem))):
            if self.no_lag_correction:
                m0,valid=branch.aggregate(z,state,neighbors,available);stats=a_lag=None
            else:
                m0,valid,stats=joint_and_lag(branch,z,state,neighbors,available)
                a_lag=lag_context(branch,z,state,stats[0])
            masks.append(valid);receiver=branch.condition[0](context)
            w=self.readout[j*64:(j+1)*64];right_w=branch.right.weight.T@w
            # m0 is p-independent only when the new lag correction is disabled.
            # shared_readout must not execute any Omega projection.
            omega_base=branch.w0(m0) if self.no_lag_correction and not self.shared_readout else None
            positions=[]
            for p in range(self.pred_len):
                u=0. if self.pred_len==1 else -1.+2.*p/(self.pred_len-1)
                m=m0 if self.no_lag_correction else corrected_message(branch,m0,stats,a_lag,q[:,p],u)[0]
                a=receiver+F.linear(m,branch.Wm);low=branch.left(m)
                # Same old-w contraction/order and tensor shapes as v4; Omega separate.
                base=F.linear(m,(w@branch.w0.weight)[None]).squeeze(-1)
                pre=a+q[:,p,None,:,None]*branch.wq[:,0]
                if self.pred_len>1:pre=pre+u*branch.wp[:,0]
                gamma=branch.condition[3](branch.condition[2](branch.condition[1](pre)))
                scalar=base+((low*gamma)*right_w).sum(-1)
                if not self.shared_readout:scalar=scalar+omega_scalar(branch,m,low,gamma,self.omega[j,p],omega_base)
                positions.append((temporal_weights(self.theta[p],valid)*scalar).sum(1))
            outputs.append(torch.stack(positions,1))
        return outputs[0]+outputs[1],masks[0]|masks[1]

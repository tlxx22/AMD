"""Finite hidden-history offsets and shared multivariate state; no dense N*N expansion."""
import torch
from torch import nn
from .bd_spec import PROFILES, validate_profile


def history_state(x, domain, profile, features, target_idx=0):
    ds = validate_profile(domain, profile, features, target_idx)
    if x.ndim != 4 or x.shape[1] != 12 or x.shape[-1] != len(features):
        raise ValueError('state expects [B,12,N,C]')
    if not torch.isfinite(x).all(): raise ValueError('processed history must be finite')
    b,l,n,c=x.shape
    # Preserve v1 target reduction order exactly, before RevIN; x is never mutated.
    flat=x.permute(0,2,1,3).reshape(b*n,l,c)
    target=flat[:,:,target_idx].float()
    mean=target.mean(1); var=(target-mean[:,None]).square().mean(1)
    summary=torch.stack((mean,torch.log1p(var)),-1).reshape(b,n,2)
    nf=len(PROFILES[profile][0]); current=x[...,:nf]
    delta=torch.cat((torch.zeros_like(current[:,:1]),current[:,1:]-current[:,:-1]),1)
    boundary=x.new_ones((b,l,n,1));boundary[:,0]=0
    state=torch.cat((summary[:,None].expand(-1,l,-1,-1),current,delta,x[...,nf:],boundary),-1)
    if state.shape != (b,12,n,ds) or not torch.isfinite(state).all(): raise ValueError('state finite/shape')
    return state


class HistoryRelationBranch(nn.Module):
    def __init__(self, offsets, state_dim):
        super().__init__();self.offsets=tuple(offsets);self.state_dim=state_dim
        self.q=nn.Linear(64+state_dim,64,bias=False);self.k=nn.Linear(64+state_dim,64,bias=False)
        self.v=nn.Linear(64,64,bias=False);self.w0=nn.Linear(64,64,bias=False)
        self.left=nn.Linear(64,8,bias=False);self.right=nn.Linear(8,64,bias=False)
        self.condition=nn.Sequential(nn.Linear(80+state_dim,32),nn.GELU(),nn.Linear(32,8),nn.Tanh())
        self.offset_bias=nn.ParameterDict({str(d):nn.Parameter(torch.zeros(4)) for d in offsets if d})

    def projections(self,z,state):
        b,k,n,_=z.shape
        if state.shape != (b,k,n,self.state_dim): raise ValueError('receiver/source state shape')
        zs=torch.cat((z,state),-1)
        return (self.q(zs).reshape(b,k,n,4,16),self.k(zs).reshape(b,k,n,4,16),self.v(z).reshape(b,k,n,4,16))

    def condition_gamma(self,context,message):
        # v2 remains receiver-only. v3 overrides this one D operation.
        return self.condition(context)

    def aggregate(self,z,state,neighbors,available):
        b,k,n,_=z.shape
        if neighbors.ndim!=2 or neighbors.shape[0]!=n or torch.any(neighbors < -1) or torch.any(neighbors >= n):
            raise ValueError('neighbors outside node order or padding')
        if available.shape!=(b,k,n) or available.dtype!=torch.bool: raise ValueError('target availability')
        if not torch.isfinite(z).all() or not torch.isfinite(state).all(): raise ValueError('nonfinite hidden/state')
        q,key,value=self.projections(z,state);safe=neighbors.clamp_min(0)
        keys=[];values=[];masks=[];biases=[]
        for offset in self.offsets:
            times=torch.arange(k,device=z.device)-offset
            # Both source key state and V follow source node and source hidden position.
            keys.append(key[:,times.clamp_min(0)][:,:,safe]);values.append(value[:,times.clamp_min(0)][:,:,safe])
            masks.append(available[:,times.clamp_min(0)][:,:,safe] & (times>=0)[None,:,None,None]
                         & (neighbors>=0)[None,None] & available[:,:,:,None])
            biases.append(self.offset_bias[str(offset)] if offset else z.new_zeros(4))
        key=torch.stack(keys,4);value=torch.stack(values,4);legal=torch.stack(masks,-1)
        logits=torch.einsum('bknhf,bknsohf->bknhso',q,key)/4
        logits=logits+torch.stack(biases,-1)[None,None,None,:,None,:]
        legal=legal.unsqueeze(3).expand_as(logits).flatten(-2);logits=logits.flatten(-2)
        valid=legal.any(-1,keepdim=True)
        safe_logits=torch.where(valid,logits.masked_fill(~legal,-torch.inf),torch.zeros_like(logits))
        if getattr(self,'uniform_relation',False):
            safe_logits=torch.zeros_like(safe_logits).masked_fill(~legal,-torch.inf)
            safe_logits=torch.where(valid,safe_logits,torch.zeros_like(safe_logits))
        weights=torch.softmax(safe_logits,-1).masked_fill(~legal,0).reshape(b,k,n,4,neighbors.shape[1],len(self.offsets))
        message=torch.einsum('bknhso,bknsohf->bknhf',weights,value).reshape(b,k,n,64)
        return message,valid[...,0].any(-1)

    def forward(self,z,state,embedding,neighbors,available):
        b,k,n,_=z.shape
        message,valid=self.aggregate(z,state,neighbors,available)
        gamma=self.condition_gamma(torch.cat((z,embedding[None,None].expand(b,k,-1,-1),state),-1),message)
        return self.w0(message)+self.right(self.left(message)*gamma),valid


class HistorySpatialResponse(nn.Module):
    def __init__(self,nodes,state_dim,seed=2024):
        super().__init__()
        if seed!=2024: raise ValueError('v2 fixed seed2024')
        with torch.random.fork_rng(devices=[]):
            torch.random.default_generator.manual_seed(39025)
            self.project=nn.Linear(64,64,bias=False);self.embedding=nn.Embedding(nodes,16)
            self.geo=self._make_branch((0,1,2,4),state_dim);self.sem=self._make_branch((0,1),state_dim)
            self.output=nn.Linear(128,64,bias=False)
            for module in self.modules():
                if isinstance(module,nn.Linear):
                    nn.init.xavier_uniform_(module.weight)
                    if module.bias is not None: nn.init.zeros_(module.bias)
            nn.init.normal_(self.embedding.weight,0,.02)
            nn.init.eye_(self.geo.w0.weight);nn.init.eye_(self.sem.w0.weight);nn.init.zeros_(self.output.weight)

    def _make_branch(self,offsets,state_dim):
        return HistoryRelationBranch(offsets,state_dim)

    def forward(self,h,state,geo,sem,available,node_indices=None):
        if node_indices is None: node_indices=torch.arange(h.shape[2],device=h.device)
        embedding=self.embedding(node_indices);z=self.project(h)
        tg,vg=self.geo(z,state,embedding,geo,available);ts,vs=self.sem(z,state,embedding,sem,available)
        valid=vg|vs;delta=self.output(torch.cat((tg,ts),-1))
        return delta.masked_fill(~valid[...,None],0),valid

"""Three routes CPU only. Synthetic tensors, real parameter keys and production dispatch."""
import copy
import os
import unittest
from pathlib import Path
from unittest.mock import patch

import torch
from torch.nn.functional import gelu
from ch4 import bd_spec_three as spec
from ch4.runtime_io import read, write_new
from ch4.worker import evaluate
from torch.nn import functional as F
import math
from ch4.optimization import optimizer_and_scheduler
from ch4.protocol import resolved_optimization
from ch4.worker import make_model, predict
from tests.test_ch4_bd_v8 import calendar
from tests.test_ch4_bd_v11 import close

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT.parent/'amd-execution-evidence/m7/M7-BD-threepaths-v20-v22-implementation-r1'
FRESH=('full','no_B','no_D')
R20,R21,R22=spec.ROUTES
OUT=Path(os.environ['M7_CPU_EVIDENCE'])
def small():
    for t in read(PACKAGE/'development-plan.json')['tasks']:
        if t['ablation'] is None and (t['domain'], t['H']) in [('UrbanEV',3),('AMS',1),('PEMS08',1)]:
            yield dict(t, N=17)


def model(t, cell):
    torch.manual_seed(2024)
    return make_model(spec.transform(t, spec.key(t['structure']['space']['route'],cell)), {})


def batch(t):
    x = torch.randn(2,17,12,t['C']).transpose(1,2)
    a = torch.ones(2,12,17,dtype=torch.bool)
    a[0,2,1] = False
    return dict(x=x, available=a, history_calendar=calendar(slots=288 if t['P']==12 else 24))



from ch4.spatial_three import Spatial, peers, moments, select, peer_block
from ch4.model_three import Totals, keep_best_nodes, observed_validation
from ch4.imports import sha


def excite(layer):
    with torch.no_grad():
        layer.output.weight.normal_(0, .04)
        if layer.route==R20 and hasattr(layer,'D'):
            layer.D.C2.weight.normal_(0, .08)


def toy(route, mode='full', n=17):
    net=Spatial(n,9,288,route,mode)
    excite(net)
    s,c=[(torch.randn(2,12,n,d)*.3).requires_grad_() for d in (64,9)]
    a=torch.rand(2,12,n)>.2
    a[:,0]=False
    a[:,1]=False
    a[:,1,:1]=True
    a[:,2]=False
    a[:,2,:2]=True
    if n>3:
        a[:,4:8,-1]=False
        a[0,:,-2]=False
    return net,(s,c,a,torch.arange(n),calendar())


def lin(m,x):
    return F.linear(x,m.weight,m.bias)


def sorted_mask(scores, valid, ids, limit):
    # Independent Python sorting on detached scores, with explicit secondary key.
    out=torch.zeros_like(scores,dtype=torch.bool)
    for v,e,row in zip(valid.reshape(-1,len(ids)),scores.detach().reshape(-1,len(ids)),out.reshape(-1,len(ids))):
        order=sorted(v.nonzero().flatten().tolist(),key=lambda i:(-float(e[i]),int(ids[i])))
        row[order[:limit]]=True
    return out


def peer_ref(layer,s,c,z,a,ids,cal):
    b,k,n=a.shape
    tod,day=cal.unbind(-1)
    t=math.tau*((tod*layer.slots).round()/layer.slots)
    w=math.tau*(day/7)
    psi=torch.stack([t.sin(),t.cos(),w.sin(),w.cos()],-1)
    peers=a.any(1)[:,None] & (ids[:,None]!=ids)
    if hasattr(layer,'B'):
        B=layer.B
        p=lin(B.P,F.layer_norm(s,[64]))*a[...,None]
        parts=[slice(i,i+4) for i in range(0,12,4)]
        count=[a[:,i].sum(1)[...,None] for i in parts]
        means=[p[:,i].sum(1)/q.clamp_min(1) for i,q in zip(parts,count)]
        f=torch.cat([*means,c.sum(1)/a.sum(1)[...,None].clamp_min(1),*(q/4 for q in count),
                     B.E.weight[ids].repeat(b,1,1),psi[:,-1:].repeat(1,n,1)],-1)
        e=F.leaky_relu(lin(B.query,f)[:,:,None]+lin(B.key,f)[:,None],.2)
        score=(e@B.att)/4
        peers=sorted_mask(score,peers,ids,32)
    else:
        score=z.new_zeros(b,n,n)
    valid=peers[:,None] & a[:,:,None,:] & a[:,:,:,None]
    q=valid.sum(-1)
    logits=score[:,None].expand_as(valid).masked_fill(~valid,-torch.inf)
    alpha=logits.masked_fill((q==0)[...,None],0).softmax(-1)*valid
    src=z.unsqueeze(2).expand(-1,-1,n,-1,-1)
    mu=(src*alpha[...,None]).sum(3)
    if not hasattr(layer,'D'):
        return mu
    std=((alpha[...,None]*(src-mu.unsqueeze(3)).square()).sum(3)+1e-6).sqrt()-.001
    order=ids.argsort()
    def maximum(x):
        v=x.masked_fill(~valid[...,None],-torch.inf).index_select(3,order).max(3).values
        return v.masked_fill((q==0)[...,None],0.)
    features=torch.cat((mu-z,std,maximum(src)-mu,mu+maximum(-src)),-1)
    h=-(alpha*alpha.clamp_min(1e-30).log()).sum(-1)/q.float().clamp_min(2).log()
    eta=(q*alpha.square().sum(-1)).clamp_min(1e-30).reciprocal().masked_fill(q==0,0.)
    rho=q/peers.sum(-1)[:,None].clamp_min(1)
    cond=torch.cat((z,c,psi.unsqueeze(2).repeat(1,1,n,1),rho[...,None],h[...,None],eta[...,None]),-1)
    D=layer.D
    g=lin(D.C2,gelu(lin(D.C1,cond))).sigmoid()
    return (mu+g*lin(D.W2,gelu(lin(D.W1,features)))).masked_fill((q==0)[...,None],0.)


def graph_ref(B,ids,a):
    x=B.E[ids]
    y=x/x.norm(dim=-1,keepdim=True).clamp_min(1e-6)
    sim=y@y.T
    chosen=sorted_mask(sim,ids[:,None]!=ids,ids,16)
    A=sim.exp()*(chosen|chosen.T)+torch.eye(len(ids))
    A=A*a.unsqueeze(2)*a.unsqueeze(3)
    inv=A.sum(3).clamp_min(1).rsqrt()
    return A*inv[...,None]*inv.unsqueeze(2)


def band_ref(layer,z,ids,a):
    if hasattr(layer,'B'):
        P=graph_ref(layer.B,ids,a)
        low,high=(torch.eye(len(ids))+P)/2,(torch.eye(len(ids))-P)/2
        bands=[]
        for i in range(4):
            x=z
            for j in range(3):
                x=(high if j<i else low)@x
            bands.append(math.comb(3,i)*x)
        m=sum(2*layer.B.omega[i].sigmoid()*x for i,x in enumerate(bands))
    else:
        bands=[z*.25]*4
        m=z
    if not hasattr(layer,'D'):
        return m
    g=[lin(op,x) for op,x in zip(layer.D.U,bands)]
    terms=[(g[i]*g[j].tanh()+g[j]*g[i].tanh())/2 for i in range(4) for j in range(i+1,4)]
    return m+sum(lin(w,x) for w,x in zip(layer.D.W,terms))/math.sqrt(6)


def context_ref(layer,z,a):
    if hasattr(layer,'B'):
        e=gelu(lin(layer.B.W1,F.layer_norm(z,[64])))
        u=(2*lin(layer.B.W2,e).tanh()).exp()
    else:
        u=torch.ones_like(z[...,:4])
    out=[]
    for i in range(z.shape[2]):
        good=a.clone()
        good[:,:,i]=False
        w=u*good[...,None]
        numer=(z*w.repeat_interleave(16,-1)).sum(2)
        den=w.sum(2).repeat_interleave(16,-1)
        out.append(torch.where(a[:,:,i,None],numer/den.masked_fill(den==0,1.),0.))
    return torch.stack(out,2) if out else z*0


def interaction_ref(D,s,c,m):
    q=lin(D.q,torch.cat((F.layer_norm(s,[64]),c),-1)).tanh()
    v=lin(D.Wm,m).tanh()
    terms=[lin(D.A[i],q).tanh()*lin(D.B[i],v).tanh() for i in range(4)]
    return lin(D.WJ,sum(terms)*.5)


def dense(layer,data):
    s,c,a,ids,cal=data
    s,c=(x.masked_fill(~a[...,None],0.) for x in (s,c))
    z=lin(layer.value,torch.cat((s,c),-1))
    if layer.route==R20:
        r=peer_ref(layer,s,c,z,a,ids,cal)
    elif layer.route==R21:
        r=band_ref(layer,z,ids,a)
    else:
        r=context_ref(layer,z,a)
        if hasattr(layer,'D'):
            r=r+interaction_ref(layer.D,s,c,r)
    return lin(layer.output,r).masked_fill(~a[...,None],0.)


class IThree(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        torch.set_num_threads(2)

    def setUp(self):
        torch.manual_seed(921)

    def test_01(self):
        rows=[]
        plan=read(PACKAGE/'development-plan.json')
        for t,row in zip(plan['tasks'],read(PACKAGE/'resource-assessment.json')['rows'],strict=True):
            mode=t['ablation'] or 'full'
            torch.manual_seed(2024)
            rng=torch.get_rng_state()
            route=t['structure']['space']['route']
            self.assertEqual(route,row['route'])
            seed={R20:42020,R21:42120,R22:42220}[route]
            from ch4 import spatial_three
            with patch.object(spatial_three,'private',wraps=spatial_three.private) as priv:
                layer=Spatial(t['N'],{3:9,4:11,11:20}[t['C']],288 if t['P']==12 else 24,route,mode)
                self.assertEqual([a.args[0] for a in priv.call_args_list],
                    [39070]+([seed] if mode!='no_B' else [])+([seed+1] if mode!='no_D' else []))
            self.assertTrue(torch.equal(rng,torch.get_rng_state()))
            common=Spatial(t['N'],layer.d,layer.slots,R20,'full')
            self.same(layer.value,common.value)
            self.same(layer.output,common.output)
            self.assertFalse(layer.output.weight.count_nonzero())
            self.assertEqual(hasattr(layer,'B'),mode!='no_B')
            self.assertEqual(hasattr(layer,'D'),mode!='no_D')
            if hasattr(layer,'B'):
                self.assertEqual(type(layer.B).__name__,{R20:'Segments',R21:'Bands',R22:'Scores'}[route])
            if hasattr(layer,'D'):
                self.assertEqual(type(layer.D).__name__,{R20:'Distribution',R21:'Products',R22:'Interaction'}[route])
            if mode!='no_D' and route==R20:
                self.assertTrue((layer.D.C2.weight==0).all())
                self.assertTrue((layer.D.C2.bias==-2).all())
            m=model(t,mode)
            end=torch.get_rng_state()
            ref=model(t,'full')
            self.assertTrue(torch.equal(end,torch.get_rng_state()))
            self.assertEqual(m.mode,mode)
            for key,p in m.state_dict().items():
                self.assertTrue(torch.equal(p,ref.state_dict()[key]),key)
            for key,p in layer.state_dict().items():
                self.assertTrue(torch.equal(p,m.spatial.state_dict()[key]),key)
            counts={k:0 for k in ('time','B','D','shared')}
            params=dict(m.named_parameters())
            for key,p in params.items():
                k=key.split('.')[1]
                counts['time' if key.startswith('temporal.') else k if k in ('B','D') else 'shared']+=p.numel()
            self.assertEqual((t['domain'],t['H'],mode,counts),(row['domain'],row['H'],row['mode'],row['counts']))
            tiny=dict(t,N=17)
            toy_net=model(tiny,mode)
            toy_net(**batch(tiny)).square().mean().backward()
            off={k for k,p in toy_net.named_parameters() if p.grad is None}
            independent=copy.deepcopy(m.temporal)
            independent(torch.randn(4,12,t['C'])).square().mean().backward()
            self.assertEqual(off,{'temporal.'+k for k,p in independent.named_parameters() if p.grad is None})
            idle=sum(params[k].numel() for k in off)
            import hashlib
            digests={k:hashlib.sha256(p.detach().numpy().tobytes()).hexdigest() for k,p in params.items()}
            rows.append(dict(initial_sha256=digests,id=t['id'],mode=mode,registered=sum(counts.values()),counts=counts,
                             off=sorted(off),inactive=idle,connected=sum(counts.values())-idle))
        self.assertEqual(len(rows),66)
        write_new(OUT/'parameters.json',rows)

    def test_02(self):
        binding=read(PACKAGE/'development-plan.json')['source_binding']
        for rel in ('moderntcn_dev_v10/model.py','moderntcn_dev_v9/model.py','moderntcn_dev_v3/modules.py'):
            self.assertEqual(sha(ROOT/rel),binding[str(ROOT/rel)])
            self.assertEqual(sha(ROOT/rel),sha(ROOT.parent/'CH4-v10-BD-v19'/rel))
        saved={}
        for t in small():
            temporal=model(t,'full').temporal
            self.same(temporal,saved.setdefault(t['domain'],temporal))
            for mode in FRESH if t['domain']!='AMS' else ['full']:
                for train in [True,False]:
                    self.time_check(t,mode,train)

    def compare(self,m,ref,y,z,inputs):
        close(y,z)
        cot=torch.randn_like(y)/100
        def grads(net,out):
            items=dict(net.named_parameters(),**inputs)
            return dict(zip(items,torch.autograd.grad(out,tuple(items.values()),cot,allow_unused=True)))
        left,right=grads(m,y),grads(ref,z)
        self.assertEqual(set(left),set(right))
        for name,v in left.items():
            with self.subTest(parameter=name):
                if v is None:self.assertIsNone(right[name])
                else:close(v,right[name])
        return left


    def test_03(self):
        for t in small():
            for mode in FRESH if t['domain']!='AMS' else ['full']:
                with self.subTest(task=t['id'],mode=mode):
                    m=model(t,mode).eval()
                    excite(m.spatial)
                    ref=copy.deepcopy(m)
                    data=batch(t)
                    x=data['x'].requires_grad_()
                    pred,d=m(**data,return_diagnostics=True)
                    y,delta=self.oracle(ref,data)
                    close(d['delta'],delta)
                    self.assertGreater(delta.norm(),0)
                    other=[i for i in range(t['C']) if i!=m.target_idx]
                    self.assertTrue(torch.equal(d['encoded'][:,other],d['joined'][:,other]))
                    self.compare(m,ref,pred,y,dict(x=x))

    def test_04(self):
        log=[]
        for t in small():
            if t['domain']=='AMS':continue
            for mode in FRESH:
                m=model(t,mode)
                data=batch(t)
                opt,sch=optimizer_and_scheduler(m,t['training'],2)
                self.assertEqual(sch.total_steps,t['training']['max_epochs']*2)
                self.assertEqual(opt.param_groups[0]['weight_decay'],1e-4 if t['P']==12 else 1e-5)
                for step in range(4):
                    if step==3:
                        clone=model(t,mode)
                        clone.load_state_dict(m.state_dict())
                        opt2,sch2=optimizer_and_scheduler(clone,t['training'],2)
                        opt2.load_state_dict(copy.deepcopy(opt.state_dict()))
                        sch2.load_state_dict(sch.state_dict())
                        saved=torch.get_rng_state()
                        (clone(**data)-1).square().mean().backward()
                        torch.nn.utils.clip_grad_norm_(clone.parameters(),5,error_if_nonfinite=True)
                        opt2.step()
                        sch2.step()
                        torch.set_rng_state(saved)
                    opt.zero_grad(set_to_none=True)
                    loss=(m(**data)-1).square().mean()
                    loss.backward()
                    params=dict(m.named_parameters())
                    before={k:p.detach().clone() for k,p in params.items()}
                    grad={k:None if p.grad is None else float(p.grad.norm()) for k,p in params.items()}
                    norm=torch.nn.utils.clip_grad_norm_(m.parameters(),5,error_if_nonfinite=True)
                    lr=sch.get_last_lr()
                    opt.step()
                    sch.step()
                    if step==3:
                        self.same(m,clone)
                        self.assertEqual(sch.state_dict(),sch2.state_dict())
                    self.assertEqual(sch.last_epoch,step+1)
                    self.assertTrue(torch.isfinite(loss))
                    for k,p in params.items():
                        self.assertTrue(torch.isfinite(p).all())
                        self.assertEqual(p in opt.state,grad[k] is not None)
                        if k.startswith('spatial.'):
                            self.assertFalse(mode!='full' and k.startswith('spatial.'+mode[-1]+'.'))
                            self.assertIsNotNone(grad[k])
                            if step==0 and not k.startswith('spatial.output'):self.assertEqual(grad[k],0)
                            if step==1 and k.startswith('spatial.D.') and 'C1' in k:self.assertEqual(grad[k],0)
                        if p in opt.state:
                            for a in opt.state[p].values():self.assertTrue(torch.isfinite(a).all())
                    for k,start in [('output',0),('value',1),('B.query',1),('D.C1',2),('D.C2',1),('D.WJ',1),('B.W1',1),('D.U.0',1)]:
                        key='spatial.'+k+'.weight'
                        if key in params and step>=start:self.assertGreater(grad[key],0,key)
                    log.append(dict(route=m.route,mode=mode,domain=t['domain'],step=step+1,loss=float(loss),before_clip=float(norm),
                        lr=lr,decay=opt.param_groups[0]['weight_decay'],gradient_norm=grad,adam=[k for k,p in params.items() if p in opt.state],
                        change={k:float((p.detach()-before[k]).norm()) for k,p in params.items()}))
        write_new(OUT/'startup.json',log)

    def test_05(self):
        import tempfile
        class Loader(list):
            dataset=range(4)
        for t in small():
            if t['domain']=='AMS':continue
            for mode in FRESH:
                m=model(t,mode).eval()
                excite(m.spatial)
                b=batch(t)
                b['available'][:,4]=False
                b['available'][1,:,1]=False
                obs=Totals(mode,m.route)
                m.observer=obs
                rng=torch.get_rng_state()
                pred,d=m(**b,return_diagnostics=True)
                end=torch.get_rng_state()
                pred.sum().backward()
                grads={k:p.grad.clone() for k,p in m.named_parameters() if p.grad is not None}
                m.zero_grad(set_to_none=True)
                m.observer=None
                torch.set_rng_state(rng)
                y=m(**b)
                self.assertTrue(torch.equal(pred,y) and torch.equal(end,torch.get_rng_state()))
                y.sum().backward()
                for k,p in m.named_parameters():
                    if k in grads:self.assertTrue(torch.equal(p.grad,grads[k]),k)
                b.update(y=torch.randn_like(y),mask=torch.ones_like(y,dtype=torch.bool),origin=torch.arange(2))
                b['mask'][0,:,1]=False
                obs.outputs(pred,b['y'],b['mask'])
                stats,nodes=obs.summary()
                err=pred.double()-b['y'].double()
                for i,row in enumerate(nodes):
                    e=err[:,:,i][b['mask'][:,:,i]]
                    self.assertEqual(row['count'],e.numel())
                    self.assertAlmostEqual(row['sum_abs_error'],float(e.abs().sum()),12)
                    self.assertAlmostEqual(row['sum_squared_error'],float(e.square().sum()),12)
                mask=b['available']
                def get(k):return d[k][:,t['target_idx']].reshape(2,17,64,12).permute(0,3,1,2)
                s,j=get('encoded'),get('joined')
                self.assertTrue(torch.equal(s+d['delta'],j))
                for k,row in enumerate(stats['hidden']):
                    a=mask.clone()
                    if k<12:a[:,torch.arange(12)!=k]=False
                    u,v,w=s[a].double(),d['delta'][a].double(),j[a].double()
                    self.assertEqual(row['element_count'],u.numel())
                    for key,val in zip(('carrier_sq_sum','delta_sq_sum','carrier_delta_sum','joined_sq_sum'),(u*u,v*v,u*v,w*w)):
                        self.assertTrue(math.isclose(row[key],float(val.sum()),abs_tol=1e-12,rel_tol=1e-12))
                    if not u.numel():self.assertIsNone(row['cosine']);self.assertIsNone(row['ratio'])
                rows=stats['slots']
                self.assertEqual(len(rows),13)
                self.assertEqual(rows[4]['context_count'],0)
                self.assertIsNotNone(rows[4]['reason'])
                self.assertEqual(rows[-1]['context_count'],int(mask.sum()))
                self.assertEqual(stats['theta'] is not None,m.route==R21 and mode!='no_B')
                self.assertEqual(stats['bridge'] is not None,m.route==R21 and mode=='no_B')
                fields=rows[-1]['sums']
                self.assertEqual({R20:'gate',R21:'pair_01_sq',R22:'rank_0_sq'}[m.route] in fields,mode!='no_D')
                for k,v in fields.items():
                    self.assertTrue(math.isclose(v,math.fsum(r['sums'][k] for r in rows[:-1]),rel_tol=1e-12,abs_tol=1e-12))
                if m.route in (R20,R22):
                    self.assertEqual(fields['nonempty']+fields['empty'],int(mask.sum()))
                if mode!='no_D' and m.route in (R20,R22):
                    lhs=fields['R_sq']
                    rhs=(fields['mu_sq']+fields['Delta_sq']+2*fields['mu_Delta_dot'] if m.route==R20
                         else fields['M_sq']+fields['I_sq']+2*fields['M_I_dot'])
                    self.assertTrue(math.isclose(lhs,rhs,rel_tol=1e-5,abs_tol=1e-6))
                if m.route==R21:
                    self.assertLess(fields['reconstruction_sq'],1e-6)
                with tempfile.TemporaryDirectory() as tmp:
                    args=(m,Loader([b,b]),t,{'target_scale':[1.]*17},'cpu',Path(tmp)/'log',lambda:None)
                    with patch.object(m,'forward',wraps=m.forward) as run:
                        val=observed_validation(evaluate,*args,2,dict(commit='fixture',config_sha256='fixture'))
                        self.assertEqual(run.call_count,2)
                    self.assertEqual(val['hidden_fusion']['all']['context_count'],int(mask.sum())*2)
                    self.assertEqual(val['threepaths']['mode'],mode)
                    self.assertIsNone(m.observer)
                    keep_best_nodes(val,True)
                    rows=val['best_node_aggregate']['nodes']
                    base=val['formal_train_standardized']
                    self.assertEqual(sum(r['count'] for r in rows),base['count'])
                    for k,f in [('sae','sum_abs_error'),('sse','sum_squared_error')]:
                        self.assertTrue(math.isclose(base[k],sum(r[f] for r in rows),rel_tol=1e-12,abs_tol=1e-12))
                    keep_best_nodes(val,False)
                    self.assertNotIn('best_node_aggregate',val)
                    plain=evaluate(*args,'test')
                    self.assertNotIn('threepaths',plain)
                    self.assertEqual(base,plain['formal_train_standardized'])
                    with self.assertRaises(ZeroDivisionError):
                        observed_validation(lambda *args:1/0,*args,3,{})
                    self.assertIsNone(m.observer)
                    m.train()
                    with patch.object(Totals,'hidden',side_effect=AssertionError):m(**{k:b[k] for k in ('x','available','history_calendar')})

    def same(self, a, b):
        for n,v in a.state_dict().items():
            self.assertTrue(torch.equal(v,b.state_dict()[n]),n)
        for n,v in a.named_buffers():
            self.assertTrue(torch.equal(v,dict(b.named_buffers())[n]),n)


    def time_check(self,t,cell,train):
        m=model(t,cell).train(train)
        ref=copy.deepcopy(m.temporal)
        b=batch(t)
        flat=b['x'].transpose(1,2).reshape(34,12,t['C'])
        start=torch.get_rng_state()
        target=ref(flat)[:,:,t['target_idx']].reshape(2,17,t['P']).transpose(1,2)
        end=torch.get_rng_state()
        torch.set_rng_state(start)
        calls=[]
        def capture(name):
            return lambda *args:calls.append(name)
        for name,module in [('rev',m.temporal.model.revin_layer),('V',m.temporal.v),
                            ('head',m.temporal.model.head),('U',m.temporal.u),('BD',m.spatial)]:
            module.register_forward_hook(capture(name))
        got=m(**b)
        self.assertEqual(calls,['rev','V','BD','head','U','rev'])
        self.assertTrue(torch.equal(end,torch.get_rng_state()) and torch.equal(got,target))
        self.same(ref,m.temporal)

    def oracle(self,m,data):
        raw,a,cal=data['x'],data['available'],data['history_calendar']
        _,_,n,C=raw.shape
        X=raw.transpose(1,2).flatten(0,1)
        tm=m.temporal
        net=tm.model
        Z=net.revin_layer(X,'norm').transpose(1,2)
        H=net.downsample_layers[0](Z.reshape(-1,1,12)).view(2*n,C,64,12)
        block=net.stages[0].blocks[0]
        def ffn(v,i):
            op=lambda s:getattr(block,'ffn'+str(i)+s)
            return op('drop2')(op('pw2')(op('act')(op('drop1')(op('pw1')(v)))))
        v=block.dw(H.flatten(1,2)).reshape(-1,64,12)
        mid=ffn(block.norm(v).reshape(2*n,-1,12),1).reshape_as(H)
        idx=m.target_idx
        mixed=mid+tm.v(mid,Z,X)
        f=ffn(mixed.transpose(1,2).flatten(1,2),2)
        encoded=H+f.reshape(2*n,64,C,12).transpose(1,2)
        s=encoded[:,idx].reshape(2,n,64,12).permute(0,3,1,2)
        hidden=dense(m.spatial,(s,m._receiver_state(raw,X),a,torch.arange(n),cal))
        embed=torch.zeros_like(encoded)
        embed[:,idx]=hidden.permute(0,2,3,1).flatten(0,1)
        out=encoded+embed
        y=net.head(out).transpose(1,2).clone()
        y[:,:,idx]=y[:,:,idx]+tm.u(out[:,idx].flatten(1))
        return net.revin_layer(y,'denorm')[:,:,idx].view(2,n,-1).transpose(1,2),hidden

    def vjp(self,route,n=17,modes=FRESH):
        for mode in modes:
            with self.subTest(route=route,mode=mode,n=n):
                layer,data=toy(route,mode,n)
                ref=copy.deepcopy(layer)
                s,c,a,ids,cal=data
                grads=self.compare(layer,ref,layer(*data),dense(ref,data),dict(s=s,c=c))
                for name,x in grads.items():
                    self.assertIsNotNone(x,name)
                    self.assertTrue(torch.isfinite(x).all(),name)
                for x in (grads['s'],grads['c']):
                    self.assertEqual(x[~a].count_nonzero(),0)
                for group in ('B','D'):
                    self.assertEqual(hasattr(layer,group),mode!='no_'+group)
                    values=[g for k,g in grads.items() if k.startswith(group+'.')]
                    if values:
                        self.assertGreater(sum(g.norm() for g in values),0)
                    else:
                        self.assertEqual(mode,'no_'+group)
                if route==R21 and mode!='no_B':
                    self.assertGreater(grads['B.E'].norm(),0)
                    self.assertGreater(grads['B.omega'].norm(),0)
                if route==R22 and mode!='no_B':
                    self.assertGreater(grads['B.W2.weight'].norm(),0)

    def permute(self,layer,data):
        s,c,a,ids,cal=data
        p=torch.randperm(len(ids))
        got=layer(s[:,:,p],c[:,:,p],a[:,:,p],ids[p],cal)
        close(got,layer(*data)[:,:,p])

    def chunks(self,route):
        records={}
        for mode in FRESH:
            net,data=toy(route,mode,35)
            # Exercise actual multi-block backward recomputation even on tiny fixtures.
            dense_net=copy.deepcopy(net)
            net.edge_chunk=83
            net.score_chunk=9
            net.stat_chunk=6
            if route==R21 and hasattr(net,'B'):
                self.assertGreater(len(net.B.graph(data[3],data[2])[0]),net.edge_chunk)
            with self.subTest(route=route,mode=mode,checkpoint='multi-block vs dense'):
                self.compare(net,dense_net,net(*data),dense(dense_net,data),dict(s=data[0],c=data[1]))
            net.edge_chunk=4096
            net.score_chunk=64
            net.stat_chunk=8 if mode=='no_B' else 32
            alt=copy.deepcopy(net)
            alt.use_cp=False
            alt.edge_chunk=97
            alt.score_chunk=11
            alt.stat_chunk=7
            seen=[]
            def stash(x):
                seen.append(list(x.shape))
                return x
            with torch.autograd.graph.saved_tensors_hooks(stash,lambda x:x):
                y=net(*data)
            records[mode]=seen
            self.assertFalse(any(35 in x and 64 in x and len(x)>=5 for x in seen))
            self.compare(net,alt,y,alt(*data),dict(s=data[0],c=data[1]))
            with patch('ch4.spatial_three.checkpoint',side_effect=AssertionError):
                close(net.eval()(*data),y)
        write_new(OUT/(route+'-saved-shapes.json'),records)

    def test_07(self):
        for n in (7,35):
            for mode in FRESH:
                net,data=toy(R20,mode,n)
                close(net(*data),dense(net,data))

    def test_08(self):
        self.vjp(R20,35,('full',))

    def test_09(self):
        for mode in FRESH:
            net,data=toy(R20,mode)
            s,c,a,ids,cal=data
            y=net(*data)
            self.assertTrue(torch.isfinite(y).all())
            self.assertEqual(y[:,:2].count_nonzero(),0)
            self.assertEqual(y[~a].count_nonzero(),0)
            close(y,dense(net,data))
            a[:]=False
            self.assertEqual(net(*data).count_nonzero(),0)
            a[:,:,:2]=True
            close(net(*data),dense(net,data))

    def test_10(self):
        net,data=toy(R20,n=36)
        with torch.no_grad():
            net.B.att.zero_()
        self.permute(net,data)
        ids=torch.randperm(36)
        valid=ids[:,None]!=ids
        j=select(torch.zeros(36,36),valid,ids,32)
        for i in range(36):
            self.assertEqual(ids[j[i]].tolist(),sorted(set(range(36))-{int(ids[i])})[:32])
        # ID 1 beats ID 2 on a tied maximum even though ID 2 scores higher.
        ids=torch.tensor([2,0,1])
        e=torch.tensor([[[4.,9.,-2.]]])
        allowed=(ids!=0).view(1,1,3)
        j=select(e,allowed,ids,2)
        z=torch.ones(1,12,3,64,requires_grad=True)
        a=torch.ones(1,12,3,dtype=torch.bool)
        result=peer_block(net.D,z,a,z[:,:,1:2],torch.zeros(1,12,1,9),a[:,:,1:2],
                          torch.zeros(1,12,1,4),j,allowed.gather(2,j),e.gather(2,j))
        _,alpha,mu,_,upper,lower,*_=result
        self.assertGreater(alpha[0,0,0,1],alpha[0,0,0,0])
        for value in (upper+mu,mu-lower):
            g=torch.autograd.grad(value.sum(),z,retain_graph=True)[0]
            self.assertTrue(torch.equal(g,(ids==1).float()[None,None,:,None].expand_as(z)))
        self.assertEqual(result[3].abs().max(),0)

    def test_11(self):
        self.vjp(R20,17,('no_B','no_D'))

    def test_12(self):
        self.chunks(R20)
        values=torch.tensor([8191.,8193.]).view(1,2,1)
        ok=torch.ones(1,2,dtype=torch.bool)
        w=torch.full((1,2),.5)
        for x in (values,torch.ones_like(values)):
            mu=(w[...,None]*x).sum(1)
            sig,upper,lower=moments(x,w,ok,mu)
            diff=(x[:,1]-x[:,0])/2
            close(sig,(diff.square()+1e-6).sqrt()-.001)
            close(upper,diff)
            close(lower,diff)
        net,data=toy(R20,n=35)
        s,c,a,ids,cal=data
        s=s[:,:,:1].expand_as(s)
        c=c[:,:,:1].expand_as(c)
        y=net(s,c,a,ids,cal)
        live=a & (a.sum(2,keepdim=True)>1)
        ref=net.output(net.value(torch.cat([s,c],-1)))
        close(y,ref*live[...,None])

    def test_13(self):
        for n in (1,7,29):
            layer,(_,_,a,ids,_)=toy(R21,n=n)
            r,s,w,d=layer.B.graph(ids,a)
            self.assertLessEqual(len(r),33*n)
            self.assertEqual(len((n*r+s).unique()),len(r))
            self.assertEqual(int((r==s).sum()),n)
            p=w.new_zeros(2,12,n,n)
            p[:,:,r,s]=w
            close(p,graph_ref(layer.B,ids,a))
            close(p,p.transpose(-2,-1))
            self.assertEqual(d[~a].count_nonzero(),0)
            self.assertTrue((d[a]>=1).all())

    def test_14(self):
        net,(s,_,a,ids,_)=toy(R21,n=21)
        z=(s*a[...,None]).detach()
        m,bands=net.B(z,a,ids,4096,False,None)
        p=graph_ref(net.B,ids,a)
        close(sum(bands),z)
        eye=torch.eye(len(ids))
        for i,f in enumerate(bands):
            matrix=torch.linalg.matrix_power(eye+p,3-i)@torch.linalg.matrix_power(eye-p,i)
            close(f,(math.comb(3,i)/8)*(matrix@z))
        close(m,.75*z+.25*(p@z))

    def test_15(self):
        self.vjp(R21,23,('full',))

    def test_16(self):
        self.vjp(R21,19,('no_B','no_D'))
        layer,(s,_,a,ids,_)=toy(R21,'no_D')
        z=s*a[...,None]
        m,_=layer.B(z,a,ids,4096,False,None)
        close(m,.75*z+.25*(graph_ref(layer.B,ids,a)@z))
        self.assertGreater((m-z).norm(),0)
        layer,data=toy(R21,'no_B')
        layer(*data).square().sum().backward()
        for p in layer.D.parameters():
            self.assertGreater(p.grad.norm(),0)

    def test_17(self):
        layer,data=toy(R21,n=24)
        s,c,a,ids,cal=data
        with torch.no_grad():
            layer.B.E.fill_(.25)
        self.permute(layer,data)
        close(layer(*data),dense(layer,data))
        r,j,w,_=layer.B.graph(ids,a)
        self.assertEqual(w[:,0].count_nonzero(),0)
        self.assertTrue(torch.equal(w[:,1].sum(-1),torch.ones(2)))
        self.assertGreater((r==0).sum(),17)
        self.assertEqual(((r==1)&(j==2)).sum(),1)

    def test_18(self):
        self.chunks(R21)
        net,(s,_,a,ids,_)=toy(R21,n=19)
        r,j,w,_=net.B.graph(ids,a)
        y=sum(net.B.edge_block(s,x,y,v) for x,y,v in zip(r.split(71),j.split(71),w.split(71,-1)))
        matrix=w.new_zeros(2,12,19,19)
        matrix[:,:,r,j]=w
        ref=matrix@s
        close(y,ref)
        cot=torch.randn_like(y)/100
        items=(s,w,net.B.E)
        for l,h in zip(torch.autograd.grad(y,items,cot,retain_graph=True),torch.autograd.grad(ref,items,cot)):
            close(l,h)

    def test_19(self):
        for mode in FRESH:
            net,data=toy(R22,mode)
            s,c,a,ids,cal=data
            z=s*a[...,None]
            close(peers(z,a,getattr(net,'B',None),None),context_ref(net,z,a))
            close(net(*data),dense(net,data))

    def test_20(self):
        self.vjp(R22,7,('full',))

    def test_21(self):
        for mode in FRESH:
            for n in range(3):
                net,data=toy(R22,mode,n)
                y=net(*data)
                close(y,dense(net,data))
                if n<2:
                    self.assertEqual(y.count_nonzero(),0)
                else:
                    z=torch.ones_like(data[0])
                    z[:,:,0]=2**30
                    a=torch.ones_like(data[2])
                    result=peers(z,a,getattr(net,'B',None),None)
                    self.assertTrue(torch.equal(result[:,:,0],torch.ones_like(z[:,:,0])))
                    close(result[:,:,1],z[:,:,0])

    def test_22(self):
        net,(s,c,a,_,_)=toy(R22)
        for m in (s*.7,s*0):
            y=net.D(s,c,m,None)
            close(y,interaction_ref(net.D,s,c,m))
            if not m.count_nonzero():
                self.assertEqual((y+m).count_nonzero(),0)
                grad=torch.autograd.grad(y.sum(),c)[0]
                self.assertEqual(grad.count_nonzero(),0)

    def test_23(self):
        self.vjp(R22,9,('no_B','no_D'))
        for mode in FRESH[1:]:
            net,data=toy(R22,mode)
            opt=torch.optim.Adam(net.parameters(),lr=.001)
            with patch('ch4.spatial_three.'+('Scores' if mode=='no_B' else 'Interaction')+'.forward',
                       side_effect=AssertionError):
                net(*data).square().mean().backward()
                opt.step()
            self.assertEqual(set(net.parameters()),set(opt.state))
            self.assertFalse(any(k.startswith(mode[-1]+'.') for k,_ in net.named_parameters()))

    def test_24(self):
        for mode in FRESH:
            net,data=toy(R22,mode,23)
            self.permute(net,data)
            s,c,a,ids,cal=data
            s=torch.arange(64.).view(1,1,1,64).expand_as(s)
            close(peers(s,a,getattr(net,'B',None),None),context_ref(net,s,a))
        net,data=toy(R22,n=2)
        net(*data).mean().backward()
        for p in net.B.parameters():
            close(p.grad,torch.zeros_like(p))

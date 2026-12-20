"""I18 CPU only. Synthetic tensors, real parameter keys and production dispatch."""
import copy
import os
import unittest
from pathlib import Path
from unittest.mock import patch

import torch
from torch.nn.functional import gelu
from ch4 import bd_spec_v18 as spec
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
PACKAGE = ROOT.parent/'amd-execution-evidence/m7/M7-BD-routedcenter-v18-implementation-r1'
FRESH=('full','no_B','no_D')
KEYS=dict(zip(FRESH,spec.ALL_MODELS,strict=True))
OUT=Path(os.environ['M7_CPU_EVIDENCE'])
def small():
    for t in read(PACKAGE/'development-plan.json')['tasks']:
        if t['model']==spec.REVISION and (t['domain'], t['H']) in [('UrbanEV',3),('AMS',1),('PEMS08',1)]:
            yield dict(t, N=2)


def model(t, cell):
    torch.manual_seed(2024)
    return make_model(spec.transform(t, KEYS[cell]), {})


def batch(t):
    x = torch.randn(2,2,12,t['C']).transpose(1,2)
    a = torch.ones(2,12,2,dtype=torch.bool)
    a[0,2,1] = False
    return dict(x=x, available=a, history_calendar=calendar(slots=288 if t['P']==12 else 24))



from ch4.spatial_v18 import RoutedCenter
from ch4.model_v18 import Totals, keep_best_nodes, observed_validation
from ch4.imports import sha


def excite(layer):
    with torch.no_grad():
        layer.output.weight.normal_(0,.04)
        if hasattr(layer,'D'):
            layer.D.second.weight.normal_(0,.05)
            layer.D.second.bias.normal_(0,.03)


def toy(mode,n=5):
    net=RoutedCenter(n,9,288,mode)
    excite(net)
    s,c=[(torch.randn(2,12,n,d)*.3).requires_grad_() for d in (64,9)]
    a=torch.rand(2,12,n)>.2
    a[:,0]=True
    return net,(s,c,a,torch.arange(n),calendar())


def inputs(data):
    s,c,mask,ids,cal=data
    a=mask.transpose(1,2)
    x=torch.where(a[...,None],torch.cat((s,c),-1).transpose(1,2),0.)
    return x,a,ids,cal


def clock(mod,cal):
    return torch.cat([mod.tod((cal[...,0]*mod.tod.num_embeddings).round().long()),
                      mod.dow(cal[...,1].long())],-1)


def coarse(B,x,a,ids,cal,strict=True):
    g=clock(B,cal)
    pack=torch.cat([x,a[...,None]],-1).flatten(-2)
    u=gelu(B.summary(pack)+B.cal(g[:,-1:]))
    er,es=[e(ids).expand(x.size(0),-1,-1) for e in (B.receiver,B.source)]
    def proj(op,e):
        p=op(torch.cat([u,e],-1))
        return p/torch.sqrt(1+(p*p).sum(-1,True))
    L=8*torch.einsum('bir,bjr->bij',proj(B.rc,er),proj(B.sc,es))
    overlap=(a[:,:,None]&a[:,None]).sum(-1)
    n=a.size(1)
    idx=torch.zeros((*a.shape[:2],min(n,16)),dtype=torch.long)
    ok=idx.bool()
    for b in range(x.size(0)):
        for i in range(n):
            row=L[b,i].detach().tolist()
            rest=sorted((j for j in range(n) if i!=j and overlap[b,i,j]),
                        key=lambda j:(-row[j],int(ids[j])))
            if strict:
                assert all(row[j]>row[k] for j,k in zip(rest,rest[1:]))
            order=([i]+rest)[:16]
            idx[b,i,:len(order)]=torch.tensor(order)
            ok[b,i,:len(order)]=a[b,i].any()
    def feat(e):
        return torch.cat((x,g[:,None].expand(-1,n,-1,-1),e[:,:,None].expand(-1,-1,12,-1)),-1)
    return idx,ok,L.gather(2,idx)-overlap.gather(2,idx).clamp_min(1).float().log(),B.q(feat(er)),B.key(feat(es))


def dense(layer,data,detail=False):
    x,a,ids,cal=inputs(data)
    b,n=x.shape[:2]
    v=layer.value(x)
    if hasattr(layer,'D'):
        D=layer.D
        denom=a.sum(-1,True).clamp_min(1)
        g=clock(D,cal)
        state=torch.cat([x.sum(2)/denom,D.receiver(ids).expand(b,n,-1),
                         (g[:,None]*a[...,None]).sum(2)/denom,a.float().mean(-1,True)],-1)
        p,beta=D.second(gelu(D.first(state))).chunk(2,-1)
        def transform(t):
            arg=(1+p.tanh())[:,:,None,None]*t+beta[:,:,None,None]
            if layer.mode=='no_B':
                # Exact GELU in elementary FP32 operations for the dense derivative.
                # Also check the library forward on this same unchunked layout.
                explicit=arg*(1+torch.erf(arg/math.sqrt(2)))*.5
                close(explicit.detach(),gelu(arg.detach()))
                return explicit
            return gelu(arg)
        values=transform(v[:,None])-transform(v[:,:,None])
    else:
        values=v[:,None].expand(-1,n,-1,-1,-1)
    if layer.mode=='no_B':
        msg=(values*a[:,None,:,:,None]).sum(2)/a.sum(1).clamp_min(1)[:,None,:,None]
    else:
        idx,ok,L,q,key=coarse(layer.B,x,a,ids,cal)
        batch=torch.arange(b)[:,None,None]
        m=torch.arange(n)[None,:,None]
        valid=ok[...,None]&a[batch,idx]&a[:,:,None]
        weights=[];parts=[]
        for h in range(4):
            sl=slice(16*h,16*h+16)
            score=torch.einsum('bikd,birtd->bikrt',q[...,sl],key[batch,idx,...,sl])/4+L[:,:,None,:,None]
            allowed=valid[:,:,None]&a[:,:,:,None,None]
            p=score.masked_fill(~allowed,-torch.inf).flatten(-2)
            alpha=p.masked_fill(~a[...,None],0).softmax(-1)*a[...,None]
            weights.append(alpha)
            parts.append(torch.einsum('bikr,bird->bikd',alpha,values[batch,m,idx,...,sl].flatten(2,3)))
        msg=torch.cat(parts,-1)
        if detail:return torch.stack(weights,2),valid
    return (layer.output(msg)*a[...,None]).transpose(1,2)


class I18(unittest.TestCase):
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
            from ch4 import spatial_v18
            with patch.object(spatial_v18,'private',wraps=spatial_v18.private) as priv:
                layer=RoutedCenter(t['N'],{3:9,4:11,11:20}[t['C']],288 if t['P']==12 else 24,mode)
                self.assertEqual([a.args[0] for a in priv.call_args_list],
                    [39070]+([39071] if mode!='no_B' else [])+([39072] if mode!='no_D' else []))
            self.assertTrue(torch.equal(rng,torch.get_rng_state()))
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
            tiny=dict(t,N=2)
            toy_net=model(tiny,mode)
            toy_net(**batch(tiny)).square().mean().backward()
            off={k for k,p in toy_net.named_parameters() if p.grad is None}
            independent=copy.deepcopy(m.temporal)
            independent(torch.randn(4,12,t['C'])).square().mean().backward()
            self.assertEqual(off,{'temporal.'+k for k,p in independent.named_parameters() if p.grad is None})
            idle=sum(params[k].numel() for k in off)
            rows.append(dict(id=t['id'],mode=mode,registered=sum(counts.values()),counts=counts,
                             off=sorted(off),inactive=idle,connected=sum(counts.values())-idle))
        self.assertEqual(len(rows),22)
        write_new(OUT/'parameters.json',rows)

    def test_02(self):
        binding=read(PACKAGE/'development-plan.json')['source_binding']
        for rel in ('moderntcn_dev_v10/model.py','moderntcn_dev_v9/model.py','moderntcn_dev_v3/modules.py'):
            self.assertEqual(sha(ROOT/rel),binding[str(ROOT/rel)])
            self.assertEqual(sha(ROOT/rel),sha(ROOT.parent/'CH4-v10-BD-v17'/rel))
        for t in small():
            for mode in FRESH if t['domain']!='AMS' else ['full']:
                for train in [True,False]:
                    self.time_check(t,mode,train)

    def test_03(self):
        for tie in (False,True):
            layer,data=toy('full',19)
            x,a,ids,cal=inputs(data)
            ids=ids.flip(0)
            a=a.clone()
            a[:,0]=False
            a[:,1,1:]=False
            a[:,2:,0]=False
            x=x.masked_fill(~a[...,None],0.)
            if tie:
                with torch.no_grad():layer.B.rc.weight.zero_()
            actual=layer.B(x,a,ids,((cal[...,0]*288).round().long(),cal[...,1].long()))
            expected=coarse(layer.B,x,a,ids,cal,not tie)
            for p,q in zip(actual[:3],expected[:3]):close(p,q)
            self.assertFalse(actual[0].requires_grad)
            self.assertFalse(actual[1][:,0].any())
            self.assertEqual(actual[1][:,1].sum(),2)
            if not tie:
                actual[2][actual[1]].sum().backward()
                self.assertTrue(layer.B.rc.weight.grad.any())

    def compare(self,m,ref,y,z,inputs):
        close(y,z)
        cot=torch.randn_like(y)/100
        def grads(net,out):
            items=dict(net.named_parameters(),**inputs)
            return dict(zip(items,torch.autograd.grad(out,tuple(items.values()),cot,allow_unused=True)))
        left,right=grads(m,y),grads(ref,z)
        if getattr(m,'mode',None)=='no_B' and hasattr(m,'D'):
            # Independent derivative check of BOTH implementations, same cotangent.
            s,c=inputs.values()
            a=self.avail.transpose(1,2)
            x=torch.cat([s,c],-1).transpose(1,2).masked_fill(~a[...,None],0.)
            ids=torch.arange(x.size(1))
            cal=calendar()
            gamma,beta=m.D(x,a,ids,((cal[...,0]*288).round().long(),cal[...,1].long()))
            v=m.value(x)
            g=cot.transpose(1,2).masked_fill(~a[...,None],0.)@m.output.weight
            def prime(t):
                return .5*(1+torch.erf(t/math.sqrt(2)))+t*torch.exp(-t.square()/2)/math.sqrt(2*math.pi)
            with torch.no_grad():
                db=0
                for j in range(x.size(1)):
                    db=db+(prime(gamma[:,:,None]*v[:,j:j+1]+beta[:,:,None])-prime(gamma[:,:,None]*v+beta[:,:,None]))*a[:,None,j,:,None]
                db=(db*g/a.sum(1)[:,None,:,None].clamp_min(1)).sum((0,1,2))
                for label,gr in [('blocked',left),('dense',right)]:
                    value=gr['D.second.bias'][64:]
                    print('no_B analytical db',label,float(db.norm()),float(value.norm()),float((value-db).abs().max()),flush=True)
                    with self.subTest(analytic=label):close(db,value)
        self.assertEqual(set(left),set(right))
        for name,v in left.items():
            with self.subTest(parameter=name):
                if v is None:self.assertIsNone(right[name])
                else:close(v,right[name])
        return left

    def spatial_check(self,mode,n):
        layer,data=toy(mode,n)
        self.avail=data[2]
        ref=copy.deepcopy(layer)
        g=self.compare(layer,ref,layer(*data),dense(ref,data),dict(s=data[0],c=data[1]))
        for key,v in g.items():
            self.assertIsNotNone(v,key)
            self.assertTrue(v.any(),key)
        return layer,data

    def test_04(self):
        layer,data=self.spatial_check('no_D',18)
        p,legal=dense(layer,data,True)
        self.assertEqual(p.shape,(2,18,4,12,192))
        self.assertGreater(legal.sum(-1).unique().numel(),1)

    def test_05(self):
        layer,data=self.spatial_check('full',5)
        x,a,ids,cal=inputs(data)
        v=layer.value(x)
        scale,shift=layer.D(x,a,ids,((cal[...,0]*288).round().long(),cal[...,1].long()))
        f=lambda u:gelu(scale[:,:,None]*u+shift[:,:,None])
        actual=layer.D.edges(v.flip(1),scale[:,:,None],shift[:,:,None],f(v))
        close(actual,f(v.flip(1))-f(v))
        self.assertFalse(torch.allclose(actual,f(v.flip(1)-v)))
        self.assertFalse(torch.allclose(actual,f(v.flip(1))-f(v.roll(1,2))))
        self.assertFalse(torch.allclose(actual.mean(2,True),f(v.flip(1).mean(2,True))-f(v.mean(2,True))))

    def test_06(self):
        for t in small():
            m=model(t,'full').eval()
            excite(m.spatial)
            with torch.no_grad():m.temporal.v.A.normal_(0,.1)
            ref=copy.deepcopy(m)
            data=batch(t)
            x=data['x'].requires_grad_()
            y,d=m(**data,return_diagnostics=True)
            pred,hidden=self.oracle(ref,data)
            close(d['delta'],hidden)
            g=self.compare(m,ref,y,pred,dict(x=x))
            for k in ('spatial.output.weight','spatial.B.rc.weight','spatial.D.second.weight','temporal.v.A','x'):
                self.assertTrue(g[k].any(),k)

    def test_07(self):
        for mode in FRESH:
            net,(s,c,a,ids,cal)=toy(mode)
            a[:,3]=False
            a[0,:,0]=False
            a[1]=False
            y=net(s,c,a,ids,cal)
            close(y,net(s.masked_fill(~a[...,None],float('nan')),c.masked_fill(~a[...,None],float('inf')),a,ids,cal))
            bad_s=s.masked_fill(~a[...,None],float('nan'))
            bad_c=c.masked_fill(~a[...,None],float('inf'))
            bad=net(bad_s,bad_c,a,ids,cal)
            for g in torch.autograd.grad(bad.sum(),(s,c,*net.parameters())):
                self.assertTrue(torch.isfinite(g).all())
            self.assertFalse(y[~a].any())
            y.sum().backward()
            for p in [s,c,*net.parameters()]:
                self.assertTrue(torch.isfinite(p.grad).all())
            if mode!='no_D':
                self.assertFalse(net(s[:,:,:1].expand_as(s),c[:,:,:1].expand_as(c),a,ids,cal).any())
                single,data=toy(mode,1)
                self.assertFalse(single(*data).any())

    def test_08(self):
        import inspect
        for mode in FRESH:
            layer,(s,c,a,ids,cal)=toy(mode,18)
            y=layer(s,c,a,ids,cal)
            p=torch.randperm(18)
            close(y[:,:,p],layer(s[:,:,p],c[:,:,p],a[:,:,p],p,cal))
            close(y[:1],layer(s[:1],c[:1],a[:1],ids,cal[:1]))
        for t in small():
            m=model(t,'full')
            self.assertEqual(set(inspect.signature(m.forward).parameters),
                {'x','available','history_calendar','node_indices','return_diagnostics'})
            self.assertEqual(m(**batch(t)).shape,(2,t['P'],2))

    def deletion(self,mode,n):
        layer,_=self.spatial_check(mode,n)
        self.assertFalse(hasattr(layer,mode[-1]))
        self.assertFalse(any(k.startswith(mode[-1]+'.') for k in layer.state_dict()))
        self.assertTrue(hasattr(layer,'B' if mode=='no_D' else 'D'))

    def test_09(self):
        self.deletion('no_B',65)

    def test_10(self):
        self.deletion('no_D',17)
        layer,data=toy('no_D',1)
        self.assertTrue(layer(*data).any())
        close(layer(*data),dense(layer,data))

    def test_11(self):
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
                    self.assertEqual(sch.last_epoch,step+1)
                    self.assertTrue(torch.isfinite(loss))
                    for k,p in params.items():
                        self.assertTrue(torch.isfinite(p).all())
                        self.assertEqual(p in opt.state,grad[k] is not None)
                        if k.startswith('spatial.'):
                            self.assertFalse(mode!='full' and k.startswith('spatial.'+mode[-1]+'.'))
                            self.assertIsNotNone(grad[k])
                            if step==0 and not k.startswith('spatial.output'):self.assertEqual(grad[k],0)
                            if step==1 and k.startswith('spatial.D.') and 'second' not in k:self.assertEqual(grad[k],0)
                        if p in opt.state:
                            for a in opt.state[p].values():self.assertTrue(torch.isfinite(a).all())
                    for k,start in [('output',0),('value',1),('B.rc',1),('D.second',1),('D.first',2),('D.receiver',2)]:
                        key='spatial.'+k+'.weight'
                        if key in params and step>=start:self.assertGreater(grad[key],0,key)
                    log.append(dict(mode=mode,domain=t['domain'],step=step+1,loss=float(loss),before_clip=float(norm),
                        lr=lr,gradient_norm=grad,adam=[k for k,p in params.items() if p in opt.state],
                        change={k:float((p.detach()-before[k]).norm()) for k,p in params.items()}))
        write_new(OUT/'startup.json',log)

    def test_12(self):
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
                obs=Totals(mode)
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
                def get(k):return d[k][:,t['target_idx']].view(2,2,64,12).permute(0,3,1,2)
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
                if mode=='no_B':self.assertIsNone(stats['routing'])
                else:
                    args=(s,m._receiver_state(b['x'],b['x'].transpose(1,2).flatten(0,1)),mask,torch.arange(2),b['history_calendar'])
                    p,valid=dense(m.spatial,args,True)
                    for row in stats['routing']:
                        k=row['history_slot']
                        a=mask.transpose(1,2).clone()
                        if k!='all':a[:,:,torch.arange(12)!=k-1]=False
                        self.assertEqual(row['queries'],int(a.sum()))
                        if not a.any():
                            self.assertEqual(set(row['means'].values()),{None})
                            continue
                        mass=p[:,:,row['head']][a].double()
                        lag=(a.nonzero()[:,2,None]-torch.arange(12).repeat(2)).abs()
                        v=valid[a.nonzero()[:,0],a.nonzero()[:,1]]
                        for key,val in dict(entropy=-torch.special.xlogy(mass,mass).sum(1),
                               candidate_nodes=v.any(-1).sum(1),candidate_pairs=v.sum((1,2)),
                               abs_lag=(mass*lag).sum(1),cross_mass=(mass*(lag!=0)).sum(1),self_mass=mass[:,:12].sum(1)).items():
                            close(torch.tensor(row['means'][key]),val.float().mean())
                with tempfile.TemporaryDirectory() as tmp:
                    args=(m,Loader([b,b]),t,{'target_scale':[1.,1.]},'cpu',Path(tmp)/'log',lambda:None)
                    val=observed_validation(evaluate,*args,2,dict(commit='fixture',config_sha256='fixture'))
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
                    self.assertNotIn('routed_center',plain)
                    self.assertEqual(base,plain['formal_train_standardized'])
                    with self.assertRaises(ZeroDivisionError):
                        observed_validation(lambda *args:1/0,*args,3,{})
                    self.assertIsNone(m.observer)
                    m.train()
                    with patch.object(Totals,'hidden',side_effect=AssertionError):m(**{k:b[k] for k in ('x','available','history_calendar')})

    def test_13(self):
        records={}
        for mode in FRESH:
            # Choose N large enough that a legitimate 16 x 64 x K x D tile
            # is smaller than N x N x K x K. Also verify the exact tile limit.
            n=81
            net,data=toy(mode,n)
            shapes=[];ptrs={}
            def pack(x):
                store=x.untyped_storage()
                key=ptrs.setdefault(store.data_ptr(),len(ptrs))
                shapes.append(dict(shape=list(x.shape),dtype=str(x.dtype),storage=key,bytes=store.nbytes()))
                self.assertLess(x.numel(),2*n*n*12*12)
                self.assertLessEqual(x.numel(),2*16*64*12*64)
                return x
            with torch.autograd.graph.saved_tensors_hooks(pack,lambda t:t):
                with patch.object(net.D if mode=='no_B' else net.B,
                       'uniform' if mode=='no_B' else 'weights',
                       wraps=net.D.uniform if mode=='no_B' else net.B.weights) as op:
                    net(*data).square().sum().backward()
                    self.assertEqual(op.call_count,6)
            if mode!='no_D':
                self.assertIn([2,16,64 if mode=='no_B' else 16,12,64],[r['shape'] for r in shapes])
            records[mode]=shapes
        write_new(OUT/'saved-storage.json',records)
        for r in read(PACKAGE/'resource-assessment.json')['rows']:
            self.assertEqual(r['pair'],4*r['b']*r['N']*(r['N'] if r['mode']=='no_B' else 16)*12*64)
            self.assertLess(r['GiB'],48)
    def same(self, a, b):
        for n,v in a.state_dict().items():
            self.assertTrue(torch.equal(v,b.state_dict()[n]),n)
        for n,v in a.named_buffers():
            self.assertTrue(torch.equal(v,dict(b.named_buffers())[n]),n)


    def time_check(self,t,cell,train):
        m=model(t,cell).train(train)
        ref=copy.deepcopy(m.temporal)
        b=batch(t)
        flat=b['x'].transpose(1,2).reshape(4,12,t['C'])
        start=torch.get_rng_state()
        target=ref(flat)[:,:,t['target_idx']].reshape(2,2,t['P']).transpose(1,2)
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

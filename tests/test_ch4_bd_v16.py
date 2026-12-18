"""I16 CPU only. Synthetic tensors, real parameter keys and production dispatch."""
import copy
import os
import unittest
from pathlib import Path
from unittest.mock import patch

import torch
from torch.nn.functional import gelu
from ch4 import bd_spec_v16 as spec
from ch4.runtime_io import read, write_new
from ch4.model_v16 import HistoricalRead, NullReadSpatial, ReadTotals, observed_validation
from ch4.worker import evaluate
from ch4 import spatial_v11
from torch.nn import functional as F
import math
from ch4.optimization import optimizer_and_scheduler
from ch4.protocol import resolved_optimization
from ch4.worker import make_model, predict
from tests.test_ch4_bd_v3 import PROFILES_CASES
from tests.test_ch4_bd_v8 import calendar
from tests.test_ch4_bd_v11 import close, NEW_NAMES

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT.parent/'amd-execution-evidence/m7/M7-BD-nullread-v16-implementation-r1'
KEYS=dict(zip(('full','no_null','shared_horizon','v11_reference','v14_reference'),spec.ALL_MODELS))
NEW=tuple('readout.read_'+x for x in ('query','key','position','history'))
OFF={'v11_reference':NEW,'v14_reference':NEW+('contrast.weight',)}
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


def excite(m):
    with torch.no_grad():
        for name in ('output','calendar_B','calendar_D','context_query','contrast','gate'):
            if hasattr(m.spatial,name):
                getattr(m.spatial,name).weight.normal_(0,.02)


class I16(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        torch.set_num_threads(2)

    def same(self, a, b):
        for n,v in a.state_dict().items():
            self.assertTrue(torch.equal(v,b.state_dict()[n]),n)
        for n,v in a.named_buffers():
            self.assertTrue(torch.equal(v,dict(b.named_buffers())[n]),n)


    def setUp(self):
        torch.manual_seed(921)

    def test_01(self):
        rows=[]
        p=read(PACKAGE/'development-plan.json')
        for t in p['tasks']+[spec.transform(x['scientific_task'],x['control_revision']) for x in spec.cached_rows(p)]:
            cell=t['ablation'] or 'full'
            torch.manual_seed(2024)
            old=make_model(spec.pair.transform(t,spec.pair.REVISION),{})
            rng=torch.get_rng_state()
            m=model(t,cell)
            self.assertTrue(torch.equal(rng,torch.get_rng_state()))
            self.same(old,m)
            params=dict(m.spatial.named_parameters())
            self.assertEqual(list(params),list(dict(old.spatial.named_parameters()))+list(NEW))
            self.assertEqual(len(set(x.data_ptr() for x in m.parameters())),len(list(m.parameters())))
            diff=sum(params[n].numel() for n in NEW)
            self.assertEqual(diff,3264+16*m.state_dim+16*t['P'])
            self.assertEqual(diff,3456 if m.state_dim==11 else 3600)
            total=sum(x.numel() for x in m.parameters())
            self.assertEqual(total,sum(x.numel() for x in old.parameters())+diff)
            # Same graph with two synthetic nodes, never forward at production size.
            tiny=dict(t,N=2)
            toy=model(tiny,cell)
            toy(**batch(tiny)).square().mean().backward()
            disabled={n for n,x in toy.named_parameters() if x.grad is None}
            baseline=make_model(spec.pair.transform(tiny,spec.pair.REVISION),{})
            baseline(**batch(tiny)).square().mean().backward()
            inherited={n for n,x in baseline.named_parameters() if x.grad is None}
            self.assertTrue(inherited and all(n.startswith('temporal.') for n in inherited))
            self.assertEqual(disabled,inherited|{'spatial.'+n for n in OFF.get(cell,())})
            self.assertEqual(list(dict(toy.named_parameters())),list(dict(m.named_parameters())))
            fixed=sum(dict(m.named_parameters())[n].numel() for n in inherited)
            off=sum(params[k].numel() for k in OFF.get(cell,()))
            rows.append(dict(id=t['id'],mode=cell,registered=total,added=diff,connected=total-off-fixed,inactive=off+fixed,control_idle=off,inherited_idle=fixed,off=sorted(disabled)))
        self.assertEqual(len(rows),28)
        write_new(OUT/'parameters.json',rows)
        t=list(small())[-1]
        models=[model(t,key) for key in KEYS]
        for m in models[1:]:self.same(models[0],m)
        ptrs=[x.data_ptr() for m in models for x in m.parameters()]
        self.assertEqual(len(set(ptrs)),len(ptrs))
        r=m.spatial.readout
        self.assertFalse(r.read_query.any() or r.read_position.any())
        with torch.random.fork_rng(devices=[]):
            torch.random.default_generator.manual_seed(39039)
            self.assertTrue(torch.equal(r.read_key,torch.nn.init.xavier_uniform_(torch.empty_like(r.read_key))))
            self.assertTrue(torch.equal(r.read_history,torch.nn.init.normal_(torch.empty_like(r.read_history),0,.02)))

    def test_02(self):
        for t in small():
            m=model(t,'full')
            ref=make_model(spec.pair.transform(t,spec.pair.REVISION),{})
            excite(m)
            ref.load_state_dict({k:m.state_dict()[k] for k in ref.state_dict()})
            a=batch(t)['available'];a[:,0]=False;a[1,:,1]=False
            s=torch.randn(2,12,2,64,requires_grad=True)
            c=torch.randn(2,12,2,m.state_dim,requires_grad=True)
            kwargs=dict(history_calendar=batch(t)['history_calendar'])
            v=torch.randn_like(s)
            def check(layer):
                msg=[]
                orig=layer.messages
                def capture(*args):
                    pair=orig(*args);msg.extend(pair);return pair
                with patch.object(layer,'messages',side_effect=capture),patch.object(spatial_v11,'pair_read',wraps=spatial_v11.pair_read) as spy:
                    h,_=layer(s,c,a,**kwargs)
                    self.assertEqual(spy.call_count,1)
                self.assertTrue(h.any());self.assertFalse(h[~a].any())
                params=dict(S=s,c=c,**{k:x for k,x in layer.named_parameters() if not k.startswith(('contrast','readout'))})
                grads=torch.autograd.grad((h*v).sum()+.01*(msg[0]*v).sum(),tuple(params.values()))
                return dict(h=h,m=msg[0],own=msg[1],**dict(zip(params,grads)))
            got=check(m.spatial)
            for k,x in check(ref.spatial).items():close(x,got[k])

    def data(self,p=3,mode='full',ds=9):
        layer=HistoricalRead(ds,p,mode)
        with torch.no_grad():
            for w in layer.parameters():w.normal_(0,.08)
        def x(*shape):return (torch.randn(*shape)*.2).requires_grad_()
        a=torch.rand(2,12,3)>.3
        a[0,:,0]=False;a[1,:,0]=False;a[1,0,0]=True;a[0,:,1]=True;a[0,-1,2]=False
        return layer,[x(2,3,32),x(3,16),x(2,12,3,64),x(2,12,3,64),x(2,12,3,ds),x(2,12,16),a,x(2,12,3,8),x(p,96)]

    def test_03(self):
        for p,mode,ds in [(1,'full',20),(3,'full',11),(12,'no_null',9),(12,'shared_horizon',9)]:
            layer,args=self.data(p,mode,ds)
            u,er,s,m,c,g,a,z,w=args
            got,_,_=layer(*args)
            vals=[]
            for b in range(2):
                for i in range(3):
                    valid=[k for k in range(12) if a[b,k,i]]
                    for j in range(p):
                        q=layer.read_query@torch.cat([u[b,i],er[i]])+(layer.read_position.mean(0) if mode=='shared_horizon' else layer.read_position[j])
                        scores=[];slot=[]
                        for k in valid:
                            key=layer.read_key@torch.cat([s[b,k,i],m[b,k,i],c[b,k,i],g[b,k]])+layer.read_history[k]
                            scores.append(q.dot(key)/4)
                            slot.append(w[j,8*k:8*k+8].dot(z[b,k,i]))
                        if mode!='no_null':
                            scores.append(q.new_zeros(()));slot.append(q.new_zeros(()))
                        vals.append((torch.stack(scores).softmax(0)*len(scores)).dot(torch.stack(slot)) if scores else q.new_zeros(()))
            ref=torch.stack(vals).reshape_as(got)
            close(got,ref)
            v=torch.randn_like(got)
            inputs=dict(u=u,receiver=er,S=s,m=m,c=c,g=g,z=z,W=w,**dict(layer.named_parameters()))
            grad=lambda y:torch.autograd.grad(y,tuple(inputs.values()),v)
            for name,x,y in zip(inputs,grad(got),grad(ref)):
                self.assertTrue(x.abs().max()>0,name);close(x,y)

    def test_04(self):
        for mode in ('full','no_null'):
            layer,args=self.data(mode=mode)
            a=args[6].transpose(1,2)
            r,prob,gain=layer(*args)
            self.assertTrue(torch.isfinite(r).all())
            self.assertFalse(gain.masked_select(~a[:,:,None]).any())
            self.assertFalse(r[0,0].any())
            self.assertTrue((gain[0,2,:,:-1].sum(-1)>0).all())
            self.assertFalse(a[0,2,-1])
            if mode=='full':self.assertTrue((prob[0,0,:,-1]==1).all())
        t=next(small());m=model(t,'full');excite(m)
        b=batch(t);b['x'].zero_()
        v=torch.randn(2,12,2,64)
        with patch.object(m.spatial,'messages',return_value=(v,v)):
            y,d=m(**b,return_diagnostics=True)
            self.assertFalse(d['contrast'].any())
            self.assertTrue(torch.equal(d['spatial_valid'],b['available']))
            self.assertTrue(torch.equal(d['Ybase'],y))

    def test_05(self):
        layer,args=self.data()
        args[6].fill_(True)
        with torch.no_grad():
            layer.read_query.zero_();layer.read_position.zero_()
            args[7].fill_(.125);args[8][0].fill_(.1);args[8][1].fill_(-.1)
        r,_,gain=layer(*args)
        close(gain,torch.ones_like(gain))
        close(r,F.linear(args[7].transpose(1,2).flatten(2),args[8]))
        self.assertTrue((r[...,0]>0).all() and (r[...,1]<0).all())
        real=HistoricalRead(9,3,'no_null')
        a=torch.rand(2,3,12)>.35
        score=torch.randn(2,3,3,12)
        prob,gain=layer.normalize(score,a)
        _,other=real.normalize(score,a)
        n=a.sum(-1)[:,:,None,None]
        close(gain,other*((n+1)/n)*(1-prob[...,-1:]))
        close(other,real.normalize(score+2,a)[1])
        self.assertFalse(torch.allclose(gain,layer.normalize(score+2,a)[1]))
        for v in (layer,real):
            self.assertTrue(torch.isfinite(v.normalize(score*1e25,a)[1]).all())
            with self.assertRaises(ValueError):v.normalize(score,a.float())
            with self.assertRaises(ValueError):v.normalize(score[...,:8],a)

    def test_06(self):
        shared,args=self.data(12,'shared_horizon')
        r,_,gain=shared(*args)
        close(gain,gain[:,:,:1].expand_as(gain))
        self.assertFalse(torch.equal(r[...,0],r[...,1]))
        r.sum().backward()
        grad=shared.read_position.grad
        self.assertTrue(grad.any());close(grad,grad[:1].expand_as(grad))
        real=copy.deepcopy(shared);real.mode='no_null'
        null=copy.deepcopy(shared);null.mode='full'
        real_gain=real(*args)[2]
        self.assertTrue((real_gain[1,0,:,0]==1).all())
        self.assertFalse(torch.equal(real_gain[1,0],null(*args)[2][1,0]))
        with self.assertRaises(ValueError):spec.transform(next(small()),spec.MODELS[2])

    def test_07(self):
        for t in small():
            for mode in KEYS:
                if mode=='shared_horizon' and t['P']==1:continue
                m=model(t,mode).eval()
                data=batch(t)
                flat=data['x'].transpose(1,2).reshape(4,12,t['C'])
                ref=copy.deepcopy(m.temporal)(flat)[:,:,t['target_idx']].reshape(2,2,t['P']).transpose(1,2)
                self.assertTrue(torch.equal(m(**data),ref))
                excite(m)
                self.assertTrue(torch.equal(m(**data,spatial_disabled=True),ref))
                with self.assertRaises(TypeError):m(**data,future_calendar=data['history_calendar'])
            m=model(t,'full').eval()
            excite(m)
            b=batch(t)
            native=m.temporal.model
            idx=t['target_idx']
            inputs={};calls=[]
            def tap(name):
                def hook(mod,args,out):
                    calls.append(name);inputs[name]=(args[0].clone(),out.clone())
                return hook
            for n,mod in [('head',native.head),('U',m.temporal.u),('rev',native.revin_layer)]:
                mod.register_forward_hook(tap(n))
            y,d=m(**b,return_diagnostics=True)
            self.assertEqual(calls,['rev','head','U','rev'])
            self.assertTrue(torch.equal(y,d['Ybase']+d['contrast']))
            h=d['H_before_late'].clone()
            h[:,idx]+=d['delta_H'].permute(0,2,3,1).reshape(4,64,12)
            self.assertTrue(torch.equal(h,d['H_after']) and torch.equal(h,inputs['head'][0]))
            self.assertTrue(torch.equal(h[:,idx].flatten(1),inputs['U'][0]))
            raw=inputs['head'][1].transpose(1,2).clone()
            raw[:,:,idx]+=inputs['U'][1]
            self.assertTrue(torch.equal(raw,inputs['rev'][0]))
            rev=native.revin_layer
            self.assertFalse(rev.affine or rev.subtract_last)
            self.assertEqual(rev.eps,1e-5)
            close(inputs['rev'][1],raw*rev.stdev+rev.mean)
            self.assertTrue(torch.equal(d['Ybase'],inputs['rev'][1][:,:,idx].reshape(2,2,t['P']).transpose(1,2)))
            original=make_model(spec.pair.transform(t,spec.pair.REVISION),{})
            self.assertEqual(original.temporal.spec.value,m.temporal.spec.value)
            self.assertIs(type(original.temporal),type(m.temporal))

    def reference(self,cell):
        from contextlib import ExitStack
        for t in small():
            if t['domain']=='AMS':continue
            _,revision,_,_=spec.CONTROLS[cell]
            old_task=(spec.hidden if cell=='v14_reference' else spec.pair).transform(t,revision)
            torch.manual_seed(2024)
            old=make_model(old_task,{})
            rng=torch.get_rng_state()
            new=model(t,cell)
            self.assertTrue(torch.equal(rng,torch.get_rng_state()))
            self.same(old,new)
            with torch.no_grad():
                excite(old)
                for n,p in new.named_parameters():
                    if n in dict(old.named_parameters()):p.copy_(dict(old.named_parameters())[n])
                    else:p.normal_(0,.02)
            b=batch(t)
            disabled={n:p.detach().clone() for n,p in new.spatial.named_parameters() if n in OFF[cell]}
            self.assertEqual(set(disabled),set(OFF[cell]))
            cfg=resolved_optimization(revision,t['domain'])
            self.assertEqual(cfg,resolved_optimization(KEYS[cell],t['domain']))
            oa,sa=optimizer_and_scheduler(old,cfg,2)
            ob,sb=optimizer_and_scheduler(new,cfg,2)
            pa,pb=dict(old.named_parameters()),dict(new.named_parameters())
            self.assertEqual(list(pa),[n for n in pb if n in pa])
            self.assertEqual(len(oa.param_groups),1);self.assertEqual(len(ob.param_groups),1)
            for o,d in [(oa,pa),(ob,pb)]:
                self.assertEqual([id(p) for p in o.param_groups[0]['params']],[id(p) for p in d.values()])
            def grads():
                for n,p in pa.items():
                    if p.grad is None:self.assertIsNone(pb[n].grad,n)
                    else:self.assertTrue(torch.equal(p.grad,pb[n].grad),n)
            def run(m,train):
                m.train(train)
                torch.set_rng_state(start)
                y=m(**b)
                if train:
                    loss=y.square().mean()
                    losses.append(loss.detach())
                    loss.backward()
                return y,torch.get_rng_state()
            with ExitStack() as stack:
                for name in set(n.split('.')[0] for n in disabled):
                    stack.enter_context(patch.object(getattr(new.spatial,name),'forward',side_effect=AssertionError))
                for step in range(4):
                    start=torch.get_rng_state()
                    oa.zero_grad(set_to_none=True);ob.zero_grad(set_to_none=True)
                    losses=[]
                    for train in (False,True):
                        y,rng=run(old,train);z,end=run(new,train)
                        self.assertTrue(torch.equal(y,z) and torch.equal(rng,end))
                        self.same(old,new)
                    self.assertTrue(torch.equal(*losses))
                    grads()
                    norms=[torch.nn.utils.clip_grad_norm_(m.parameters(),5.) for m in (old,new)]
                    self.assertTrue(torch.equal(*norms));grads()
                    oa.step();sa.step();ob.step();sb.step()
                    self.assertTrue(torch.equal(end,torch.get_rng_state()))
                    self.same(old,new)
                    for n,p in pa.items():
                        self.assertEqual(p in oa.state,pb[n] in ob.state,n)
                        if p in oa.state:
                            self.assertEqual(set(oa.state[p]),set(ob.state[pb[n]]))
                            for k,x in oa.state[p].items():self.assertTrue(torch.equal(x,ob.state[pb[n]][k]),(n,k))
                    for n,p in new.spatial.named_parameters():
                        if n in disabled:
                            self.assertIsNone(p.grad);self.assertNotIn(p,ob.state)
                            self.assertTrue(torch.equal(p,disabled[n]))
                        else:self.assertIn(p,ob.state,n)
                    for k,x in sa.state_dict().items():
                        if callable(x):self.assertIs(x.__func__,sb.state_dict()[k].__func__)
                        else:self.assertEqual(x,sb.state_dict()[k],k)
                    self.assertEqual({k:v for k,v in oa.param_groups[0].items() if k!='params'},
                                     {k:v for k,v in ob.param_groups[0].items() if k!='params'})


    def test_08(self):self.reference('v11_reference')
    def test_09(self):self.reference('v14_reference')

    def test_10(self):
        rows=[]
        for t in small():
            for mode in ('full','no_null','shared_horizon'):
                if mode=='shared_horizon' and t['P']==1:continue
                m=model(t,mode)
                opt,sched=optimizer_and_scheduler(m,resolved_optimization(KEYS[mode],t['domain']),2)
                params=dict(m.spatial.named_parameters())
                for step in range(4):
                    opt.zero_grad(set_to_none=True)
                    y=m(**batch(t))
                    (y-torch.randn_like(y)).square().mean().backward()
                    before={k:params[k].detach().clone() for k in (*NEW,'contrast.weight')}
                    norms={k:params[k].grad.norm().item() for k in before}
                    for k,start in zip(before,[1,2,1,2,0]):
                        self.assertEqual(norms[k]>0,step>=start,(mode,k,step,norms))
                    clip=torch.nn.utils.clip_grad_norm_(m.parameters(),5.,error_if_nonfinite=True)
                    opt.step();sched.step()
                    delta={k:(params[k].detach()-v).norm().item() for k,v in before.items()}
                    self.assertTrue(all(params[k] in opt.state for k in before))
                    self.assertTrue(all(torch.isfinite(x).all() for x in m.parameters()))
                    if step==0:self.assertTrue(delta[NEW[1]]>0 and delta[NEW[3]]>0)
                    rows.append(dict(mode=mode,domain=t['domain'],step=step+1,task_grad=norms,
                                     clip_before=clip.item(),update=delta,adam=True))
        write_new(OUT/'gradient-start.json',rows)

    def test_11(self):
        rows=[]
        for mode in ('full','no_null','shared_horizon'):
            t=spec.transform(list(small())[-1],KEYS[mode])
            m=model(t,mode).eval();excite(m)
            with torch.no_grad():m.spatial.readout.read_query.normal_(0,.02)
            b=batch(t)
            b['available'][0,:,1]=False
            b['y']=torch.randn(2,12,2);b['mask']=torch.rand(2,12,2)>.2
            b['mask'][0,:,0]=True;b['origin']=torch.arange(2)
            class Loader(list):dataset=range(2)
            args=(m,Loader([b]),t,{'target_scale':[1.,1.]},'cpu',OUT/'fixture-access.jsonl',lambda:None)
            bind=dict(task_id=t['id'],commit='synthetic',config_sha256='fixture')
            baseline=evaluate(*args,'test')
            self.assertNotIn('null_read',baseline)
            rng=torch.get_rng_state()
            snap=copy.deepcopy(m.state_dict())
            result=observed_validation(evaluate,*args,4,bind)
            row=result.pop('null_read');rows.append(row)
            self.assertEqual(result,baseline)
            self.assertTrue(torch.equal(rng,torch.get_rng_state()))
            self.assertIsNone(m.spatial.read_observer)
            with self.assertRaises(ArithmeticError):observed_validation(lambda *_:1/0,*args,5,bind)
            self.assertIsNone(m.spatial.read_observer)
            detail=[]
            def capture(mod,inputs,out):detail.append(tuple(x.detach() for x in out))
            hook=m.spatial.readout.register_forward_hook(capture)
            y,d=m(**{k:b[k] for k in ('x','available','history_calendar')},return_diagnostics=True)
            hook.remove()
            _,prob,gain=detail[0]
            for j,rec in enumerate(row['positions']):
                self.assertEqual((rec['context_count'],rec['empty_count']),(3,1))
                null=gain_sum=entropy=dist=0.
                for i,node in [(0,0),(1,0),(1,1)]:
                    valid=b['available'][i,:,node]
                    vals=prob[i,node,j,:12][valid].tolist()
                    if mode!='no_null':
                        vals.append(prob[i,node,j,12].item());null+=vals[-1]
                    gain_sum+=sum(gain[i,node,j][valid].tolist())/len(gain[i,node,j][valid])
                    entropy-=sum(v*math.log(v) for v in vals if v)
                    dist+=sum((v-1/len(vals))**2 for v in vals)
                self.assertAlmostEqual(rec['gain_sum'],gain_sum,places=12)
                self.assertAlmostEqual(rec['entropy_sum'],entropy,places=12)
                self.assertAlmostEqual(rec['uniform_distance_sq_sum'],dist,places=12)
                self.assertEqual(rec['null_sum'],None if mode=='no_null' else null)
                def valid(x):return x.detach()[:,j][b['mask'][:,j]].double()
                f,base,r,target=map(valid,(y,d['Ybase'],d['contrast'],b['y']))
                self.assertEqual(rec['output_count'],len(f))
                for k,x in dict(base_sae=(base-target).abs(),base_sse=(base-target)**2,
                    final_sae=(f-target).abs(),final_sse=(f-target)**2,nominal_abs=r.abs(),nominal_sq=r**2,
                    cross=2*(base-target)*(f-base),effective_sq=(f-base)**2).items():
                    self.assertAlmostEqual(rec[k],x.sum().item(),places=11)
            for k,x in snap.items():self.assertTrue(torch.equal(m.state_dict()[k],x))
            def run(on,train):
                m.train(train);m.zero_grad(set_to_none=True);torch.set_rng_state(rng)
                obs=ReadTotals(12,mode=='no_null') if on else None
                m.spatial.read_observer=obs
                try:
                    pred=predict(m,b,t,{},'cpu',0)[0]
                    pred.sum().backward()
                    if obs:
                        self.assertEqual('context_count' in obs.rows[0],not train)
                        self.assertFalse(any(torch.is_tensor(x) for row in obs.rows for x in row.values()))
                    return [pred.detach(),torch.get_rng_state()]+[p.grad for p in m.parameters()]
                finally:m.spatial.read_observer=None
            for train in (False,True):
                for x,v in zip(run(False,train),run(True,train),strict=True):
                    if x is None:self.assertIsNone(v)
                    else:self.assertTrue(torch.equal(x,v))
            b['available'].fill_(False)
            for x in observed_validation(evaluate,*args,6,bind)['null_read']['positions']:
                self.assertEqual((x['context_count'],x['empty_count'],x['gain_sum']),(0,4,None))
        # A nominal correction smaller than a float32 ULP is not an effective change.
        obs=ReadTotals(1,False)
        x=torch.ones(1,1,1)
        obs.outputs(x,x,x*1e-9,x,x.bool())
        self.assertEqual(obs.rows[0]['effective_sq'],0)
        self.assertGreater(obs.rows[0]['nominal_sq'],0)
        write_new(OUT/'observer.json',rows)

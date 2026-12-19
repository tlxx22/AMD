"""I17 CPU only. Synthetic tensors, real parameter keys and production dispatch."""
import copy
import os
import unittest
from pathlib import Path
from unittest.mock import patch

import torch
from torch.nn.functional import gelu
from ch4 import bd_spec_v17 as spec
from ch4.runtime_io import read, write_new
from ch4.model_v17 import FusionTotals, observed_validation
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
PACKAGE = ROOT.parent/'amd-execution-evidence/m7/M7-BD-innerpair-v17-implementation-r1'
FRESH=('full','post_filter','late_injection')
KEYS=dict(zip((*FRESH,'v14_reference'),spec.ALL_MODELS,strict=True))
OFF={'v14_reference':('contrast.weight',)}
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
        m.temporal.v.A.normal_(0,.1)
        for name in ('output','calendar_B','calendar_D','context_query','contrast','gate'):
            if hasattr(m.spatial,name):
                getattr(m.spatial,name).weight.normal_(0,.02)


class I17(unittest.TestCase):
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
        plan=read(PACKAGE/'development-plan.json')
        for t in plan['tasks']+[spec.transform(x['scientific_task'],x['control_revision']) for x in spec.cached_rows(plan)]:
            cell=t['ablation'] or 'full'
            torch.manual_seed(2024)
            old=make_model(spec.hidden.transform(t),{})
            rng=torch.get_rng_state()
            m=model(t,cell)
            self.assertEqual(m.fusion_mode,cell)
            self.assertTrue(torch.equal(rng,torch.get_rng_state()))
            self.same(old,m)
            self.assertEqual(list(old.state_dict()),list(m.state_dict()))
            params=dict(m.named_parameters())
            self.assertEqual(list(params),list(dict(old.named_parameters())))
            self.assertFalse(any('readout' in k for k in params))
            ptrs=[p.data_ptr() for mod in (m,old) for p in mod.parameters()]
            self.assertEqual(len(set(ptrs)),len(ptrs))
            total=sum(x.numel() for x in m.parameters())
            self.assertEqual(total,sum(x.numel() for x in old.parameters()))
            tiny=dict(t,N=2)
            toy=model(tiny,cell)
            toy(**batch(tiny)).square().mean().backward()
            off={n for n,x in toy.named_parameters() if x.grad is None}
            temporal=make_model(spec.hidden.transform(tiny),{}).temporal
            temporal(torch.randn(4,12,t['C'])).square().mean().backward()
            inherited={'temporal.'+n for n,x in temporal.named_parameters() if x.grad is None}
            self.assertEqual(off,inherited|{'spatial.contrast.weight'})
            idle=sum(params[n].numel() for n in off)
            rows.append(dict(id=t['id'],mode=cell,registered=total,added=0,connected=total-idle,
                             inactive=idle,contrast=params['spatial.contrast.weight'].numel(),off=sorted(off)))
        self.assertEqual(len(rows),27)
        write_new(OUT/'parameters.json',rows)

    def time_check(self,t,cell,train,disabled):
        m=model(t,cell).train(train)
        if disabled:excite(m)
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
        got=m(**b,spatial_disabled=disabled)
        self.assertEqual(calls,['rev']+([] if disabled else ['BD'])+['V','head','U','rev'])
        self.assertTrue(torch.equal(end,torch.get_rng_state()) and torch.equal(got,target))
        self.same(ref,m.temporal)

    def test_02(self):
        for t in small():
            for cell in FRESH if t['domain']!='AMS' else ('full',):
                self.time_check(t,cell,False,True)

    def test_03(self):
        for t in small():
            for cell in FRESH if t['domain']!='AMS' else ('full',):
                for train in (False,True):self.time_check(t,cell,train,False)

    def oracle(self,m,data,mode):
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
        s=mid[:,idx].reshape(2,n,64,12).permute(0,3,1,2)
        c=m._receiver_state(raw,X)
        layer=m.spatial
        er,es=layer.receiver_embedding.weight,layer.source_embedding.weight
        g=torch.cat((layer.tod_embedding((cal[...,0]*layer.slots).round().long()),
                     layer.dow_embedding(cal[...,1].long())),-1)
        x=torch.cat((s,c),-1)
        v=torch.stack([layer.value(x[:,k]) for k in range(12)],1).view(2,12,n,4,16)
        u=gelu(layer.history(torch.cat((s.masked_fill(~a[...,None],0),c,a.float()[...,None]),-1).transpose(1,2).flatten(2))+layer.calendar_B(g[:,-1:]))
        def project(mod,e):
            return mod(torch.cat((u,e.expand(2,-1,-1)),-1)).reshape(2,n,4,16).transpose(1,2)
        q,key=project(layer.pair_query,er),project(layer.pair_key,es)
        norm=lambda x:x/(1+x.square().sum(-1,keepdim=True)).sqrt()
        scores=8*(norm(q)@norm(key).transpose(2,3))
        ell=project(layer.query,er)
        src=project(layer.key,es).transpose(-1,-2)
        cq=layer.context_query(x).view(2,12,n,4,16)
        direct=torch.zeros_like(v)
        route=torch.zeros_like(v)
        for b in range(2):
            for h in range(4):
                for k in range(12):
                    valid=a[b,k]
                    if valid.any():
                        vv=v[b,k,valid,h]
                        direct[b,k,:,h]=scores[b,h,:,valid].softmax(-1)@vv
                        context=src[b,h,:,valid].softmax(-1)@vv
                        logits=ell[b,h]+cq[b,k,:,h]@context.T/4
                        route[b,k,:,h]=logits.softmax(-1)@context
        w=layer.gate(x).sigmoid()[...,None]
        msg=((1-w)*route+w*direct).flatten(-2).masked_fill(~a[...,None],0)
        pre=layer.condition[0](torch.cat((s,msg,c,er.expand(2,12,-1,-1)),-1))
        gamma=layer.condition[2](gelu(pre+layer.calendar_D(g)[:,:,None])).tanh()
        hidden=layer.output(layer.w0(msg)+layer.right(layer.left(msg)*gamma)).masked_fill(~a[...,None],0)

        embed=torch.zeros_like(mid)
        embed[:,idx]=hidden.permute(0,2,3,1).flatten(0,1)
        u=mid+embed if mode=='full' else mid
        mixed=u+tm.v(u,Z,X)
        if mode=='post_filter':mixed=mixed+embed
        f=ffn(mixed.transpose(1,2).flatten(1,2),2)
        out=H+f.reshape(2*n,64,C,12).transpose(1,2)
        if mode=='late_injection':out=out+embed
        y=net.head(out).transpose(1,2).clone()
        y[:,:,idx]=y[:,:,idx]+tm.u(out[:,idx].flatten(1))
        return net.revin_layer(y,'denorm')[:,:,idx].view(2,n,-1).transpose(1,2),hidden

    def vjp(self,mode):
        for t in small():
            if t['domain']=='AMS':continue
            m=model(t,mode).eval()
            excite(m)
            ref=copy.deepcopy(m)
            b=batch(t);b['available'][:,1]=False
            x=b['x'].requires_grad_()
            y,d=m(**b,return_diagnostics=True)
            pred,hidden=self.oracle(ref,b,mode)
            close(y,pred);close(d['delta_H'],hidden)
            cot=torch.randn_like(y)/100
            def named(net,f):
                inputs=dict(net.named_parameters(),x=x)
                return dict(zip(inputs,torch.autograd.grad(f,tuple(inputs.values()),cot,allow_unused=True)))
            actual,expect=named(m,y),named(ref,pred)
            self.assertEqual(actual.keys(),expect.keys())
            for name,g in actual.items():
                if g is None:self.assertIsNone(expect[name],name)
                else:
                    with self.subTest(mode=mode,parameter=name):close(g,expect[name])
            for k in ('spatial.output.weight','spatial.pair_query.weight','temporal.v.A','x'):
                self.assertTrue(actual[k].count_nonzero(),k)

    def test_04(self):
        self.vjp('full')

    def test_05(self):
        for mode in FRESH[1:]:self.vjp(mode)

    def test_06(self):
        t=list(small())[-1];data=batch(t)
        outputs=[]
        for mode in FRESH:
            m=model(t,mode).eval();excite(m)
            net=m.temporal.model;block=net.stages[0].blocks[0]
            visits=[];taps={}
            def hook(n):
                def grab(mod,args,y):
                    visits.append(n)
                    taps[n]=([a.clone() for a in args if torch.is_tensor(a)],
                             (y[0] if isinstance(y,tuple) else y).clone())
                return grab
            for name,module in [('stem',net.downsample_layers[0]),('dw',block.dw),('norm',block.norm),
                         ('one',block.ffn1drop2),('delta',m.spatial),('V',m.temporal.v),
                         ('two',block.ffn2drop2),('head',net.head),('U',m.temporal.u)]:
                module.register_forward_hook(hook(name))
            rev=[]
            net.revin_layer.register_forward_hook(lambda mod,args,y:rev.append((args[1],y.clone())))
            y,d=m(**data,return_diagnostics=True);outputs.append(y)
            self.assertEqual(visits,['stem','dw','norm','one','delta','V','two','head','U'])
            self.assertEqual([r[0] for r in rev],['norm','denorm'])
            idx=m.target_idx
            H=d['H_stem'];mid=d['mid'];before=d['carrier'];joined=d['joined']
            self.assertTrue(torch.equal(H,taps['stem'][1].reshape_as(H)))
            self.assertTrue(torch.equal(mid,taps['one'][1].reshape_as(mid)))
            self.assertTrue(torch.equal(taps['delta'][0][0],mid[:,idx].view(2,2,64,12).permute(0,3,1,2)))
            (u,Z,X),response=taps['V']
            self.assertTrue(torch.equal(u,joined if mode=='full' else mid))
            self.assertTrue(torch.equal(Z,rev[0][1].transpose(1,2)))
            self.assertTrue(torch.equal(X,data['x'].transpose(1,2).flatten(0,1)))
            enc=H+taps['two'][1].reshape(4,64,t['C'],12).transpose(1,2)
            carrier=dict(full=mid,post_filter=mid+response,late_injection=enc)[mode]
            self.assertTrue(torch.equal(before,carrier))
            self.assertNotIn(joined.data_ptr(),{H.data_ptr(),before.data_ptr(),mid.data_ptr()})
            expected=carrier.clone()
            expected[:,idx]+=d['delta_H'].permute(0,2,3,1).flatten(0,1)
            self.assertTrue(torch.equal(joined,expected))
            out=joined if mode=='late_injection' else enc
            self.assertTrue(torch.equal(taps['head'][0][0],out))
            self.assertTrue(torch.equal(taps['U'][0][0],out[:,idx].flatten(1)))
            self.assertTrue(response.count_nonzero() and d['delta_H'].count_nonzero())
        for i,x in enumerate(outputs):
            for other in outputs[:i]:self.assertFalse(torch.equal(x,other))

    def test_07(self):
        for n,t in enumerate(small(),2):
            t=dict(t,N=n)
            for mode in FRESH if t['domain']!='AMS' else ('full',):
                m=model(t,mode).eval();excite(m)
                a=torch.ones(2,12,n,dtype=torch.bool);a[:,4]=False;a[0,:,0]=False
                x=torch.randn(2,12,n,t['C']);x[:,0,:,m.target_idx]=0
                cal=calendar(slots=m.spatial.slots)
                with patch.object(spatial_v11,'packed_sum',wraps=spatial_v11.packed_sum) as call:
                    y,d=m(x,available=a,history_calendar=cal,return_diagnostics=True)
                    self.assertEqual(call.call_count,1)
                    self.assertEqual(call.call_args.args[0].shape,(2,4,n,n))
                self.assertEqual(y.shape,(2,t['P'],n))
                self.assertTrue(torch.equal(d['spatial_valid'],a))
                self.assertTrue(d['delta_H'][:,0].count_nonzero())
                self.assertFalse(d['delta_H'][~a].count_nonzero())
                perm=torch.arange(n-1,-1,-1)
                close(y[:,:,perm],m(x[:,:,perm],available=a[:,:,perm],node_indices=perm,history_calendar=cal))
                with self.assertRaises(ValueError):m(x,available=a,history_calendar=cal+8)
                with self.assertRaises(ValueError):m(x,available=a,history_calendar=cal,node_indices=perm*0)
                with self.assertRaises(TypeError):m(x,future_calendar=cal)

    def test_08(self):
        logs=[]
        for t in small():
            if t['domain']=='AMS':continue
            for mode in FRESH:
                m=model(t,mode)
                b=batch(t)
                cfg=resolved_optimization(KEYS[mode],t['domain'])
                opt,schedule=optimizer_and_scheduler(m,cfg,2)
                self.assertEqual(schedule.total_steps,cfg['max_epochs']*2)
                self.assertEqual(opt.param_groups[0]['weight_decay'],1e-4 if t['P']==12 else 1e-5)
                self.assertIsInstance(opt,torch.optim.Adam)
                for step in range(3):
                    opt.zero_grad(set_to_none=True)
                    loss=(m(**b)-1).square().mean()
                    loss.backward()
                    for n,p in m.spatial.named_parameters():
                        if n=='contrast.weight':self.assertIsNone(p.grad)
                        else:self.assertTrue(torch.isfinite(p.grad).all(),n)
                    self.assertTrue(m.spatial.output.weight.grad.any())
                    if step:self.assertTrue(m.spatial.value.weight.grad.any())
                    norm=torch.nn.utils.clip_grad_norm_(m.parameters(),5.,error_if_nonfinite=True)
                    prev=m.spatial.output.weight.detach().clone()
                    opt.step();schedule.step()
                    self.assertFalse(torch.equal(prev,m.spatial.output.weight))
                    self.assertNotIn(m.spatial.contrast.weight,opt.state)
                    self.assertEqual(schedule.last_epoch,step+1)
                    self.assertTrue(all(torch.isfinite(p).all() for p in m.parameters()))
                    logs.append(dict(mode=mode,domain=t['domain'],step=step+1,loss=float(loss.detach()),
                                     preclip=float(norm),lr=schedule.get_last_lr()))
        write_new(OUT/'optimizer.json',logs)

    def reference(self,domain):
        cell='v14_reference'
        from contextlib import ExitStack
        for t in small():
            if t['domain']!=domain:continue
            _,revision,_,_=spec.CONTROLS[cell]
            old_task=spec.hidden.transform(t,revision)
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



    def test_09(self):
        self.reference('UrbanEV')

    def test_10(self):
        self.reference('PEMS08')

    def test_11(self):
        rows=[]
        for mode in FRESH:
            t=spec.transform(list(small())[-1],KEYS[mode])
            m=model(t,mode).eval();excite(m)
            b=batch(t)
            b['available'][0,:,1]=False;b['available'][:,4]=False
            b['y']=torch.randn(2,12,2);b['mask']=torch.rand(2,12,2)>.2
            b['mask'][0,:,0]=True;b['origin']=torch.arange(2)
            class Loader(list):dataset=range(2)
            args=(m,Loader([b]),t,{'target_scale':[1.,1.]},'cpu',OUT/'fixture-access.jsonl',lambda:None)
            bind=dict(task_id=t['id'],commit='synthetic',config_sha256='fixture')
            baseline=evaluate(*args,'test')
            self.assertNotIn('hidden_fusion',baseline)
            rng=torch.get_rng_state()
            snap=copy.deepcopy(m.state_dict())
            result=observed_validation(evaluate,*args,4,bind)
            row=result.pop('hidden_fusion');rows.append(row)
            self.assertEqual(result,baseline)
            self.assertTrue(torch.equal(rng,torch.get_rng_state()))
            self.assertIsNone(m.fusion_observer)
            with self.assertRaises(ArithmeticError):observed_validation(lambda *_:1/0,*args,5,bind)
            self.assertIsNone(m.fusion_observer)
            _,d=m(**{k:b[k] for k in ('x','available','history_calendar')},return_diagnostics=True)
            self.assertEqual(row['insertion'],spec.INSERT[mode])
            def target(k):
                return d[k][:,m.target_idx].view(2,2,64,12).permute(0,3,1,2)
            for k,r in enumerate(row['slots']):
                mask=b['available'][:,k]
                self.assertEqual(r['history_slot'],k+1)
                self.assertEqual(r['context_count'],int(mask.sum()))
                self.assertEqual(r['element_count'],64*int(mask.sum()))
                h,tgt,delta,j=[v[:,k][mask].detach().double() for v in
                               (target('mid'),target('carrier'),d['delta_H'],target('joined'))]
                for name,val in zip(FusionTotals.fields,[h*h,tgt*tgt,delta*delta,tgt*delta,j*j]):
                    self.assertTrue(math.isclose(r[name],float(val.sum()),rel_tol=1e-13,abs_tol=1e-13))
            for f in (*FusionTotals.fields,'context_count','element_count'):
                self.assertEqual(row['all'][f],sum(x[f] for x in row['slots']))
            for k,x in snap.items():self.assertTrue(torch.equal(m.state_dict()[k],x))
            def run(on,train):
                m.train(train);m.zero_grad(set_to_none=True);torch.set_rng_state(rng)
                obs=FusionTotals() if on else None
                m.fusion_observer=obs
                try:
                    pred=predict(m,b,t,{},'cpu',0)[0]
                    pred.sum().backward()
                    if obs:
                        self.assertEqual(sum(obs.counts)==0,train)
                        self.assertFalse(any(torch.is_tensor(x) for line in obs.sums for x in line))
                    return [pred.detach(),torch.get_rng_state()]+[p.grad for p in m.parameters()]
                finally:m.fusion_observer=None
            for train in (False,True):
                for x,v in zip(run(False,train),run(True,train),strict=True):
                    if x is None:self.assertIsNone(v)
                    else:self.assertTrue(torch.equal(x,v))
            b['available'].fill_(False)
            empty=observed_validation(evaluate,*args,6,bind)['hidden_fusion']
            for rec in [*empty['slots'],empty['all']]:
                for f in (*FusionTotals.fields,'context_count','element_count'):self.assertEqual(rec[f],0)
        totals=FusionTotals()
        one=torch.ones(1,12,1,64);tiny=one*1e-9
        valid=torch.ones(1,12,1,dtype=torch.bool)
        for _ in range(2):totals.add(valid,one,one,tiny,one+tiny)
        self.assertEqual(totals.summary()['all']['sum_joined2'],1536)
        self.assertGreater(totals.summary()['all']['sum_t_delta'],0)
        totals.add(valid,one,one,one,one*float('inf'))
        with self.assertRaises(ValueError):totals.summary()
        write_new(OUT/'observer.json',rows)

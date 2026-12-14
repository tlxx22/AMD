"""Synthetic FP32 D scale readout tests, with separately exact cache checks."""
import unittest, copy
from unittest.mock import patch
import torch
from ch4.spatial_v11 import PairScaleSpatialResponse
from ch4.model_v11 import Chapter4PairScaleModel
from ch4.model_v8 import Chapter4CalendarReadModel
from ch4.optimization import optimizer_and_scheduler
from ch4.protocol import resolved_optimization
from ch4.bd_spec import PROFILES
from tests.test_ch4_bd_v3 import PROFILES_CASES, Count
from tests.test_ch4_bd_v8 import calendar
from ch4.model_v12 import Chapter4ScaleReadModel, coefficient
from ch4 import bd_spec_v12
from tests.test_ch4_bd_v11 import PairScale as Legacy
NEW_NAMES=('A',)
def close(a,b):
    torch.testing.assert_close(a,b,atol=1e-6,rtol=1e-5)
class CountRev(Count):
    @property
    def stdev(self):return self.module.stdev

class ScaleRead(unittest.TestCase):
    @classmethod
    def setUpClass(cls):torch.set_num_threads(2)
    def exact_common(self,a,b):
        aa=dict(a.named_parameters());bb=dict(b.named_parameters())
        self.assertEqual([n for n in bb if n in aa],list(aa))
        for n,p in aa.items():self.assertTrue(torch.equal(p,bb[n]),n)

    def test_double_disabled_cache_exact_outputs_grad_clip_adam_cycle_rng(self):
        from ch4.worker import make_model
        from ch4 import bd_spec_v11 as v11, bd_spec_v12 as v12
        from ch4.prepare_bd_v12 import PARENT_PLAN
        from ch4.runtime_io import read
        parent=read(PARENT_PLAN)
        for domain,profile,channels,p,ds in PROFILES_CASES:
            original = next(t for t in parent['tasks'] if t['domain']==domain and t['model']==v11.REVISION)
            original = copy.deepcopy(original)
            original['N']=2
            torch.manual_seed(2024);old=make_model(original,{});before=torch.get_rng_state().clone()
            torch.manual_seed(2024);new=make_model(v12.transform(original,v12.CONTROL_REVISION),{})
            self.assertTrue(torch.equal(before,torch.get_rng_state()))
            cal=calendar(slots=old.spatial.slots)
            with torch.no_grad():old.spatial.output.weight.normal_(0,.02);new.spatial.output.weight.copy_(old.spatial.output.weight)
            with torch.no_grad():
                old.spatial.contrast.weight.normal_(0,.02)
                new.spatial.contrast.weight.copy_(old.spatial.contrast.weight)
                new.spatial.A.normal_(0,.02)
            x=torch.randn(2,12,2,channels);a=torch.ones(2,12,2,dtype=torch.bool);a[0,2,1]=False
            self.exact_common(old,new)
            for training in (False,True):
                aa=copy.deepcopy(old).train(training);bb=copy.deepcopy(new).train(training)
                linear=torch.nn.functional.linear
                def forbid_A(features,weight,*args,**kwargs):
                    self.assertIsNot(weight,bb.spatial.A)
                    return linear(features,weight,*args,**kwargs)
                with patch.object(bb.spatial,'combine',side_effect=AssertionError('reference must bypass condition')),patch('torch.nn.functional.linear',side_effect=forbid_A):
                    torch.manual_seed(421);y=aa(x,available=a,history_calendar=cal);r0=torch.get_rng_state().clone()
                    torch.manual_seed(421);z=bb(x,available=a,history_calendar=cal);self.assertTrue(torch.equal(y,z));self.assertTrue(torch.equal(r0,torch.get_rng_state()))
                for n,v in aa.state_dict().items():self.assertTrue(torch.equal(v,bb.state_dict()[n]),n)
            aa=copy.deepcopy(old).train();bb=copy.deepcopy(new).train()
            cfg=resolved_optimization('ch4_v10_bd_pairscale_v11',domain)
            oa,sa=optimizer_and_scheduler(aa,cfg,2);ob,sb=optimizer_and_scheduler(bb,cfg,2)
            self.assertEqual(len(oa.param_groups),len(ob.param_groups));self.assertEqual(len(oa.param_groups),1)
            for step in range(4):
                oa.zero_grad(set_to_none=True);ob.zero_grad(set_to_none=True)
                torch.manual_seed(900+step);y=aa(x,available=a,history_calendar=cal);y.square().mean().backward();r0=torch.get_rng_state().clone()
                torch.manual_seed(900+step);z=bb(x,available=a,history_calendar=cal);z.square().mean().backward()
                self.assertTrue(torch.equal(y,z));self.assertTrue(torch.equal(r0,torch.get_rng_state()))
                pa=dict(aa.named_parameters());pb=dict(bb.named_parameters())
                for n,v in pa.items():
                    if v.grad is None:self.assertIsNone(pb[n].grad,n)
                    else:self.assertIsNotNone(pb[n].grad,n);self.assertTrue(torch.equal(v.grad,pb[n].grad),n)
                for name in NEW_NAMES:self.assertIsNone(dict(bb.spatial.named_parameters())[name].grad)
                na=torch.nn.utils.clip_grad_norm_(aa.parameters(),5.);nb=torch.nn.utils.clip_grad_norm_(bb.parameters(),5.)
                self.assertTrue(torch.equal(na,nb))
                for n,v in pa.items():
                    if v.grad is None:self.assertIsNone(pb[n].grad,n)
                    else:self.assertIsNotNone(pb[n].grad,n);self.assertTrue(torch.equal(v.grad,pb[n].grad),n)
                oa.step();sa.step();ob.step();sb.step();self.exact_common(aa,bb)
                for n,v in pa.items():
                    self.assertEqual(set(oa.state[v]),set(ob.state[pb[n]]))
                    for k,val in oa.state[v].items():self.assertTrue(torch.equal(val,ob.state[pb[n]][k]),(n,k))
                for name in NEW_NAMES:self.assertNotIn(dict(bb.spatial.named_parameters())[name],ob.state)
                state_a,state_b=sa.state_dict(),sb.state_dict()
                self.assertEqual(set(state_a),set(state_b))
                for name,val in state_a.items():
                    if callable(val):self.assertIs(val.__func__,state_b[name].__func__);self.assertIs(type(val.__self__),type(state_b[name].__self__))
                    else:self.assertEqual(val,state_b[name],name)
                for key in ('lr','betas','initial_lr','max_lr','min_lr','base_momentum','max_momentum'):
                    self.assertEqual(oa.param_groups[0][key],ob.param_groups[0][key],key)
                for n,v in aa.state_dict().items():self.assertTrue(torch.equal(v,bb.state_dict()[n]),n)


    def test_legacy_prediction_and_scale(self):
        Legacy('test_read_sources_calls_zero_disabled_and_future_not_consumed').test_read_sources_calls_zero_disabled_and_future_not_consumed()
        Legacy('test_receiver_scale_and_local_derivatives').test_receiver_scale_and_local_derivatives()

    def test_registered_and_common(self):
        import json, os
        from pathlib import Path
        from ch4.worker import make_model
        from ch4.prepare_bd_v12 import PARENT_PLAN
        from ch4.runtime_io import read, write_new
        rows=[]
        parent=read(PARENT_PLAN)
        for t in parent['tasks']:
            if t['model']!=parent['model_revision']:continue
            torch.manual_seed(2024)
            original=make_model(t,{})
            rng=torch.get_rng_state().clone()
            base=sum(p.numel() for p in original.parameters())
            for rev in bd_spec_v12.ALL_MODELS:
                if rev!=bd_spec_v12.REVISION and t['domain'] not in ('UrbanEV','PEMS08'):continue
                torch.manual_seed(2024)
                new=make_model(bd_spec_v12.transform(t,rev),{})
                self.assertTrue(torch.equal(rng,torch.get_rng_state()))
                self.exact_common(original,new)
                a=new.spatial.A
                self.assertEqual(a.dtype,torch.float32)
                self.assertEqual(a.shape,(t['P'],96))
                self.assertNotEqual(a.data_ptr(),new.spatial.contrast.weight.data_ptr())
                self.assertFalse(a.count_nonzero())
                total=sum(p.numel() for p in new.parameters())
                self.assertEqual(total-base,a.numel())
                cached=rev==bd_spec_v12.CONTROL_REVISION
                rows.append(dict(domain=t['domain'],H=t['H'],revision=rev,registered=total,
                                 active=base if cached else total,disabled=a.numel() if cached else 0,
                                 v11_registered=base,B_added=0,D_added=a.numel(),cached=cached))
        self.assertEqual(len(rows),27)
        write_new(Path(os.environ['M7_CPU_EVIDENCE'])/'parameters.json',rows)

    def pair(self,case,mode):
        domain,profile,channels,p,ds=case
        kw=dict(domain=domain,state_profile=profile,features=sum(PROFILES[profile],[]))
        torch.manual_seed(2024)
        old=Chapter4PairScaleModel(channels,p,3,**kw).eval()
        torch.manual_seed(2024)
        new=Chapter4ScaleReadModel(channels,p,3,mode=mode,**kw).eval()
        with torch.no_grad():
            old.spatial.output.weight.normal_(0,.02)
            old.spatial.contrast.weight.normal_(0,.02)
            new.spatial.output.weight.copy_(old.spatial.output.weight)
            new.spatial.contrast.weight.copy_(old.spatial.contrast.weight)
        self.exact_common(old,new)
        x=torch.randn(2,12,3,channels)
        x[0,0,0,0]=0
        x[0,:,1,0]=.5
        x[1,:,2,0]*=4
        a=torch.ones(2,12,3,dtype=torch.bool)
        a[1,2,:]=False;a[0,:,2]=False;a[0,1::2,1]=False
        return old,new,x,dict(available=a,history_calendar=calendar(slots=old.spatial.slots))

    def test_zero_and_calls(self):
        for case in PROFILES_CASES:
            for mode in [None,'unbounded','constant_condition']:
                old,new,x,args=self.pair(case,mode)
                native=new.temporal.model
                native.head=Count(native.head);native.revin_layer=CountRev(native.revin_layer)
                new.temporal.u=Count(new.temporal.u)
                with patch.object(new.temporal,'_block',wraps=new.temporal._block) as blk:
                    y,d=new(x,**args,return_diagnostics=True)
                    self.assertEqual(blk.call_count,1)
                self.assertEqual(native.head.calls,['call'])
                self.assertEqual(new.temporal.u.calls,['call'])
                self.assertEqual(native.revin_layer.calls,['norm','denorm'])
                ref,b=old(x,**args,return_diagnostics=True)
                self.assertTrue(torch.equal(y,ref))
                self.assertTrue(torch.equal(d['r0'],b['contrast']))
                self.assertTrue(torch.equal(d['H_after'],b['H_after']))
                self.assertTrue(torch.equal(d['H_after'][:,1:],d['H_before_late'][:,1:]))
                self.assertTrue(torch.equal(new(x,**args,spatial_disabled=True),old(x,**args,spatial_disabled=True)))
                self.assertGreater(torch.autograd.grad(y.square().mean(),new.spatial.A)[0].abs().sum(),0)

    def vjp(self,mode):
        for case in PROFILES_CASES:
            old,new,x,args=self.pair(case,mode)
            with torch.no_grad():new.spatial.A.normal_(0,.02)
            a=new.spatial.A.detach().clone().requires_grad_()
            x=x.requires_grad_()
            u=x.detach().clone().requires_grad_()
            y,d=new(x,**args,return_diagnostics=True)
            feats=[]
            def capture(layer,inputs):feats.append(inputs[0])
            h=old.spatial.contrast.register_forward_pre_hook(capture)
            try:_,ref=old(u,**args,return_diagnostics=True)
            finally:h.remove()
            self.assertEqual(len(feats),1)
            f=feats[0]
            self.assertFalse(f[0,2].count_nonzero())
            self.assertFalse(f.reshape(2,3,12,8)[1,:,2].count_nonzero())
            self.assertGreater(f[0,1].abs().sum(),0)
            self.assertFalse(d['sigma'].requires_grad)
            self.assertEqual(d['sigma'].shape,(2,1,3))
            self.assertEqual(new.target_idx,0)
            sigma=(u.detach()[...,0].var(dim=1,unbiased=False,keepdim=True)+1e-5).sqrt()
            close(d['sigma'],sigma)
            r0=torch.einsum('bif,pf->bpi',f,old.spatial.contrast.weight)
            r1=torch.einsum('bif,pf->bpi',f,a)
            g=(sigma-1)/(sigma+1) if mode is None else sigma-1 if mode=='unbounded' else torch.ones_like(sigma)
            expected=ref['Ybase']+(r0+g*r1)
            close(y,expected);close(d['r0'],r0);close(d['r1'],r1);close(d['g'],g)
            self.assertFalse(d['contrast'][0,:,2].count_nonzero())
            self.assertTrue(torch.equal(d['Ybase'],ref['Ybase']))
            left=dict(new.named_parameters(),input=x)
            right=dict(old.named_parameters(),input=u)
            right['spatial.A']=a
            self.assertEqual(left.keys(),right.keys())
            cot=torch.randn_like(y)/y.numel()
            def grads(y,params):
                return dict(zip(params,torch.autograd.grad(y,list(params.values()),cot,allow_unused=True)))
            va,vb=grads(y,left),grads(expected,right)
            for name in va:
                with self.subTest(domain=case[0],parameter=name):
                    if vb[name] is None:self.assertIsNone(va[name])
                    else:close(va[name],vb[name])
            for name in ['spatial.A','spatial.contrast.weight','spatial.left.weight','spatial.gate.weight',
                         'spatial.pair_query.weight','spatial.output.weight','input']:
                self.assertGreater(va[name].abs().sum(),0,name)

    def test_bounded_vjp(self):self.vjp(None)
    def test_unbounded_vjp(self):self.vjp('unbounded')
    def test_constant_vjp(self):self.vjp('constant_condition')

    def test_algebra(self):
        torch.manual_seed(39035)
        sigma=torch.tensor([1e-5**.5,.1,.5,1.,2.,8.,1e8]).reshape(1,1,-1)
        g=coefficient(sigma,None)
        self.assertTrue((g.abs()<=1).all())
        self.assertEqual(g[0,0,3],0.)
        close(g,-coefficient(sigma.reciprocal(),None))
        for case in PROFILES_CASES:
            for mode in [None,'unbounded','constant_condition']:
                _,new,x,args=self.pair(case,mode)
                layer=new.spatial
                with torch.no_grad():
                    if mode=='unbounded':layer.A.copy_(layer.contrast.weight)
                    else:layer.A.normal_(0,.02)
                f=torch.randn(1,1,96).expand(1,7,-1)
                pair=layer._readout(f)
                result=layer.combine(pair,sigma,None)[0]
                w=layer.contrast.weight
                if mode is None:
                    self.assertTrue(torch.equal(result[:,:,3],pair[0][:,3]))
                    self.assertFalse(torch.equal(result[:,:,0],result[:,:,5]))
                    for i in range(7):
                        s=sigma[0,0,i]
                        ref=((w-layer.A)/(1+s)+s/(1+s)*(w+layer.A))@f[0,i]
                        close(result[0,:,i],ref)
                elif mode=='unbounded':close(result,sigma*pair[0].transpose(1,2))
                else:close(result,torch.nn.functional.linear(f,w+layer.A).transpose(1,2))
                fixed=torch.full_like(sigma,2.)
                close(layer.combine(pair,fixed,None)[0],torch.nn.functional.linear(f,w+coefficient(fixed,mode)[0,0,0]*layer.A).transpose(1,2))
                for v in (0.,-1.,float('inf'),float('nan')):
                    with self.assertRaises(ValueError):layer.combine(pair,torch.full_like(sigma,v),None)
                with self.assertRaises(ValueError):layer.combine(pair,sigma.requires_grad_(),None)
                sigma=sigma.detach()

    def test_zero_contrast(self):
        for mode in [None,'unbounded','constant_condition']:
            old,new,x,args=self.pair(PROFILES_CASES[0],mode)
            with torch.no_grad():new.spatial.A.normal_(0,.02)
            a=torch.zeros_like(args['available'])
            for mask in [a,~a]:
                new.zero_grad(set_to_none=True)
                values=torch.randn(2,12,3,64,requires_grad=True)
                with patch.object(new.spatial,'messages',return_value=(values,values.detach())):
                    y,d=new(x,available=mask,history_calendar=args['history_calendar'],return_diagnostics=True)
                for k in ('r0','r1','contrast'):self.assertFalse(d[k].count_nonzero())
                if mask.all():
                    self.assertGreater(torch.autograd.grad(d['contrast'].sum(),values)[0].abs().sum(),0)
            _,d=new(x,available=a,history_calendar=args['history_calendar'],return_diagnostics=True)
            self.assertFalse(d['contrast'].count_nonzero())

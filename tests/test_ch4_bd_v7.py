"""Frozen synthetic CPU fixtures; no real arrays/weights, CUDA or model evaluation."""
import copy
import unittest
from unittest.mock import patch
import torch
from torch.nn import functional as F
from ch4.spatial_v6 import GlobalRouteSpatialResponse
from ch4.spatial_v7 import ContextReadSpatialResponse
from ch4.model_v6 import Chapter4GlobalRouteModel
from ch4.model_v7 import Chapter4ContextReadModel
from ch4.model import Chapter4Model
from ch4.bd_spec import PROFILES
from ch4.optimization import optimizer_and_scheduler
from ch4.protocol import resolved_optimization
from tests.test_ch4_bd_v3 import Count, PROFILES_CASES


def fixture(ds=9,n=3):
    torch.manual_seed(781)
    m=ContextReadSpatialResponse(n,ds)
    s=torch.randn(2,12,n,64,requires_grad=True);c=torch.randn(2,12,n,ds,requires_grad=True)
    a=torch.ones(2,12,n,dtype=torch.bool);a[0,0]=False;a[1,1,1:]=False;a[0,2,0]=False
    return m,s,c,a


def dense_reference(m,s,c,a):
    # Independent A=alpha'(C)*beta reference. C and A remain differentiable.
    b,k,n,_=s.shape
    packed=torch.cat((torch.where(a[...,None],s,torch.zeros_like(s)),c,a[...,None].to(s.dtype)),-1)
    summary=F.gelu(F.linear(packed.permute(0,2,1,3).reshape(b,n,-1),m.history.weight,m.history.bias))
    ell=F.linear(torch.cat((summary,m.receiver_embedding.weight[None].expand(b,-1,-1)),-1),m.query.weight).reshape(b,n,4,16)
    keys=F.linear(torch.cat((summary,m.source_embedding.weight[None].expand(b,-1,-1)),-1),m.key.weight).reshape(b,n,4,16)
    # Same declared per-k WV projection; explicit source relation is independent.
    values=torch.stack([F.linear(torch.cat((s[:,ki],c[:,ki]),-1),m.value.weight) for ki in range(k)],1).reshape(b,k,n,4,16)
    u=F.linear(torch.cat((s,c),-1),m.context_query.weight).reshape(b,k,n,4,16)
    outputs=[]
    for bi in range(b):
        times=[]
        for ki in range(k):
            src=torch.where(a[bi,ki])[0]
            if len(src)==0:
                times.append(values[bi,ki].reshape(n,64)*0);continue
            beta=F.softmax(keys[bi,src].permute(1,2,0),-1)
            heads=[]
            for hi in range(4):
                context=beta[hi] @ values[bi,ki,src,hi]
                weights=F.softmax(ell[bi,:,hi]+u[bi,ki,:,hi] @ context.T / 4,-1)
                relation=weights @ beta[hi]
                heads.append(relation @ values[bi,ki,src,hi])
            times.append(torch.stack(heads,1).reshape(n,64).masked_fill(~a[bi,ki,:,None],0))
        outputs.append(torch.stack(times))
    return torch.stack(outputs)


class ContextRead(unittest.TestCase):
    @classmethod
    def setUpClass(cls):torch.set_num_threads(2)

    def exact_common(self,a,b):
        aa=dict(a.named_parameters());bb=dict(b.named_parameters())
        self.assertEqual([n for n in bb if n in aa],list(aa))
        for n,p in aa.items():self.assertTrue(torch.equal(p,bb[n]),n)

    def test_initialization_rng_parameter_registration(self):
        for domain,profile,channels,p,ds in PROFILES_CASES:
            torch.manual_seed(2024);old=GlobalRouteSpatialResponse(3,ds);rng=torch.get_rng_state().clone()
            torch.manual_seed(2024);new=ContextReadSpatialResponse(3,ds)
            self.assertTrue(torch.equal(rng,torch.get_rng_state()));self.exact_common(old,new)
            self.assertEqual([n for n in dict(new.named_parameters()) if n not in dict(old.named_parameters())],['context_query.weight'])
            self.assertEqual(sum(t.numel() for t in new.parameters())-sum(t.numel() for t in old.parameters()),64*(64+ds))
            self.assertEqual(tuple(new.context_query.weight.shape),(64,64+ds));self.assertIsNone(new.context_query.bias)
            self.assertEqual(torch.count_nonzero(new.context_query.weight),0)
            for kwargs in ({'no_context':True},{'static_response':True}):
                other=ContextReadSpatialResponse(3,ds,**kwargs);self.assertEqual(list(new.state_dict()),list(other.state_dict()));self.exact_common(new,other)
            kw=dict(domain=domain,state_profile=profile,features=sum(PROFILES[profile],[]))
            torch.manual_seed(2024);base=Chapter4GlobalRouteModel(channels,p,2,**kw);rng=torch.get_rng_state().clone()
            torch.manual_seed(2024);full=Chapter4ContextReadModel(channels,p,2,**kw)
            self.assertTrue(torch.equal(rng,torch.get_rng_state()));self.exact_common(base,full)
            opt,_=optimizer_and_scheduler(full,resolved_optimization('ch4_v10_bd_contextread_v7',domain),2)
            self.assertTrue(any(q is full.spatial.context_query.weight for q in opt.param_groups[0]['params']))

    def test_native_zero_disabled_train_eval_exact(self):
        for domain,profile,channels,p,ds in PROFILES_CASES:
            kw=dict(domain=domain,state_profile=profile,features=sum(PROFILES[profile],[]))
            torch.manual_seed(2024);base=Chapter4Model(channels,p,2,spatial=False)
            torch.manual_seed(2024);new=Chapter4ContextReadModel(channels,p,2,**kw)
            x=torch.randn(2,12,2,channels);a=torch.ones(2,12,2,dtype=torch.bool)
            for training in (False,True):
                for disabled,late in ((False,False),(True,False),(False,True)):
                    native=copy.deepcopy(base.temporal).train(training);m=copy.deepcopy(new).train(training);m.late_injection=late
                    flat=x.permute(0,2,1,3).reshape(4,12,channels)
                    torch.manual_seed(421);ref=native(flat)[:,:,0].reshape(2,2,p).permute(0,2,1)
                    torch.manual_seed(421);out=m(x,available=a,spatial_disabled=disabled)
                    self.assertTrue(torch.equal(out,ref),(profile,training,disabled,late))
                    for n,v in native.state_dict().items():self.assertTrue(torch.equal(v,m.temporal.state_dict()[n]),n)

    def test_no_context_cache_exact_outputs_grad_clip_adam_cycle_rng(self):
        for domain,profile,channels,p,ds in PROFILES_CASES:
            kw=dict(domain=domain,state_profile=profile,features=sum(PROFILES[profile],[]))
            torch.manual_seed(2024);old=Chapter4GlobalRouteModel(channels,p,2,**kw)
            torch.manual_seed(2024);new=Chapter4ContextReadModel(channels,p,2,no_context=True,**kw)
            with torch.no_grad():old.spatial.output.weight.normal_(0,.02);new.spatial.output.weight.copy_(old.spatial.output.weight)
            x=torch.randn(2,12,2,channels);a=torch.ones(2,12,2,dtype=torch.bool);a[0,2,1]=False
            self.exact_common(old,new)
            for training in (False,True):
                aa=copy.deepcopy(old).train(training);bb=copy.deepcopy(new).train(training)
                with patch.object(bb.spatial.context_query,'forward',side_effect=AssertionError('unused Wc')),patch.object(bb.spatial,'raw_relation',side_effect=AssertionError('must call original v6 relation')):
                    torch.manual_seed(421);y=aa(x,available=a);r0=torch.get_rng_state().clone()
                    torch.manual_seed(421);z=bb(x,available=a);self.assertTrue(torch.equal(y,z));self.assertTrue(torch.equal(r0,torch.get_rng_state()))
                for n,v in aa.state_dict().items():self.assertTrue(torch.equal(v,bb.state_dict()[n]),n)
            aa=copy.deepcopy(old).train();bb=copy.deepcopy(new).train()
            cfg=resolved_optimization('ch4_v10_bd_contextread_v7',domain)
            oa,sa=optimizer_and_scheduler(aa,cfg,2);ob,sb=optimizer_and_scheduler(bb,cfg,2)
            self.assertEqual(len(oa.param_groups),len(ob.param_groups));self.assertEqual(len(oa.param_groups),1)
            for step in range(4):
                oa.zero_grad(set_to_none=True);ob.zero_grad(set_to_none=True)
                torch.manual_seed(900+step);y=aa(x,available=a);y.square().mean().backward();r0=torch.get_rng_state().clone()
                torch.manual_seed(900+step);z=bb(x,available=a);z.square().mean().backward()
                self.assertTrue(torch.equal(y,z));self.assertTrue(torch.equal(r0,torch.get_rng_state()))
                pa=dict(aa.named_parameters());pb=dict(bb.named_parameters())
                for n,v in pa.items():
                    if v.grad is None:self.assertIsNone(pb[n].grad,n)
                    else:self.assertIsNotNone(pb[n].grad,n);self.assertTrue(torch.equal(v.grad,pb[n].grad),n)
                self.assertIsNone(bb.spatial.context_query.weight.grad)
                na=torch.nn.utils.clip_grad_norm_(aa.parameters(),5.);nb=torch.nn.utils.clip_grad_norm_(bb.parameters(),5.)
                self.assertTrue(torch.equal(na,nb))
                for n,v in pa.items():
                    if v.grad is None:self.assertIsNone(pb[n].grad,n)
                    else:self.assertIsNotNone(pb[n].grad,n);self.assertTrue(torch.equal(v.grad,pb[n].grad),n)
                oa.step();sa.step();ob.step();sb.step();self.exact_common(aa,bb)
                for n,v in pa.items():
                    self.assertEqual(set(oa.state[v]),set(ob.state[pb[n]]))
                    for k,val in oa.state[v].items():self.assertTrue(torch.equal(val,ob.state[pb[n]][k]),(n,k))
                self.assertNotIn(bb.spatial.context_query.weight,ob.state)
                state_a,state_b=sa.state_dict(),sb.state_dict()
                self.assertEqual(set(state_a),set(state_b))
                for name,val in state_a.items():
                    if callable(val):self.assertIs(val.__func__,state_b[name].__func__);self.assertIs(type(val.__self__),type(state_b[name].__self__))
                    else:self.assertEqual(val,state_b[name],name)
                for key in ('lr','betas','initial_lr','max_lr','min_lr','base_momentum','max_momentum'):
                    self.assertEqual(oa.param_groups[0][key],ob.param_groups[0][key],key)
                for n,v in aa.state_dict().items():self.assertTrue(torch.equal(v,bb.state_dict()[n]),n)

    def test_dense_content_relation_FP32_forward_and_full_vjp(self):
        m,s,c,a=fixture()
        with torch.no_grad():m.context_query.weight.normal_(0,.03)
        got=m.aggregate(s,c,a)[0];ref=dense_reference(m,s,c,a)
        torch.testing.assert_close(got,ref,atol=1e-6,rtol=1e-5)
        names=['history.weight','history.bias','query.weight','key.weight','value.weight','receiver_embedding.weight','source_embedding.weight','context_query.weight']
        params=dict(m.named_parameters());ins=(s,c,*(params[n] for n in names));cot=torch.linspace(-.7,.9,got.numel()).reshape_as(got)
        ga=torch.autograd.grad(got,ins,cot,retain_graph=True);gb=torch.autograd.grad(ref,ins,cot)
        for n,x,y in zip(['S','c']+names,ga,gb):
            with self.subTest(gradient=n):torch.testing.assert_close(x,y,atol=1e-6,rtol=1e-5)

    def test_zero_Wc_degeneracy_common_vjp_and_gradient_start(self):
        m,s,c,a=fixture();old=GlobalRouteSpatialResponse(3,9)
        with torch.no_grad():m.output.weight.normal_(0,.02);old.output.weight.copy_(m.output.weight)
        out=m(s,c,a)[0];ref=old(s,c,a)[0];torch.testing.assert_close(out,ref,atol=1e-6,rtol=1e-5)
        cot=torch.linspace(-.7,.9,out.numel()).reshape_as(out)
        ga=torch.autograd.grad(out,(s,c,*[p for n,p in m.named_parameters() if n!='context_query.weight']),cot,retain_graph=True)
        gb=torch.autograd.grad(ref,(s,c,*old.parameters()),cot)
        for i,(x,y) in enumerate(zip(ga,gb)):
            with self.subTest(common_gradient=i):torch.testing.assert_close(x,y,atol=1e-6,rtol=1e-5)
        g=torch.autograd.grad(out,m.context_query.weight,cot)[0];self.assertTrue(torch.isfinite(g).all());self.assertGreater(g.abs().sum(),0)
        m,s,c,a=fixture();out=m(s,c,a)[0];(out*cot).sum().backward()
        self.assertGreater(m.output.weight.grad.abs().sum(),0);self.assertIsNotNone(m.context_query.weight.grad);self.assertEqual(torch.count_nonzero(m.context_query.weight.grad),0)
        with torch.no_grad():m.output.weight.add_(-.001*m.output.weight.grad)
        m.zero_grad();m(s,c,a)[0].square().mean().backward()
        for name,p in m.named_parameters():self.assertTrue(torch.isfinite(p.grad).all(),name);self.assertGreater(p.grad.abs().sum(),0,name)

    def test_context_changes_distribution_with_same_old_message(self):
        m=ContextReadSpatialResponse(2,9)
        ell=torch.zeros(1,2,4,16);u=torch.ones(1,12,2,4,16)
        c0=torch.zeros(1,12,4,16,16);c1=c0.clone();c1[:,:,:,:8]=1;c1[:,:,:,8:]=-1
        alpha0=ell.softmax(-1).permute(0,2,1,3)[:,None]
        self.assertTrue(torch.equal(alpha0@c0,alpha0@c1))
        z0,a0=m.distribute(ell,u,c0);z1,a1=m.distribute(ell,u,c1)
        self.assertFalse(torch.equal(a0,a1));self.assertFalse(torch.equal(z0,z1))
        equal=torch.ones_like(c0);same,weights=m.distribute(ell,u,equal)
        torch.testing.assert_close(weights,alpha0.expand_as(weights),atol=1e-6,rtol=1e-5)
        # Context stays on the score path, not a detached routing target.
        context=c1.clone().requires_grad_();out,alpha=m.distribute(ell,u,context)
        derivative=torch.autograd.grad(alpha[...,0].sum(),context)[0]
        self.assertGreater(derivative.abs().sum(),0)

    def test_mask_empty_permutation_batch_and_all_history(self):
        m,s,c,a=fixture()
        with torch.no_grad():m.context_query.weight.normal_(0,.03);m.output.weight.normal_(0,.02)
        perm=torch.tensor([2,0,1]);y=m(s,c,a)[0];z=m(s[:,:,perm],c[:,:,perm],a[:,:,perm],perm)[0]
        torch.testing.assert_close(z,y[:,:,perm],atol=1e-6,rtol=1e-5)
        torch.testing.assert_close(m(s[:1],c[:1],a[:1])[0],y[:1],atol=1e-6,rtol=1e-5)
        other=s.clone();other[1]+=30;self.assertTrue(torch.equal(m(other,c,a)[0][0],y[0]))
        other=s.clone();other[~a]=1234;torch.testing.assert_close(m(other,c,a)[0],y,atol=1e-6,rtol=1e-5)
        empty=torch.zeros_like(a);z=m(s,c,empty)[0];self.assertEqual(torch.count_nonzero(z),0);z.sum().backward()
        for name,p in m.named_parameters():self.assertIsNotNone(p.grad,name);self.assertTrue(torch.isfinite(p.grad).all(),name)
        single=torch.zeros_like(a);single[:,:,1]=True;msg=m.aggregate(s,c,single)[0]
        value=m.value(torch.cat((s,c),-1));torch.testing.assert_close(msg[:,:,1],value[:,:,1],atol=1e-6,rtol=1e-5)
        self.assertEqual(torch.count_nonzero(msg[:,:,[0,2]]),0)

    def test_static_late_and_call_counts(self):
        m,s,c,a=fixture();m.static_response=True
        with torch.no_grad():m.output.weight.normal_(0,.02);m.context_query.weight.normal_(0,.03)
        with patch.object(m.condition,'forward',side_effect=AssertionError('static condition')),patch.object(m.left,'forward',side_effect=AssertionError('static lowrank')),patch.object(m.right,'forward',side_effect=AssertionError('static lowrank')):
            got=m(s,c,a)[0]
        self.assertTrue(torch.equal(got,m.output(m.w0(m.aggregate(s,c,a)[0])).masked_fill(~a[...,None],0)))
        for domain,profile,channels,p,ds in (PROFILES_CASES[0],PROFILES_CASES[2]):
            kw=dict(domain=domain,state_profile=profile,features=sum(PROFILES[profile],[]))
            for late in (False,True):
                model=Chapter4ContextReadModel(channels,p,2,late_injection=late,**kw).eval()
                with torch.no_grad():model.spatial.output.weight.normal_(0,.02);model.spatial.context_query.weight.normal_(0,.03)
                native=model.temporal.model;native.head=Count(native.head);native.revin_layer=Count(native.revin_layer);native.downsample_layers[0]=Count(native.downsample_layers[0]);model.temporal.u=Count(model.temporal.u)
                x=torch.randn(2,12,2,channels);mask=torch.ones(2,12,2,dtype=torch.bool)
                with patch.object(model.temporal,'_block',wraps=model.temporal._block) as block,patch.object(model.spatial,'forward',wraps=model.spatial.forward) as spatial:
                    y,d=model(x,available=mask,return_diagnostics=True)
                    self.assertEqual(block.call_count,1);self.assertEqual(spatial.call_count,1)
                    self.assertTrue(torch.equal(spatial.call_args[0][0],d['H_stem'][:,0].reshape(2,2,64,12).permute(0,3,1,2)))
                self.assertEqual(native.revin_layer.calls,['norm','denorm']);self.assertEqual(native.head.calls,['call']);self.assertEqual(model.temporal.u.calls,['call']);self.assertEqual(native.downsample_layers[0].calls,['call'])
                before=d['H_before_late'] if late else d['H_stem'];after=d['H_after'] if late else d['H_block_input']
                self.assertTrue(torch.equal(before[:,1:],after[:,1:]));self.assertFalse(torch.equal(before[:,0],after[:,0]));self.assertEqual(torch.equal(d['H_stem'],d['H_block_input']),late)
                self.assertEqual(y.shape,(2,p,2));y.square().mean().backward();self.assertTrue(torch.isfinite(model.spatial.context_query.weight.grad).all())

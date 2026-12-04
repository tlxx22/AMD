"""Fixed synthetic CPU cases: no real weights, observations or evaluation arrays."""
import copy
import unittest
from unittest.mock import patch
import torch
from torch.nn import functional as F
from ch4.spatial_v6 import GlobalRouteSpatialResponse, source_softmax
from ch4.model_v6 import Chapter4GlobalRouteModel
from ch4.model import Chapter4Model
from ch4.spatial_v5 import LagReadoutSpatialResponse
from ch4.bd_spec import PROFILES
from tests.test_ch4_bd_v3 import Count, PROFILES_CASES


def fixture(ds=9, n=3):
    torch.manual_seed(681)
    module=GlobalRouteSpatialResponse(n,ds)
    s=torch.randn(2,12,n,64,requires_grad=True)
    c=torch.randn(2,12,n,ds,requires_grad=True)
    a=torch.ones(2,12,n,dtype=torch.bool);a[0,0]=False;a[1,1,1:]=False;a[0,2,0]=False
    return module,s,c,a


def dense_reference(module,s,c,a):
    # Independent explicit A_ij=sum_r alpha_ir beta_rj, never used in production.
    b,k,n,_=s.shape
    packed=torch.cat((torch.where(a[...,None],s,torch.zeros_like(s)),c,a[...,None].to(s.dtype)),-1)
    summary=F.gelu(F.linear(packed.permute(0,2,1,3).reshape(b,n,-1),module.history.weight,module.history.bias))
    alpha=F.softmax(F.linear(torch.cat((summary,module.receiver_embedding.weight[None].expand(b,-1,-1)),-1),module.query.weight).reshape(b,n,4,16),-1)
    keys=F.linear(torch.cat((summary,module.source_embedding.weight[None].expand(b,-1,-1)),-1),module.key.weight).reshape(b,n,4,16)
    values=F.linear(torch.cat((s,c),-1),module.value.weight).reshape(b,k,n,4,16)
    batch=[]
    for bi in range(b):
        times=[]
        for ki in range(k):
            src=torch.where(a[bi,ki])[0]
            if len(src)==0:
                times.append(values[bi,ki].reshape(n,64)*0);continue
            beta=F.softmax(keys[bi,src].permute(1,2,0),-1)
            relation=torch.stack([alpha[bi,:,h] @ beta[h] for h in range(4)],1)
            msg=torch.stack([relation[:,h] @ values[bi,ki,src,h] for h in range(4)],1).reshape(n,64)
            times.append(msg.masked_fill(~a[bi,ki,:,None],0))
        batch.append(torch.stack(times))
    return torch.stack(batch)


class GlobalRoute(unittest.TestCase):
    @classmethod
    def setUpClass(cls): torch.set_num_threads(2)

    def test_parameters_rng_and_three_ablations(self):
        for domain,profile,c,p,ds in PROFILES_CASES:
            torch.manual_seed(2024);before=torch.get_rng_state().clone();m=GlobalRouteSpatialResponse(3,ds)
            self.assertTrue(torch.equal(before,torch.get_rng_state()))
            self.assertEqual(sum(x.numel() for x in m.parameters()),49352+480*ds+32*3)
            b=sum(x.numel() for name,x in m.named_parameters() if name.split('.')[0] in ('history','receiver_embedding','source_embedding','query','key','value'))
            self.assertEqual(b,35232+448*ds+32*3)
            self.assertEqual(sum(x.numel() for x in m.parameters())-b,14120+32*ds)
            for kw in ({'self_only':True},{'static_response':True}):
                other=GlobalRouteSpatialResponse(3,ds,**kw)
                self.assertEqual(set(m.state_dict()),set(other.state_dict()))
                for k,v in m.state_dict().items():self.assertTrue(torch.equal(v,other.state_dict()[k]),k)
            self.assertTrue(torch.equal(m.w0.weight,torch.eye(64)));self.assertEqual(torch.count_nonzero(m.output.weight),0)
            self.assertTrue(all('omega' not in k and 'theta' not in k and 'wp' not in k for k in m.state_dict()))

    def test_temporal_initialization_rng_zero_disabled_train_eval_exact(self):
        for domain,profile,c,p,ds in PROFILES_CASES:
            kw=dict(domain=domain,state_profile=profile,features=sum(PROFILES[profile],[]))
            torch.manual_seed(2024);base=Chapter4Model(c,p,2,spatial=False);rng=torch.get_rng_state().clone()
            torch.manual_seed(2024);new=Chapter4GlobalRouteModel(c,p,2,**kw)
            self.assertTrue(torch.equal(rng,torch.get_rng_state()))
            for k,v in base.temporal.state_dict().items():self.assertTrue(torch.equal(v,new.temporal.state_dict()[k]),k)
            x=torch.randn(2,12,2,c);a=torch.ones(2,12,2,dtype=torch.bool)
            for train in (False,True):
                for disabled in (False,True):
                    old=copy.deepcopy(base).train(train);model=copy.deepcopy(new).train(train)
                    torch.manual_seed(421);expected=old(x)
                    torch.manual_seed(421);actual=model(x,available=a,spatial_disabled=disabled)
                    self.assertTrue(torch.equal(actual,expected),(profile,train,disabled))
                    for k,v in old.temporal.state_dict().items():self.assertTrue(torch.equal(v,model.temporal.state_dict()[k]),k)
                    self.assertEqual(actual.shape,(2,p,2))

    def test_factorized_explicit_relation_FP32_forward_vjp(self):
        m,s,c,a=fixture();got=m.aggregate(s,c,a)[0];ref=dense_reference(m,s,c,a)
        torch.testing.assert_close(got,ref,atol=1e-6,rtol=1e-5)
        cot=torch.linspace(-.7,.9,got.numel()).reshape_as(got)
        inputs=(s,c,m.history.weight,m.history.bias,m.query.weight,m.key.weight,m.value.weight,m.receiver_embedding.weight,m.source_embedding.weight)
        names=('S','c','Wh.weight','Wh.bias','Wq','Wk','WV','ER','ES')
        grads=torch.autograd.grad(got,inputs,cot,retain_graph=True);refs=torch.autograd.grad(ref,inputs,cot)
        for name,x,y in zip(names,grads,refs):
            with self.subTest(gradient=name):torch.testing.assert_close(x,y,atol=1e-6,rtol=1e-5)

    def test_mask_guard_empty_single_source_and_extreme_logits(self):
        logits=torch.tensor([[[[1e30,-1e30,1e30]]]],requires_grad=True)
        a=torch.tensor([[[False,False,False],[False,True,False],[True,False,False]]])
        beta=source_softmax(logits,a)
        self.assertTrue(torch.isfinite(beta).all());self.assertTrue(torch.equal(beta[0,0],torch.zeros_like(beta[0,0])))
        self.assertEqual(beta[0,1,0,0,1],1);self.assertEqual(beta[0,2,0,0,0],1)
        beta.sum().backward();self.assertTrue(torch.isfinite(logits.grad).all())
        m,s,c,a=fixture()
        with torch.no_grad():m.output.weight.fill_(.01)
        empty=torch.zeros_like(a);out,_=m(s,c,empty);self.assertEqual(torch.count_nonzero(out),0)
        out.sum().backward()
        for name,p in m.named_parameters():self.assertIsNotNone(p.grad,name);self.assertTrue(torch.isfinite(p.grad).all(),name)
        a[:]=False;a[:,:,1]=True;msg,_=m.aggregate(s,c,a);value=m.value(torch.cat((s,c),-1))
        torch.testing.assert_close(msg[:,:,1],value[:,:,1],atol=1e-6,rtol=1e-5)
        self.assertEqual(torch.count_nonzero(msg[:,:,[0,2]]),0)

    def test_node_identity_permutation_batch_and_history_mask(self):
        m,s,c,a=fixture()
        with torch.no_grad():m.output.weight.normal_(0,.02)
        p=torch.tensor([2,0,1]);y=m(s,c,a)[0];z=m(s[:,:,p],c[:,:,p],a[:,:,p],p)[0]
        torch.testing.assert_close(z,y[:,:,p],atol=1e-6,rtol=1e-5)
        one=m(s[:1],c[:1],a[:1])[0];torch.testing.assert_close(one,y[:1],atol=1e-6,rtol=1e-5)
        sx=s.clone();sx[1]+=30;self.assertTrue(torch.equal(m(sx,c,a)[0][0],y[0]))
        sx=s.clone();sx[~a]=1234
        # S is masked in summary; invalid source values excluded at that k.
        torch.testing.assert_close(m(sx,c,a)[0],y,atol=1e-6,rtol=1e-5)
        with self.assertRaises(ValueError):m(s,c,a,torch.tensor([0,0,1]))

    def test_gradient_start_and_nonzero_all_paths(self):
        m,s,c,a=fixture();out=m(s,c,a)[0]
        cot=torch.linspace(-.7,.9,out.numel()).reshape_as(out);(out*cot).sum().backward()
        self.assertGreater(m.output.weight.grad.abs().sum(),0)
        for name,p in m.named_parameters():
            if name!='output.weight':self.assertEqual(torch.count_nonzero(p.grad),0,name)
        with torch.no_grad():m.output.weight.add_(-.001*m.output.weight.grad)
        m.zero_grad();s.grad=None;c.grad=None;m(s,c,a)[0].square().mean().backward()
        for name,p in m.named_parameters():
            self.assertTrue(torch.isfinite(p.grad).all(),name);self.assertGreater(p.grad.abs().sum(),0,name)

    def test_ablation_self_static_computation_and_registration(self):
        m,s,c,a=fixture();m.self_only=True
        with patch.object(m,'relation',side_effect=AssertionError('self-only must bypass relation')):
            msg,_=m.aggregate(s,c,a)
        torch.testing.assert_close(msg,m.value(torch.cat((s,c),-1)).masked_fill(~a[...,None],0),atol=0,rtol=0)
        with torch.no_grad():m.output.weight.normal_(0,.02)
        y=m(s,c,a)[0];g=torch.autograd.grad(y[0,:,0].sum(),s,retain_graph=True)[0]
        self.assertEqual(torch.count_nonzero(g[0,:,1:]),0) # B/D only; excludes temporal train BN.
        m.self_only=False;m.static_response=True
        with patch.object(m.condition,'forward',side_effect=AssertionError('static bypass')),patch.object(m.left,'forward',side_effect=AssertionError('static bypass')),patch.object(m.right,'forward',side_effect=AssertionError('static bypass')):
            y=m(s,c,a)[0]
        ref=m.output(m.w0(m.aggregate(s,c,a)[0])).masked_fill(~a[...,None],0)
        self.assertTrue(torch.equal(y,ref))

    def test_early_late_stem_interface_counts_and_injection_boundary(self):
        for domain,profile,c,p,ds in (PROFILES_CASES[0],PROFILES_CASES[2]):
            kw=dict(domain=domain,state_profile=profile,features=sum(PROFILES[profile],[]))
            for late in (False,True):
                torch.manual_seed(2024);m=Chapter4GlobalRouteModel(c,p,2,late_injection=late,**kw).eval()
                with torch.no_grad():m.spatial.output.weight.normal_(0,.02)
                native=m.temporal.model;native.head=Count(native.head);native.revin_layer=Count(native.revin_layer);native.downsample_layers[0]=Count(native.downsample_layers[0]);m.temporal.u=Count(m.temporal.u)
                x=torch.randn(2,12,2,c);a=torch.ones(2,12,2,dtype=torch.bool)
                with patch.object(m.temporal,'_block',wraps=m.temporal._block) as block,patch.object(m.spatial,'forward',wraps=m.spatial.forward) as spatial:
                    y,d=m(x,available=a,return_diagnostics=True)
                    self.assertEqual(block.call_count,1);self.assertEqual(spatial.call_count,1)
                    seen=spatial.call_args[0][0]
                    self.assertTrue(torch.equal(seen,d['H_stem'][:,0].reshape(2,2,64,12).permute(0,3,1,2)))
                self.assertEqual(native.revin_layer.calls,['norm','denorm']);self.assertEqual(native.head.calls,['call']);self.assertEqual(m.temporal.u.calls,['call']);self.assertEqual(native.downsample_layers[0].calls,['call'])
                self.assertEqual(y.shape,(2,p,2))
                before=d['H_before_late'] if late else d['H_stem'];after=d['H_after'] if late else d['H_block_input']
                self.assertTrue(torch.equal(before[:,1:],after[:,1:]));self.assertFalse(torch.equal(before[:,0],after[:,0]))
                self.assertEqual(torch.equal(d['H_stem'],d['H_block_input']),late)
                flat=x.permute(0,2,1,3).reshape(4,12,c)
                self.assertTrue(torch.equal(block.call_args[0][1],flat))
                # Finite backward through clone injection and original temporal block.
                y.square().mean().backward();self.assertTrue(torch.isfinite(m.spatial.output.weight.grad).all())

    def test_direct_native_v10_zero_disabled_exact_BN(self):
        # Independent direct protected native forward, not merely the split wrapper.
        for domain,profile,c,p,ds in PROFILES_CASES:
            kw=dict(domain=domain,state_profile=profile,features=sum(PROFILES[profile],[]))
            torch.manual_seed(2024);base=Chapter4Model(c,p,2,spatial=False)
            torch.manual_seed(2024);new=Chapter4GlobalRouteModel(c,p,2,**kw)
            x=torch.randn(2,12,2,c);a=torch.ones(2,12,2,dtype=torch.bool)
            for train in (False,True):
                for late,disabled in ((False,False),(False,True),(True,False)):
                    native=copy.deepcopy(base.temporal).train(train)
                    model=copy.deepcopy(new).train(train);model.late_injection=late
                    flat=x.permute(0,2,1,3).reshape(4,12,c)
                    torch.manual_seed(421);expected=native(flat)[:,:,0].reshape(2,2,p).permute(0,2,1)
                    torch.manual_seed(421);actual=model(x,available=a,spatial_disabled=disabled)
                    self.assertTrue(torch.equal(actual,expected),(profile,train,late,disabled))
                    for name,v in native.state_dict().items():self.assertTrue(torch.equal(v,model.temporal.state_dict()[name]),name)

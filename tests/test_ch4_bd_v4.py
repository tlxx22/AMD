"""Small synthetic CPU fixtures only; exact identities and ordinary math tolerance."""
import copy
import unittest
from unittest.mock import patch
import torch
from torch.nn import functional as F
from ch4.bd_spec import PROFILES
from ch4.spatial_v3 import MessageSpatialResponse
from ch4.spatial_v4 import ForecastSpatialResponse,temporal_weights
from ch4.model import Chapter4Model
from ch4.model_v4 import Chapter4ForecastConditionedModel
from ch4.model_v1_ablations import Chapter4V1Ablation
from tests.test_ch4_bd_v3 import dense_message,Count,PROFILES_CASES


def fixture(p=12,ds=9):
    torch.manual_seed(171);s=ForecastSpatialResponse(3,ds,p)
    h=torch.randn(1,12,3,64,requires_grad=True);state=torch.randn(1,12,3,ds)
    g=torch.tensor([[0,2,-1],[1,-1,-1],[2,0,1]]);mask=torch.ones(1,12,3,dtype=torch.bool)
    mask[:,:,1]=False;mask[:,0,2]=False;q=torch.randn(1,p,3,requires_grad=True)
    return s,h,state,g,mask,q


def explicit(s,h,c,g,mask,q):
    z=s.project(h);e=s.embedding(torch.arange(h.shape[2]));context=torch.cat((z,e[None,None].expand(h.shape[0],12,-1,-1),c),-1)
    out=[]
    for bi,branch in enumerate((s.geo,s.sem)):
        m,valid=branch.aggregate(z,c,g,mask)
        a=branch.condition[0](context)+F.linear(m,branch.Wm);rows=[]
        for p in range(s.pred_len):
            pre=a
            if not s.no_forecast_condition:
                pre=pre+F.linear(q[:,p,:,None],branch.wq)[:,None]
                if s.pred_len>1:pre=pre+branch.wp[:,0]*(-1+2*p/(s.pred_len-1))
            gamma=torch.tanh(branch.condition[2](F.gelu(pre)))
            T=branch.w0(m)+branch.right(branch.left(m)*gamma)
            scalar=F.linear(T,s.readout[bi*64:(bi+1)*64][None]).squeeze(-1)
            rows.append((temporal_weights(s.theta[p],valid)*scalar).sum(1))
        out.append(torch.stack(rows,1))
    return out[0]+out[1]


class Forecast(unittest.TestCase):
    @classmethod
    def setUpClass(cls):torch.set_num_threads(2)

    def test_common_initialization_rng_counts_three_profiles(self):
        for _,_,_,p,ds in PROFILES_CASES:
            torch.manual_seed(2024);old=MessageSpatialResponse(3,ds);rng=torch.get_rng_state().clone()
            torch.manual_seed(2024);new=ForecastSpatialResponse(3,ds,p)
            self.assertTrue(torch.equal(rng,torch.get_rng_state()))
            for key,v in old.state_dict().items():
                if key!='output.weight':self.assertTrue(torch.equal(v,new.state_dict()[key]),key)
            self.assertNotIn('output.weight',new.state_dict());self.assertFalse(hasattr(new,'output'))
            self.assertEqual(sum(v.numel() for v in new.parameters())-sum(v.numel() for v in old.parameters()),-7988 if p==1 else -7792)
            for b in (new.geo,new.sem):
                self.assertEqual(hasattr(b,'wp'),p>1);self.assertEqual(int(torch.count_nonzero(b.wq)),0)
                self.assertEqual(int(torch.count_nonzero(b.Wm)),0)
            for kwargs in ({'uniform_relation':True},{'no_forecast_condition':True}):
                alt=ForecastSpatialResponse(3,ds,p,**kwargs)
                for key,v in new.state_dict().items():self.assertTrue(torch.equal(v,alt.state_dict()[key]))

    def test_wrapper_zero_disabled_exact_and_native_once(self):
        for domain,profile,c,p,ds in PROFILES_CASES:
            kwargs=dict(domain=domain,state_profile=profile,features=sum(PROFILES[profile],[]))
            torch.manual_seed(2024);time=Chapter4Model(c,p,2,spatial=False).eval();rng=torch.get_rng_state().clone()
            torch.manual_seed(2024);model=Chapter4ForecastConditionedModel(c,p,2,**kwargs).eval()
            self.assertTrue(torch.equal(rng,torch.get_rng_state()))
            for key,v in time.temporal.state_dict().items():self.assertTrue(torch.equal(v,model.temporal.state_dict()[key]))
            x=torch.randn(1,12,2,c);g=torch.tensor([[0,1],[1,0]]);mask=torch.ones(1,12,2,dtype=torch.bool)
            self.assertTrue(torch.equal(time(x),model(x,g,g,mask)));self.assertTrue(torch.equal(time(x),model(x,spatial_disabled=True)))
            native=model.temporal.model;native.head=Count(native.head);native.revin_layer=Count(native.revin_layer);model.temporal.u=Count(model.temporal.u)
            with torch.no_grad():model.spatial.readout.fill_(.02)
            y,d=model(x,g,g,mask,return_diagnostics=True)
            self.assertEqual(y.shape,(1,p,2));self.assertTrue(torch.equal(d['H_before'],d['H_after']))
            self.assertEqual(native.head.calls,['call']);self.assertEqual(model.temporal.u.calls,['call']);self.assertEqual(native.revin_layer.calls,['norm','denorm'])
            self.assertTrue(torch.equal(d['standardized_before'][:,:,1:],d['standardized_after'][:,:,1:]));self.assertGreater(float(d['delta_q'].abs().sum()),0)

    def test_raw_B_dense_reference_offsets_and_empty(self):
        s,h,c,g,mask,q=fixture();z=s.project(h);e=s.embedding(torch.arange(3))
        for branch in (s.geo,s.sem):
            m,valid=branch.aggregate(z,c,g,mask);ref=dense_message(branch,z,c,e,g,mask)
            torch.testing.assert_close(m,ref,atol=1e-6,rtol=1e-5)
            context=torch.cat((z,e[None,None].expand(1,12,-1,-1),c),-1)
            response,_=branch(z,c,e,g,mask)
            torch.testing.assert_close(response,branch.w0(ref)+branch.right(branch.left(ref)*branch.condition_gamma(context,ref)),atol=1e-6,rtol=1e-5)
            empty,v=branch.aggregate(z,c,torch.full_like(g,-1),mask)
            self.assertFalse(v.any());self.assertEqual(int(torch.count_nonzero(empty)),0)
            self.assertFalse(valid[:,:,1].any())

    def test_temporal_weights_safe_support_backward(self):
        theta=torch.randn(12,requires_grad=True);mask=torch.zeros(2,12,3,dtype=torch.bool);mask[0,[0,2,4],0]=True
        a=temporal_weights(theta,mask);self.assertTrue(torch.isfinite(a).all());self.assertTrue(torch.equal(a[~mask],torch.zeros_like(a[~mask])))
        torch.testing.assert_close(a.sum(1),mask.any(1).float(),atol=1e-6,rtol=1e-5)
        a.square().sum().backward();self.assertTrue(torch.isfinite(theta.grad).all())
        s,h,c,g,m,q=fixture();empty,_=s(h,c,g,g,torch.zeros_like(m),q)
        self.assertTrue(torch.equal(empty,torch.zeros_like(empty)));empty.sum().backward()
        for param in s.parameters():
            if param.grad is not None:self.assertTrue(torch.isfinite(param.grad).all())

    def test_explicit_T_contraction_forward_and_gradients(self):
        for p in (1,12):
            s,h,c,g,mask,q=fixture(p)
            with torch.no_grad():
                s.readout.normal_(0,.02)
                for b in (s.geo,s.sem):b.wq.normal_(0,.02);b.Wm.normal_(0,.02)
            actual,_=s(h,c,g,g,mask,q);ref=explicit(s,h,c,g,mask,q)
            torch.testing.assert_close(actual,ref,atol=1e-6,rtol=1e-5)
            params=[h,q,*s.parameters()];ga=torch.autograd.grad(actual.square().sum(),params,retain_graph=True);gb=torch.autograd.grad(ref.square().sum(),params)
            for a,b in zip(ga,gb):torch.testing.assert_close(a,b,atol=1e-6,rtol=1e-5)

    def test_forecast_q_u_and_ablation_delta_not_total(self):
        s,h,c,g,mask,q=fixture()
        with torch.no_grad():
            s.readout.normal_(0,.1)
            for b in (s.geo,s.sem):b.wq.normal_(0,.2)
        a,_=s(h,c,g,g,mask,q);b,_=s(h,c,g,g,mask,q+2)
        self.assertFalse(torch.equal(a,b))
        sameq=torch.zeros_like(q);bypos,_=s(h,c,g,g,mask,sameq)
        self.assertFalse(torch.equal(bypos[:,0],bypos[:,-1]))
        s.no_forecast_condition=True
        a,_=s(h,c,g,g,mask,q);b,_=s(h,c,g,g,mask,q+2)
        self.assertTrue(torch.equal(a,b));self.assertFalse(torch.equal(q+a,q+2+b))
        with torch.no_grad():
            for branch in (s.geo,s.sem):branch.wq.fill_(100);branch.wp.fill_(100)
        self.assertTrue(torch.equal(a,s(h,c,g,g,mask,q)[0]))

    def test_uniform_valid_support_QK_independence(self):
        s,h,c,g,mask,q=fixture();z=s.project(h)
        for b in (s.geo,s.sem):
            b.uniform_relation=True;m,v=b.aggregate(z,c,g,mask);ref=torch.zeros_like(m)
            values=b.v(z)
            for k in range(12):
                for i in range(3):
                    rows=[values[0,k-d,j] for j in g[i].tolist() if j>=0 for d in b.offsets if k>=d and mask[0,k,i] and mask[0,k-d,j]]
                    if rows:ref[0,k,i]=torch.stack(rows).mean(0)
            torch.testing.assert_close(m,ref,atol=1e-6,rtol=1e-5)
            with torch.no_grad():
                b.q.weight.normal_();b.k.weight.normal_()
                for bias in b.offset_bias.values():bias.fill_(19)
            self.assertTrue(torch.equal(m,b.aggregate(z,c,g,mask)[0]))

    def test_gradient_start_and_synthetic_update(self):
        s,h,c,g,mask,q=fixture();y,_=s(h,c,g,g,mask,q);y.sum().backward()
        self.assertGreater(float(s.readout.grad.abs().sum()),0)
        for key,p in s.named_parameters():
            if key!='readout':self.assertTrue(p.grad is None or torch.count_nonzero(p.grad)==0,key)
        with torch.no_grad():s.readout.add_(s.readout.grad,alpha=-.001)
        s.zero_grad(set_to_none=True);y,_=s(h,c,g,g,mask,q);y.square().sum().backward()
        for key in ('geo.Wm','sem.Wm','geo.wq','sem.wq','geo.wp','sem.wp','geo.q.weight','sem.v.weight','theta'):
            grad=dict(s.named_parameters())[key].grad;self.assertIsNotNone(grad,key);self.assertTrue(torch.isfinite(grad).all());self.assertGreater(float(grad.abs().sum()),0,key)

    def test_v1_ablations_common_init_old_state_and_response(self):
        for p in (1,12):
            torch.manual_seed(2024);old=Chapter4Model(3,p,2);rng=torch.get_rng_state().clone()
            for mode in ('uniform_relation','static_response'):
                torch.manual_seed(2024);alt=Chapter4V1Ablation(3,p,2,ablation=mode)
                self.assertTrue(torch.equal(rng,torch.get_rng_state()))
                for key,v in old.state_dict().items():self.assertTrue(torch.equal(v,alt.state_dict()[key]))
                self.assertFalse(hasattr(alt.spatial.geo,'Wm'));self.assertEqual(alt.spatial.geo.offsets,(0,1));self.assertEqual(alt.spatial.sem.offsets,(0,))
                self.assertEqual(alt.spatial.geo.q.in_features,66)
                z=torch.randn(1,3,2,64);c=torch.randn(1,2,2);e=torch.randn(2,16);g=torch.tensor([[0,1],[1,0]]);valid=torch.ones(1,3,2,dtype=torch.bool)
                b=alt.spatial.geo
                if mode=='static_response':
                    with torch.no_grad():b.left.weight.zero_()
                    ref,_=old.spatial.geo(z,c,e,g,valid)
                    # Static reference uses independent original branch with zero low-rank path.
                    with torch.no_grad():old.spatial.geo.left.weight.zero_()
                    ref,_=old.spatial.geo(z,c,e,g,valid);torch.testing.assert_close(b(z,c,e,g,valid)[0],ref,atol=1e-6,rtol=1e-5)
                else:
                    a=b(z,c,e,g,valid)[0]
                    with torch.no_grad():b.q.weight.normal_();b.k.weight.normal_();b.offset_bias.fill_(10)
                    self.assertTrue(torch.equal(a,b(z,c,e,g,valid)[0]))

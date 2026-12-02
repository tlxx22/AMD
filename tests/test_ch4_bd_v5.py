"""Small synthetic CPU-only v5 tests; exact contracts separate from math tolerance."""
import copy,unittest
from unittest.mock import patch
import torch
from torch.nn import functional as F
from ch4.spatial_v4 import ForecastSpatialResponse
from ch4.spatial_v5 import LagReadoutSpatialResponse,joint_and_lag,lag_context,corrected_message,omega_scalar
from ch4.model_v4 import Chapter4ForecastConditionedModel
from ch4.model_v5 import Chapter4LagReadoutModel
from ch4.bd_spec import PROFILES
from tests.test_ch4_bd_v3 import Count,PROFILES_CASES


def fixture(p=12,ds=9,**kwargs):
    torch.manual_seed(171);s=LagReadoutSpatialResponse(3,ds,p,**kwargs)
    h=torch.randn(1,12,3,64,requires_grad=True);c=torch.randn(1,12,3,ds)
    g=torch.tensor([[0,2,-1],[1,-1,-1],[2,0,1]]);mask=torch.ones(1,12,3,dtype=torch.bool)
    mask[:,:,1]=False;mask[:,0,2]=False;q=torch.randn(1,p,3,requires_grad=True)
    return s,h,c,g,mask,q


def dense_corrected(branch,z,state,g,mask,q,u):
    """Independent explicit node/time/head reference to joint logits s+e."""
    out=torch.zeros_like(z)
    for k in range(12):
        for i in range(z.shape[2]):
            if not mask[0,k,i]:continue
            query=F.linear(torch.cat((z[0,k,i],state[0,k,i])),branch.q.weight).reshape(4,16)
            rows=[];mus=[]
            for o,d in enumerate(branch.offsets):
                candidates=[]
                for j in g[i].tolist():
                    if j<0 or k<d or not mask[0,k-d,j]:continue
                    key=F.linear(torch.cat((z[0,k-d,j],state[0,k-d,j])),branch.k.weight).reshape(4,16)
                    value=F.linear(z[0,k-d,j],branch.v.weight).reshape(4,16)
                    score=(query*key).sum(-1)/4+(branch.offset_bias[str(d)] if d else 0)
                    candidates.append((score,value))
                if not candidates:continue
                scores=torch.stack([x[0] for x in candidates]);values=torch.stack([x[1] for x in candidates])
                mu=(torch.softmax(scores,0)[...,None]*values).sum(0).reshape(64)
                a=F.linear(torch.cat((z[0,k,i],state[0,k,i])),branch.lag_Uz)+F.linear(mu,branch.lag_Um)+branch.lag_bias
                a=a+branch.lag_wq[:,0]*q[0,i]
                if hasattr(branch,'lag_wp'):a=a+branch.lag_wp[:,0]*u
                e=F.linear(F.gelu(a),branch.lag_E)
                rows.extend((score+e,val) for score,val in candidates)
            if rows:
                scores=torch.stack([x[0] for x in rows]);values=torch.stack([x[1] for x in rows])
                out[0,k,i]=(torch.softmax(scores,0)[...,None]*values).sum(0).reshape(64)
    return out


class LagReadout(unittest.TestCase):
    @classmethod
    def setUpClass(cls):torch.set_num_threads(2)

    def test_parameters_common_rng_profiles(self):
        for _,_,_,p,ds in PROFILES_CASES:
            torch.manual_seed(2024);old=ForecastSpatialResponse(3,ds,p);rng=torch.get_rng_state().clone()
            torch.manual_seed(2024);new=LagReadoutSpatialResponse(3,ds,p)
            self.assertTrue(torch.equal(rng,torch.get_rng_state()))
            for k,v in old.state_dict().items():self.assertTrue(torch.equal(v,new.state_dict()[k]),k)
            self.assertEqual(sum(x.numel() for x in new.parameters())-sum(x.numel() for x in old.parameters()),{20:11392,11:10816,9:27648}[ds])
            for branch in (new.geo,new.sem):
                self.assertEqual(hasattr(branch,'lag_wp'),p>1);self.assertEqual(hasattr(branch,'wp'),p>1)
                self.assertEqual(torch.count_nonzero(branch.lag_E),0);self.assertEqual(branch.lag_Uz.shape,(32,64+ds))
            self.assertEqual(torch.count_nonzero(new.omega),0)
            registered={id(x) for x in new.parameters()};opt=torch.optim.Adam(new.parameters(),lr=.001)
            self.assertEqual(registered,{id(x) for g in opt.param_groups for x in g['params']})
            for kw in [{'no_lag_correction':True},{'shared_readout':True},{'no_lag_correction':True,'shared_readout':True}]:
                alt=LagReadoutSpatialResponse(3,ds,p,**kw)
                for k,v in new.state_dict().items():self.assertTrue(torch.equal(v,alt.state_dict()[k]))

    def test_zero_extensions_nonzero_old_readout_exact_single_gather(self):
        for _,_,_,p,ds in PROFILES_CASES:
            new,h,c,g,mask,q=fixture(p,ds);old=ForecastSpatialResponse(3,ds,p)
            with torch.no_grad():new.readout.normal_(0,.05);new.theta.normal_(0,.1)
            old.load_state_dict({k:new.state_dict()[k] for k in old.state_dict()})
            with patch.object(new.geo,'projections',wraps=new.geo.projections) as geo,patch.object(new.sem,'projections',wraps=new.sem.projections) as sem:
                y=new(h,c,g,g,mask,q)[0]
                self.assertEqual((geo.call_count,sem.call_count),(1,1))
            self.assertTrue(torch.equal(y,old(h,c,g,g,mask,q)[0]))
            for branch in (new.geo,new.sem):
                z=new.project(h);m0,v,stats=joint_and_lag(branch,z,c,g,mask)
                self.assertTrue(torch.equal(m0,branch.aggregate(z,c,g,mask)[0]))

    def test_B_dense_joint_score_reference(self):
        s,h,c,g,mask,q=fixture();z=s.project(h)
        for branch in (s.geo,s.sem):
            with torch.no_grad():branch.lag_E.normal_(0,.07)
            m0,v,stats=joint_and_lag(branch,z,c,g,mask);a=lag_context(branch,z,c,stats[0])
            got=corrected_message(branch,m0,stats,a,q[:,4],-.27)[0]
            expected=dense_corrected(branch,z,c,g,mask,q[:,4],-.27)
            torch.testing.assert_close(got,expected,atol=1e-6,rtol=1e-5)

    def test_B_q_u_nonconstant_lag_and_single_lag(self):
        s,h,c,g,mask,q=fixture();z=s.project(h);branch=s.geo
        with torch.no_grad():branch.lag_E.normal_(0,.3)
        m0,v,stats=joint_and_lag(branch,z,c,g,mask);a=lag_context(branch,z,c,stats[0])
        m,p0=corrected_message(branch,m0,stats,a,q[:,0],-.5)
        mq,pq=corrected_message(branch,m0,stats,a,q[:,0]+2,-.5)
        mu,pu=corrected_message(branch,m0,stats,a,q[:,0],.8)
        self.assertGreater(float((pq-p0).abs().max()),1e-6);self.assertGreater(float((pu-p0).abs().max()),1e-6)
        self.assertGreater(float(torch.autograd.grad(m.square().sum(),q,retain_graph=True)[0].abs().sum()),0)
        # k0: only offset0 legal, correction must vanish irrespective of q/u.
        self.assertTrue(torch.equal(m[:,0],m0[:,0]));self.assertTrue(torch.equal(mq[:,0],m0[:,0]))

    def _omega_original_condition(self,condition):
        # Restore r1 fixture/seed/draw order exactly; never rescale A/B.
        s,h,c,g,mask,q=fixture();b=s.geo
        m=torch.randn(1,12,3,64,requires_grad=True);gamma=torch.randn(1,12,3,8,requires_grad=True);o=torch.randn(12,64,requires_grad=True)
        low=b.left(m);actual=omega_scalar(b,m,low,gamma,o)
        T=b.w0(m)+b.right(low*gamma);expected=(T*o[None,:,None,:]).sum(-1)
        torch.testing.assert_close(actual,expected,atol=1e-6,rtol=1e-5)
        inputs=(m,gamma,o,b.w0.weight,b.left.weight,b.right.weight)
        if condition=='r1':
            a=torch.autograd.grad(actual.square().mean(),inputs,retain_graph=True);e=torch.autograd.grad(expected.square().mean(),inputs)
        else:
            upstream=torch.linspace(-.7,.9,actual.numel()).reshape_as(actual)
            a=torch.autograd.grad(actual,inputs,grad_outputs=upstream,retain_graph=True)
            e=torch.autograd.grad(expected,inputs,grad_outputs=upstream)
        for name,x,y in zip(('m','gamma','Omega','w0.weight','left.weight','right.weight'),a,e):
            with self.subTest(gradient=name):torch.testing.assert_close(x,y,atol=1e-6,rtol=1e-5)

    def test_Omega_A_r1_square_mean_FP32(self):self._omega_original_condition('r1')

    def test_Omega_B_r3_unnormalized_cotangent_FP32(self):self._omega_original_condition('r3')

    def test_Omega_projection_reuse_and_shared_bypass(self):
        for no_lag,shared in ((False,False),(True,False),(False,True),(True,True)):
            s,h,c,g,mask,q=fixture(no_lag_correction=no_lag,shared_readout=shared)
            with patch.object(s.geo.w0,'forward',wraps=s.geo.w0.forward) as gw,patch.object(s.sem.w0,'forward',wraps=s.sem.w0.forward) as sw,patch.object(s.geo.right,'forward',wraps=s.geo.right.forward) as gr,patch.object(s.sem.right,'forward',wraps=s.sem.right.forward) as sr:
                s(h,c,g,g,mask,q)
                self.assertEqual((gw.call_count,sw.call_count),(0,0) if shared else (1,1) if no_lag else (12,12))
                self.assertEqual((gr.call_count,sr.call_count),(0,0) if shared else (12,12))
        # p-independent W0m reuse must keep both forward and its autograd path.
        s,h,c,g,mask,q=fixture(no_lag_correction=True);b=s.geo;m=h;low=b.left(m)
        gamma=torch.randn(1,12,3,8);o=torch.randn(12,64)
        direct=omega_scalar(b,m,low,gamma,o);cached=omega_scalar(b,m,low,gamma,o,b.w0(m))
        self.assertTrue(torch.equal(direct,cached))
        ga=torch.autograd.grad(direct.sum(),(m,b.w0.weight),retain_graph=True)
        gb=torch.autograd.grad(cached.sum(),(m,b.w0.weight))
        for x,y in zip(ga,gb):self.assertTrue(torch.equal(x,y))

    def test_Omega_supplement_normalized_FP32_and_FP64(self):
        s,h,c,g,mask,q=fixture();b=s.geo
        m=torch.randn(1,12,3,64,requires_grad=True);gamma=torch.randn(1,12,3,8,requires_grad=True);o=torch.randn(12,64,requires_grad=True)
        low=b.left(m);actual=omega_scalar(b,m,low,gamma,o)
        T=b.w0(m)+b.right(low*gamma);expected=(T*o[None,:,None,:]).sum(-1)
        torch.testing.assert_close(actual,expected,atol=1e-6,rtol=1e-5)
        inputs=(m,gamma,o,b.w0.weight,b.left.weight,b.right.weight)
        # Same independent cotangent: compare the contraction Jacobians, rather
        # than injecting differing rounded outputs through a quadratic objective.
        upstream=torch.linspace(-.7,.9,actual.numel()).reshape_as(actual)/actual.numel()
        a=torch.autograd.grad(actual,inputs,grad_outputs=upstream,retain_graph=True)
        e=torch.autograd.grad(expected,inputs,grad_outputs=upstream)
        for x,y in zip(a,e):torch.testing.assert_close(x,y,atol=1e-6,rtol=1e-5)
        # Independent unnormalized VJP in FP64 isolates algebra from FP32
        # contraction/reduction roundoff. Unnormalized FP32 diagnostic failure
        # is retained in external evidence, not relabelled as passed.
        bd=copy.deepcopy(b).double()
        md=m.detach().double().requires_grad_();gd=gamma.detach().double().requires_grad_();od=o.detach().double().requires_grad_()
        ld=bd.left(md);ad=omega_scalar(bd,md,ld,gd,od)
        td=bd.w0(md)+bd.right(ld*gd);ed=(td*od[None,:,None,:]).sum(-1)
        torch.testing.assert_close(ad,ed,atol=1e-6,rtol=1e-5)
        inputs_d=(md,gd,od,bd.w0.weight,bd.left.weight,bd.right.weight)
        ud=torch.linspace(-.7,.9,ad.numel(),dtype=torch.float64).reshape_as(ad)
        ag=torch.autograd.grad(ad,inputs_d,grad_outputs=ud,retain_graph=True)
        eg=torch.autograd.grad(ed,inputs_d,grad_outputs=ud)
        for x,y in zip(ag,eg):torch.testing.assert_close(x,y,atol=1e-6,rtol=1e-5)

    def test_masks_empty_lags_branches_padding_and_backward(self):
        for empty in ('neighbors','receiver','source_boundary'):
            s,h,c,g,mask,q=fixture()
            with torch.no_grad():s.readout.normal_(0,.03);s.omega.normal_(0,.01);s.geo.lag_E.normal_(0,.1);s.sem.lag_E.normal_(0,.1)
            if empty=='neighbors':g=torch.full_like(g,-1)
            elif empty=='receiver':mask.zero_()
            else:mask[:,0:5]=False
            y,v=s(h,c,g,g,mask,q);self.assertTrue(torch.isfinite(y).all())
            if empty!='source_boundary':self.assertEqual(int(torch.count_nonzero(y)),0);self.assertFalse(v.any())
            else:self.assertFalse(v[:,:5].any())
            y.square().sum().backward()
            for p in [h,q,*s.parameters()]:
                if p.grad is not None:self.assertTrue(torch.isfinite(p.grad).all())
        for bad in (torch.full_like(g,-2),torch.full_like(g,3)):
            with self.assertRaises(ValueError):s(h,c,bad,bad,mask,q)

    def test_gradient_stages(self):
        s,h,c,g,mask,q=fixture();opt=torch.optim.SGD(s.parameters(),lr=.05)
        def step():
            opt.zero_grad();y=s(h,c,g,g,mask,q)[0];loss=(y-1).square().mean();loss.backward();return loss
        step();self.assertGreater(float(s.readout.grad.abs().sum()),0);self.assertGreater(float(s.omega.grad.abs().sum()),0)
        for b in (s.geo,s.sem):self.assertEqual(int(torch.count_nonzero(b.lag_E.grad)),0)
        opt.step();step()
        for b in (s.geo,s.sem):self.assertGreater(float(b.lag_E.grad.abs().sum()),0);self.assertEqual(int(torch.count_nonzero(b.lag_Uz.grad)),0)
        opt.step();step()
        for b in (s.geo,s.sem):
            for p in (b.lag_Uz,b.lag_Um,b.lag_wq,b.lag_wp):self.assertTrue(torch.isfinite(p.grad).all());self.assertGreater(float(p.grad.abs().sum()),0)

    def test_ablations_isolation_double_off_exact_updates(self):
        s,h,c,g,mask,q=fixture()
        with torch.no_grad():s.readout.normal_(0,.03);s.omega.normal_(0,.01);s.geo.lag_E.normal_(0,.1);s.sem.lag_E.normal_(0,.1)
        no=copy.deepcopy(s);no.no_lag_correction=True;y=no(h,c,g,g,mask,q)[0]
        with torch.no_grad():no.geo.lag_E.add_(3);no.sem.lag_Uz.add_(2)
        self.assertTrue(torch.equal(y,no(h,c,g,g,mask,q)[0]))
        shared=copy.deepcopy(s);shared.shared_readout=True;y=shared(h,c,g,g,mask,q)[0]
        with torch.no_grad():shared.omega.add_(5)
        self.assertTrue(torch.equal(y,shared(h,c,g,g,mask,q)[0]))
        s.no_lag_correction=True;s.shared_readout=True;old=ForecastSpatialResponse(3,9,12)
        old.load_state_dict({k:s.state_dict()[k] for k in old.state_dict()})
        oo=torch.optim.Adam(old.parameters(),lr=.001);on=torch.optim.Adam(s.parameters(),lr=.001)
        for _ in range(3):
            oo.zero_grad();on.zero_grad();a=old(h,c,g,g,mask,q)[0];b=s(h,c,g,g,mask,q)[0];self.assertTrue(torch.equal(a,b))
            a.square().mean().backward();b.square().mean().backward()
            for name,p in old.named_parameters():self.assertTrue(torch.equal(p.grad,dict(s.named_parameters())[name].grad),name)
            oo.step();on.step()
            for name,p in old.named_parameters():self.assertTrue(torch.equal(p,dict(s.named_parameters())[name]),name)
        self.assertIsNone(s.omega.grad);self.assertIsNone(s.geo.lag_E.grad)

    def test_wrapper_temporal_rng_exact_and_boundaries(self):
        for domain,profile,c,p,ds in PROFILES_CASES:
            kw=dict(domain=domain,state_profile=profile,features=sum(PROFILES[profile],[]))
            torch.manual_seed(2024);old=Chapter4ForecastConditionedModel(c,p,2,**kw).eval();rng=torch.get_rng_state().clone()
            torch.manual_seed(2024);new=Chapter4LagReadoutModel(c,p,2,**kw).eval();self.assertTrue(torch.equal(rng,torch.get_rng_state()))
            for k,v in old.state_dict().items():self.assertTrue(torch.equal(v,new.state_dict()[k]))
            x=torch.randn(1,12,2,c);g=torch.tensor([[0,1],[1,0]]);mask=torch.ones(1,12,2,dtype=torch.bool)
            with torch.no_grad():old.spatial.readout.fill_(.02);new.spatial.readout.fill_(.02)
            self.assertTrue(torch.equal(old(x,g,g,mask),new(x,g,g,mask)))
            self.assertTrue(torch.equal(old(x,spatial_disabled=True),new(x,spatial_disabled=True)))
            native=new.temporal.model;native.head=Count(native.head);native.revin_layer=Count(native.revin_layer);new.temporal.u=Count(new.temporal.u)
            y,d=new(x,g,g,mask,return_diagnostics=True)
            self.assertTrue(torch.equal(d['H_before'],d['H_after']));self.assertTrue(torch.equal(d['standardized_before'][:,:,1:],d['standardized_after'][:,:,1:]))
            self.assertEqual(native.head.calls,['call']);self.assertEqual(new.temporal.u.calls,['call']);self.assertEqual(native.revin_layer.calls,['norm','denorm'])

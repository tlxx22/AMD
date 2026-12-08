"""Fixed synthetic CPU fixtures for calendar/read-source deltas; no real data."""
import copy, unittest
from unittest.mock import patch
import torch
from torch.nn import functional as F
from ch4.spatial_v7 import ContextReadSpatialResponse
from ch4.spatial_v8 import CalendarReadSpatialResponse
from ch4.model_v7 import Chapter4ContextReadModel
from ch4.model_v8 import Chapter4CalendarReadModel
from ch4.model import Chapter4Model
from ch4.bd_spec import PROFILES
from ch4.optimization import optimizer_and_scheduler
from ch4.protocol import resolved_optimization
from tests.test_ch4_bd_v3 import Count, PROFILES_CASES
NEW_NAMES=('tod_embedding.weight','dow_embedding.weight','calendar_B.weight','calendar_D.weight')


def calendar(b=2,slots=288):
    idx=(torch.arange(b*12).reshape(b,12)+slots-6)
    return torch.stack(((idx%slots).float()/slots,((idx//slots+6)%7).float()),-1)


def fixture():
    torch.manual_seed(881)
    m=CalendarReadSpatialResponse(3,9,slots=288)
    s=torch.randn(2,12,3,64,requires_grad=True);c=torch.randn(2,12,3,9,requires_grad=True)
    a=torch.ones(2,12,3,dtype=torch.bool);a[0,0]=False;a[1,1,1:]=False;a[0,2,0]=False
    return m,s,c,a,calendar()


class CalRead(unittest.TestCase):
    @classmethod
    def setUpClass(cls):torch.set_num_threads(2)

    def exact_common(self,a,b):
        aa=dict(a.named_parameters());bb=dict(b.named_parameters())
        self.assertEqual([n for n in bb if n in aa],list(aa))
        for n,p in aa.items():self.assertTrue(torch.equal(p,bb[n]),n)

    def test_initialization_rng_parameters_three_profiles(self):
        for domain,profile,channels,p,ds in PROFILES_CASES:
            slots=288 if profile=='PEMS' else 24
            torch.manual_seed(2024);old=ContextReadSpatialResponse(3,ds);rng=torch.get_rng_state().clone()
            torch.manual_seed(2024);new=CalendarReadSpatialResponse(3,ds,slots=slots)
            self.assertTrue(torch.equal(rng,torch.get_rng_state()));self.exact_common(old,new)
            self.assertEqual([n for n in dict(new.named_parameters()) if n not in dict(old.named_parameters())],list(NEW_NAMES))
            self.assertEqual(sum(t.numel() for t in new.parameters())-sum(t.numel() for t in old.parameters()),3384 if slots==288 else 1272)
            for name in ('calendar_B','calendar_D'):
                self.assertIsNone(getattr(new,name).bias);self.assertEqual(torch.count_nonzero(getattr(new,name).weight),0)
            kw=dict(domain=domain,state_profile=profile,features=sum(PROFILES[profile],[]))
            torch.manual_seed(2024);base=Chapter4ContextReadModel(channels,p,2,late_injection=True,**kw);rng=torch.get_rng_state().clone()
            for opts in ({},{'no_calendar':True},{'stem_read':True},{'no_calendar':True,'stem_read':True}):
                torch.manual_seed(2024);model=Chapter4CalendarReadModel(channels,p,2,**opts,**kw)
                self.assertTrue(torch.equal(rng,torch.get_rng_state()));self.exact_common(base,model)
                opt,_=optimizer_and_scheduler(model,resolved_optimization('ch4_v10_bd_calread_v8',domain),2)
                self.assertEqual(len(opt.param_groups),1)
                for name in NEW_NAMES:self.assertTrue(any(q is dict(model.spatial.named_parameters())[name] for q in opt.param_groups[0]['params']))

    def test_double_disabled_cache_exact_outputs_grad_clip_adam_cycle_rng(self):
        for domain,profile,channels,p,ds in PROFILES_CASES:
            kw=dict(domain=domain,state_profile=profile,features=sum(PROFILES[profile],[]))
            torch.manual_seed(2024);old=Chapter4ContextReadModel(channels,p,2,late_injection=True,**kw)
            torch.manual_seed(2024);new=Chapter4CalendarReadModel(channels,p,2,no_calendar=True,stem_read=True,**kw)
            with torch.no_grad():old.spatial.output.weight.normal_(0,.02);new.spatial.output.weight.copy_(old.spatial.output.weight)
            x=torch.randn(2,12,2,channels);a=torch.ones(2,12,2,dtype=torch.bool);a[0,2,1]=False
            self.exact_common(old,new)
            for training in (False,True):
                aa=copy.deepcopy(old).train(training);bb=copy.deepcopy(new).train(training)
                with patch.object(bb.spatial,'calendar',side_effect=AssertionError('unused calendar')),patch.object(bb.spatial,'calendar_aggregate',side_effect=AssertionError('must call original v7 path')):
                    torch.manual_seed(421);y=aa(x,available=a);r0=torch.get_rng_state().clone()
                    torch.manual_seed(421);z=bb(x,available=a);self.assertTrue(torch.equal(y,z));self.assertTrue(torch.equal(r0,torch.get_rng_state()))
                for n,v in aa.state_dict().items():self.assertTrue(torch.equal(v,bb.state_dict()[n]),n)
            aa=copy.deepcopy(old).train();bb=copy.deepcopy(new).train()
            cfg=resolved_optimization('ch4_v10_bd_calread_v8',domain)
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


    def test_calendar_zero_projections_nonzero_Wo_exact(self):
        for domain,profile,channels,p,ds in PROFILES_CASES:
            kw=dict(domain=domain,state_profile=profile,features=sum(PROFILES[profile],[]))
            for stem in (False,True):
                torch.manual_seed(2024);enabled=Chapter4CalendarReadModel(channels,p,2,stem_read=stem,**kw)
                with torch.no_grad():enabled.spatial.output.weight.normal_(0,.02)
                disabled=copy.deepcopy(enabled);disabled.no_calendar=True;disabled.spatial.no_calendar=True
                x=torch.randn(2,12,2,channels);a=torch.ones(2,12,2,dtype=torch.bool);cal=calendar(slots=enabled.spatial.slots)
                for train in (False,True):
                    aa=copy.deepcopy(enabled).train(train);bb=copy.deepcopy(disabled).train(train)
                    rng=torch.get_rng_state().clone()
                    y=aa(x,available=a,history_calendar=cal);after=torch.get_rng_state().clone()
                    torch.set_rng_state(rng);z=bb(x,available=a)
                    self.assertTrue(torch.equal(after,torch.get_rng_state()))
                    self.assertTrue(torch.equal(y,z),(domain,stem,train))
                    y.square().mean().backward()
                    for name in NEW_NAMES:self.assertIsNotNone(dict(aa.spatial.named_parameters())[name].grad,name)

    def test_calendar_B_D_formula_and_independent_gradient_paths(self):
        m,s,c,a,cal=fixture()
        with torch.no_grad():
            m.calendar_B.weight.normal_(0,.1);m.calendar_D.weight.normal_(0,.1)
            m.context_query.weight.normal_(0,.03);m.output.weight.normal_(0,.02)
        g=m.calendar(cal,2);er,es=m.inputs(s,c,a,None)
        ell,beta=m.calendar_relation(s,c,a,er,es,g)
        packed=torch.cat((torch.where(a[...,None],s,torch.zeros_like(s)),c,a[...,None].float()),-1).permute(0,2,1,3).reshape(2,3,-1)
        summary=F.gelu(F.linear(packed,m.history.weight,m.history.bias)+F.linear(g[:,-1],m.calendar_B.weight)[:,None])
        key=F.linear(torch.cat((summary,es[None].expand(2,-1,-1)),-1),m.key.weight).reshape(2,3,4,16).permute(0,2,3,1)
        ref=[]
        for bi in range(2):
            rows=[]
            for ki in range(12):
                legal=a[bi,ki];out=torch.zeros_like(key[bi])
                if legal.any():out[...,legal]=key[bi,...,legal].softmax(-1)
                rows.append(out)
            ref.append(torch.stack(rows))
        ref=torch.stack(ref);torch.testing.assert_close(beta,ref,atol=1e-6,rtol=1e-5)
        cot=torch.linspace(-.7,.9,beta.numel()).reshape_as(beta)
        ins=(s,c,m.calendar_B.weight,m.tod_embedding.weight,m.dow_embedding.weight)
        ga=torch.autograd.grad(beta,ins,cot,retain_graph=True);gb=torch.autograd.grad(ref,ins,cot,retain_graph=True)
        for x,y in zip(ga,gb):torch.testing.assert_close(x,y,atol=1e-6,rtol=1e-5)
        self.assertGreater(ga[2].abs().sum(),0);self.assertGreater(ga[3].abs().sum(),0)
        alt=cal.clone();alt[:,:,0]=((torch.round(alt[:,:,0]*288)+20)%288)/288;alt[:,:,1]=(alt[:,:,1]+1)%7
        ell2,beta2=m.calendar_relation(s,c,a,er,es,m.calendar(alt,2))
        self.assertFalse(torch.equal(beta,beta2)) # effective relative source weights, not shared logit offset
        message=m.calendar_aggregate(s,c,a,g)[0]
        gamma=m.calendar_gamma(s,message,c,er,g)
        inp=torch.cat((s,message,c,er[None,None].expand(2,12,-1,-1)),-1)
        refg=torch.tanh(F.linear(F.gelu(F.linear(inp,m.condition[0].weight,m.condition[0].bias)+F.linear(g,m.calendar_D.weight)[:,:,None]),m.condition[2].weight,m.condition[2].bias))
        torch.testing.assert_close(gamma,refg,atol=1e-6,rtol=1e-5)
        cotg=torch.linspace(-.7,.9,gamma.numel()).reshape_as(gamma)
        insg=(s,message,c,m.calendar_D.weight,m.tod_embedding.weight,m.dow_embedding.weight)
        ga=torch.autograd.grad(gamma,insg,cotg,retain_graph=True);gb=torch.autograd.grad(refg,insg,cotg,retain_graph=True)
        for x,y in zip(ga,gb):torch.testing.assert_close(x,y,atol=1e-6,rtol=1e-5)
        self.assertGreater(ga[3].abs().sum(),0);self.assertGreater(ga[4].abs().sum(),0)
        changed=g.clone();changed[:,5]+=1
        gg=m.calendar_gamma(s,message,c,er,changed)
        self.assertFalse(torch.equal(gg[:,5],gamma[:,5]));self.assertTrue(torch.equal(gg[:,:5],gamma[:,:5]));self.assertTrue(torch.equal(gg[:,6:],gamma[:,6:]))
        # B-only gradient is observed above, D-only below; no final-loss-only proxy.
        with torch.no_grad():m.calendar_B.weight.zero_()
        m.zero_grad();m.calendar_gamma(s,message.detach(),c,er,m.calendar(cal,2)).square().mean().backward()
        self.assertGreater(m.calendar_D.weight.grad.abs().sum(),0)

    def test_calendar_index_all_slots_and_invalid_inputs(self):
        for slots in (24,288):
            m=CalendarReadSpatialResponse(2,9,slots=slots)
            for dow in range(7):
                idx=torch.arange(slots).reshape(-1,12)
                cal=torch.stack((idx.float()/slots,torch.full_like(idx,dow).float()),-1)
                got=m.calendar(cal,slots//12)
                self.assertTrue(torch.equal(got[...,:8],m.tod_embedding(idx)))
                self.assertTrue(torch.equal(got[...,8:],m.dow_embedding(torch.full_like(idx,dow))))
            boundary=calendar(slots=slots);m.calendar(boundary,2)
            for col,val in [(0,-.01),(0,1.),(0,.5/slots),(0,float('nan')),(0,float('inf')),(1,-1.),(1,7.),(1,.5),(1,float('nan'))]:
                bad=boundary.clone();bad[0,0,col]=val
                with self.assertRaises(ValueError):m.calendar(bad,2)
            with self.assertRaises(ValueError):m.calendar(None,2)
            with self.assertRaises(ValueError):m.calendar(boundary[:,:11],2)

    def test_mask_permutation_batch_and_gradient_start(self):
        m,s,c,a,cal=fixture()
        y=m(s,c,a,history_calendar=cal)[0];y.square().mean().backward()
        self.assertEqual(torch.count_nonzero(y),0)
        m.zero_grad();cot=torch.linspace(-.7,.9,y.numel()).reshape_as(y)
        (m(s,c,a,history_calendar=cal)[0]*cot).sum().backward()
        self.assertGreater(m.output.weight.grad.abs().sum(),0)
        for name in NEW_NAMES:self.assertIsNotNone(dict(m.named_parameters())[name].grad)
        with torch.no_grad():
            m.output.weight.add_(-.001*m.output.weight.grad)
            m.calendar_B.weight.normal_(0,.1);m.calendar_D.weight.normal_(0,.1)
        m.zero_grad();y=m(s,c,a,history_calendar=cal)[0]
        y.square().mean().backward()
        for name in NEW_NAMES:self.assertTrue(torch.isfinite(dict(m.named_parameters())[name].grad).all());self.assertGreater(dict(m.named_parameters())[name].grad.abs().sum(),0)
        perm=torch.tensor([2,0,1]);z=m(s[:,:,perm],c[:,:,perm],a[:,:,perm],perm,cal)[0]
        torch.testing.assert_close(z,y[:,:,perm],atol=1e-6,rtol=1e-5)
        torch.testing.assert_close(m(s[:1],c[:1],a[:1],history_calendar=cal[:1])[0],y[:1],atol=1e-6,rtol=1e-5)
        empty=torch.zeros_like(a);m.zero_grad();z=m(s,c,empty,history_calendar=cal)[0]
        self.assertEqual(torch.count_nonzero(z),0);z.sum().backward()
        for name,p in m.named_parameters():self.assertIsNotNone(p.grad,name);self.assertTrue(torch.isfinite(p.grad).all(),name)
        self.assertEqual(torch.count_nonzero(y[~a]),0)

    def test_read_sources_calls_zero_disabled_and_future_not_consumed(self):
        from ch4.worker import predict
        for domain,profile,channels,p,ds in PROFILES_CASES:
            kw=dict(domain=domain,state_profile=profile,features=sum(PROFILES[profile],[]))
            for stem,no_cal in ((False,False),(False,True),(True,False),(True,True)):
                torch.manual_seed(2024);model=Chapter4CalendarReadModel(channels,p,2,stem_read=stem,no_calendar=no_cal,**kw).eval()
                x=torch.randn(2,12,2,channels);saved=x.clone();a=torch.ones(2,12,2,dtype=torch.bool);cal=calendar(slots=model.spatial.slots)
                native=copy.deepcopy(model.temporal).eval();flat=x.permute(0,2,1,3).reshape(4,12,channels)
                ref=native(flat)[:,:,0].reshape(2,2,p).permute(0,2,1)
                self.assertTrue(torch.equal(model(x,available=a,history_calendar=cal),ref))
                self.assertTrue(torch.equal(model(x,available=a,spatial_disabled=True),ref))
                with torch.no_grad():model.spatial.output.weight.normal_(0,.02)
                model.temporal.model.head=Count(model.temporal.model.head);model.temporal.u=Count(model.temporal.u)
                model.temporal.model.revin_layer=Count(model.temporal.model.revin_layer);model.temporal.model.downsample_layers[0]=Count(model.temporal.model.downsample_layers[0])
                order=[]
                block_fn=model.temporal._block;spatial_fn=model.spatial.forward
                def block(*args,**kwargs):order.append('block');return block_fn(*args,**kwargs)
                def space(*args,**kwargs):order.append('space');return spatial_fn(*args,**kwargs)
                with patch.object(model.temporal,'_block',side_effect=block) as blk,patch.object(model.spatial,'forward',side_effect=space) as sp:
                    y,d=model(x,available=a,history_calendar=cal,return_diagnostics=True)
                    read=d['H_stem'] if stem else d['H_before_late']
                    self.assertTrue(torch.equal(sp.call_args[0][0],read[:,0].reshape(2,2,64,12).permute(0,3,1,2)))
                    self.assertEqual(order,['space','block'] if stem else ['block','space']);self.assertEqual(blk.call_count,1);self.assertEqual(sp.call_count,1)
                self.assertTrue(torch.equal(x,saved));self.assertTrue(torch.equal(d['H_before_late'][:,1:],d['H_after'][:,1:]));self.assertTrue(torch.equal(d['H_stem'],d['H_block_input']))
                self.assertEqual(model.temporal.model.head.calls,['call']);self.assertEqual(model.temporal.u.calls,['call']);self.assertEqual(model.temporal.model.revin_layer.calls,['norm','denorm']);self.assertEqual(model.temporal.model.downsample_layers[0].calls,['call'])
                y.square().mean().backward();self.assertTrue(torch.isfinite(model.spatial.output.weight.grad).all())
                batch=dict(x=x,available=a,history_calendar=cal,future_calendar=object(),y=object())
                z=predict(model,batch,{}, {},'cpu',0)[0];self.assertEqual(z.shape,(2,p,2))

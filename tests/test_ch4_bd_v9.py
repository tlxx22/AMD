"""Synthetic FP32 slot routing tests, with separately exact cache checks."""
import unittest, copy
from unittest.mock import patch
import torch
from ch4.spatial_v9 import SlotRouteSpatialResponse
from ch4.model_v9 import Chapter4SlotRouteModel
from ch4.model_v8 import Chapter4CalendarReadModel
from ch4.optimization import optimizer_and_scheduler
from ch4.protocol import resolved_optimization
from ch4.bd_spec import PROFILES
from tests.test_ch4_bd_v3 import PROFILES_CASES, Count
from tests.test_ch4_bd_v8 import calendar
NEW_NAMES=('slot_key','time_matrix','relative_bias')
def close(a,b):
    torch.testing.assert_close(a,b,atol=1e-6,rtol=1e-5)
class SlotRoute(unittest.TestCase):
    @classmethod
    def setUpClass(cls):torch.set_num_threads(2)
    def exact_common(self,a,b):
        aa=dict(a.named_parameters());bb=dict(b.named_parameters())
        self.assertEqual([n for n in bb if n in aa],list(aa))
        for n,p in aa.items():self.assertTrue(torch.equal(p,bb[n]),n)

    def test_double_disabled_cache_exact_outputs_grad_clip_adam_cycle_rng(self):
        from ch4.worker import make_model
        from ch4 import bd_spec_v8 as v8, bd_spec_v9 as v9
        from ch4.prepare_bd_v9 import PARENT_PLAN
        from ch4.runtime_io import read
        parent=read(PARENT_PLAN)
        for domain,profile,channels,p,ds in PROFILES_CASES:
            original = next(t for t in parent['tasks'] if t['domain']==domain and t['model']==v8.REVISION)
            original = copy.deepcopy(original)
            original['N']=2
            torch.manual_seed(2024);old=make_model(original,{});before=torch.get_rng_state().clone()
            torch.manual_seed(2024);new=make_model(v9.transform(original,v9.CONTROL_REVISION),{})
            self.assertTrue(torch.equal(before,torch.get_rng_state()))
            cal=calendar(slots=old.spatial.slots)
            with torch.no_grad():old.spatial.output.weight.normal_(0,.02);new.spatial.output.weight.copy_(old.spatial.output.weight)
            x=torch.randn(2,12,2,channels);a=torch.ones(2,12,2,dtype=torch.bool);a[0,2,1]=False
            self.exact_common(old,new)
            for training in (False,True):
                aa=copy.deepcopy(old).train(training);bb=copy.deepcopy(new).train(training)
                with patch.object(bb.spatial,'slot_weights',side_effect=AssertionError('unused A')),patch.object(bb.spatial,'time_context',side_effect=AssertionError('unused T')):
                    torch.manual_seed(421);y=aa(x,available=a,history_calendar=cal);r0=torch.get_rng_state().clone()
                    torch.manual_seed(421);z=bb(x,available=a,history_calendar=cal);self.assertTrue(torch.equal(y,z));self.assertTrue(torch.equal(r0,torch.get_rng_state()))
                for n,v in aa.state_dict().items():self.assertTrue(torch.equal(v,bb.state_dict()[n]),n)
            aa=copy.deepcopy(old).train();bb=copy.deepcopy(new).train()
            cfg=resolved_optimization('ch4_v10_bd_calread_v8',domain)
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


    def test_read_sources_calls_zero_disabled_and_future_not_consumed(self):
        from ch4.worker import predict
        for domain,profile,channels,p,ds in PROFILES_CASES:
            kw=dict(domain=domain,state_profile=profile,features=sum(PROFILES[profile],[]))
            stem=False
            for no_slot,no_time in ((False,False),(False,True),(True,False),(True,True)):
                torch.manual_seed(2024);model=Chapter4SlotRouteModel(channels,p,2,no_slot_key=no_slot,no_route_time=no_time,**kw).eval()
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

    def test_initialization_and_enabled_exact(self):
        for domain,profile,channels,p,ds in PROFILES_CASES:
            kw=dict(domain=domain,state_profile=profile,features=sum(PROFILES[profile],[]))
            torch.manual_seed(2024);old=Chapter4CalendarReadModel(channels,p,2,**kw);rng=torch.get_rng_state().clone()
            torch.manual_seed(2024);new=Chapter4SlotRouteModel(channels,p,2,**kw)
            self.assertTrue(torch.equal(rng,torch.get_rng_state()));self.exact_common(old,new)
            extra=[t for name,t in new.named_parameters() if name not in dict(old.named_parameters())]
            self.assertEqual([t.shape for t in extra],[(4,16,16),(4,16,16),(4,16,11)])
            self.assertEqual(sum(t.numel() for t in extra),2752)
            self.assertTrue(all(t.dtype==torch.float32 and t.count_nonzero()==0 for t in extra))
            with torch.no_grad():
                old.spatial.output.weight.normal_(0,.02);new.spatial.output.weight.copy_(old.spatial.output.weight)
            x=torch.randn(2,12,2,channels);a=torch.ones(2,12,2,dtype=torch.bool);a[0,2]=False
            kwargs=dict(available=a,history_calendar=calendar(slots=new.spatial.slots))
            rng=torch.get_rng_state().clone();y=old(x,**kwargs);torch.set_rng_state(rng);z=new(x,**kwargs)
            self.assertTrue(torch.equal(y,z),domain);z.square().mean().backward()
            for t in extra:self.assertGreater(t.grad.abs().sum(),0)

    def test_source_formula_vjp_and_reversal(self):
        torch.manual_seed(921)
        m=SlotRouteSpatialResponse(3,9,slots=288)
        upstream=torch.randn(2,4,16,3,requires_grad=True);key=upstream.tanh()
        value=torch.randn(2,12,4,3,16,requires_grad=True)
        a=torch.ones(2,12,3,dtype=torch.bool);a[0,0]=False;a[1,2,1:]=False;a[1,3,2]=False
        with torch.no_grad():m.slot_key.normal_(0,.2)
        actual=m.slot_weights(key,value,a) @ value
        ref=torch.zeros_like(actual)
        for b in range(2):
            for k in range(12):
                keep=a[b,k]
                if not keep.any():continue
                v=value[b,k,:,keep,:]
                logits=key[b,:,:,keep]+(m.slot_key[:,:,None,:]*v[:,None,:,:]).sum(-1)/4
                ref[b,k]=logits.softmax(-1)@v
        close(actual,ref)
        cot=torch.linspace(-.7,.9,actual.numel()).reshape_as(actual)
        params=(m.slot_key,value,upstream)
        for l,r in zip(torch.autograd.grad(actual,params,cot,retain_graph=True),torch.autograd.grad(ref,params,cot)):close(l,r)
        with torch.no_grad():
            m.slot_key.fill_(1);value.zero_();value[:,0,:,0]=1;value[:,1,:,1]=1
            key=torch.zeros_like(key);mask=torch.ones_like(a)
            from ch4.spatial_v6 import source_softmax
            old=source_softmax(key,mask);self.assertTrue(torch.equal(old[:,0],old[:,1]))
            weights=m.slot_weights(key,value,mask)
            self.assertTrue((weights[:,0,:,:,0]>weights[:,0,:,:,1]).all())
            self.assertTrue((weights[:,1,:,:,0]<weights[:,1,:,:,1]).all())

    def test_time_formula_vjp_masks_content_and_direction(self):
        torch.manual_seed(922)
        m=SlotRouteSpatialResponse(3,9,slots=288)
        c=torch.randn(2,12,4,16,16,requires_grad=True)
        a=torch.ones(2,12,3,dtype=torch.bool);a[0,:2]=False;a[0,4]=False;a[1]=False
        with torch.no_grad():m.time_matrix.normal_(0,.13);m.relative_bias.normal_(0,.17)
        y=m.time_context(c,a);ref=torch.zeros_like(y)
        for k in range(12):
            if not a[0,k].any():continue
            ts=[i for i in range(k+1) if a[0,i].any()]
            scores=torch.stack([torch.einsum('hrd,hde,hre->hr',c[0,k],m.time_matrix,c[0,t])/4+
                                (m.relative_bias[:,:,k-t-1] if k!=t else 0) for t in ts],-1)
            ref[0,k]=c[0,k]+torch.einsum('hrt,thrd->hrd',scores.softmax(-1)-1/len(ts),c[0,ts])
        close(y,ref);cot=torch.linspace(-.4,.6,y.numel()).reshape_as(y)
        params=(c,m.time_matrix,m.relative_bias)
        for l,r in zip(torch.autograd.grad(y,params,cot),torch.autograd.grad(ref,params,cot)):close(l,r)
        changed=c.detach().clone();changed[:,7:]+=2;self.assertTrue(torch.equal(y[:,:7],m.time_context(changed,a)[:,:7]))
        self.assertTrue(torch.equal(y[0,2],c[0,2]));self.assertFalse(y[~a.any(-1)].any())
        const=c[:,:1].expand_as(c);close(m.time_context(const,a),const.masked_fill(~a.any(-1)[:,:,None,None,None],0))
        self.assertFalse(torch.allclose(m.time_context(c*2,a),2*y))  # fixed linear mixing would commute with scaling

    def test_integrated_context_distribution_and_masks(self):
        torch.manual_seed(923);m=SlotRouteSpatialResponse(3,9,slots=288)
        with torch.no_grad():
            for t in (m.slot_key,m.time_matrix,m.relative_bias,m.output.weight,m.context_query.weight):t.normal_(0,.12)
        s=torch.randn(2,12,3,64);c=torch.randn(2,12,3,9);a=torch.ones(2,12,3,dtype=torch.bool)
        a[0,0]=False;a[0,2,1]=False;cal=calendar()
        contexts=[]
        def record(ctx,valid):
            ans=SlotRouteSpatialResponse.time_context(m,ctx,valid);contexts.append(ans);return ans
        with patch.object(m,'time_context',side_effect=record),patch.object(m,'distribute',wraps=m.distribute) as dist:
            y,_=m(s,c,a,history_calendar=cal);self.assertIs(dist.call_args.args[-1],contexts[0])
        close(m(s[:1],c[:1],a[:1],history_calendar=cal[:1])[0],y[:1]);perm=torch.tensor([1,2,0])
        close(m(s[:,:,perm],c[:,:,perm],a[:,:,perm],perm,cal)[0],y[:,:,perm])
        self.assertFalse(y[~a].any())
        empty=m(s,c,torch.zeros_like(a),history_calendar=cal)[0];self.assertFalse(empty.any())
        empty.sum().backward();self.assertTrue(all(torch.isfinite(p.grad).all() for p in m.parameters()))
        for no_slot, no_time in ((True, False), (False, True)):
            variant = copy.deepcopy(m)
            variant.no_slot_key, variant.no_route_time = no_slot, no_time
            optimizer = torch.optim.Adam(variant.parameters(), lr=.001)
            optimizer.zero_grad(set_to_none=True)
            variant(s, c, a, history_calendar=cal)[0].square().mean().backward()
            optimizer.step()
            for param, disabled in ((variant.slot_key, no_slot), (variant.time_matrix, no_time),
                                    (variant.relative_bias, no_time)):
                self.assertEqual(param.grad is None, disabled)
                self.assertEqual(param in optimizer.state, not disabled)
                if not disabled:
                    self.assertGreater(param.grad.abs().sum(), 0)

"""Synthetic FP32 slot routing tests, with separately exact cache checks."""
import unittest, copy
from unittest.mock import patch
import torch
from ch4.spatial_v10 import SourceLagSpatialResponse
from ch4.model_v10 import Chapter4SourceLagModel
from ch4.model_v8 import Chapter4CalendarReadModel
from ch4.optimization import optimizer_and_scheduler
from ch4.protocol import resolved_optimization
from ch4.bd_spec import PROFILES
from tests.test_ch4_bd_v3 import PROFILES_CASES, Count
from tests.test_ch4_bd_v8 import calendar
NEW_NAMES=('F_s','F_b','W_R','L_R')
def close(a,b):
    torch.testing.assert_close(a,b,atol=1e-6,rtol=1e-5)
class SourceLag(unittest.TestCase):
    @classmethod
    def setUpClass(cls):torch.set_num_threads(2)
    def exact_common(self,a,b):
        aa=dict(a.named_parameters());bb=dict(b.named_parameters())
        self.assertEqual([n for n in bb if n in aa],list(aa))
        for n,p in aa.items():self.assertTrue(torch.equal(p,bb[n]),n)

    def test_double_disabled_cache_exact_outputs_grad_clip_adam_cycle_rng(self):
        from ch4.worker import make_model
        from ch4 import bd_spec_v8 as v8, bd_spec_v10 as v10
        from ch4.prepare_bd_v10 import PARENT_PLAN
        from ch4.runtime_io import read
        parent=read(read(PARENT_PLAN)['parent_development_plan']['path'])
        for domain,profile,channels,p,ds in PROFILES_CASES:
            original = next(t for t in parent['tasks'] if t['domain']==domain and t['model']==v8.REVISION)
            original = copy.deepcopy(original)
            original['N']=2
            torch.manual_seed(2024);old=make_model(original,{});before=torch.get_rng_state().clone()
            torch.manual_seed(2024);new=make_model(v10.transform(original,v10.CONTROL_REVISION),{})
            self.assertTrue(torch.equal(before,torch.get_rng_state()))
            cal=calendar(slots=old.spatial.slots)
            with torch.no_grad():old.spatial.output.weight.normal_(0,.02);new.spatial.output.weight.copy_(old.spatial.output.weight)
            x=torch.randn(2,12,2,channels);a=torch.ones(2,12,2,dtype=torch.bool);a[0,2,1]=False
            self.exact_common(old,new)
            for training in (False,True):
                aa=copy.deepcopy(old).train(training);bb=copy.deepcopy(new).train(training)
                with patch.object(bb.spatial,'source_payload',side_effect=AssertionError('unused A')),patch.object(bb.spatial,'receiver_read',side_effect=AssertionError('unused T')):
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
                torch.manual_seed(2024);model=Chapter4SourceLagModel(channels,p,2,no_source_value=no_slot,no_receiver_lag=no_time,**kw).eval()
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
            torch.manual_seed(2024);new=Chapter4SourceLagModel(channels,p,2,**kw)
            self.assertTrue(torch.equal(rng,torch.get_rng_state()));self.exact_common(old,new)
            extra=[t for name,t in new.named_parameters() if name not in dict(old.named_parameters())]
            self.assertEqual([t.shape for t in extra],[(64,16),(64,16),(64,64+ds),(4,11,16)])
            self.assertEqual(sum(t.numel() for t in extra),2048+64*(64+ds)+704)
            self.assertTrue(all(t.dtype==torch.float32 and t.count_nonzero()==0 for t in extra))
            with torch.no_grad():
                old.spatial.output.weight.normal_(0,.02);new.spatial.output.weight.copy_(old.spatial.output.weight)
            x=torch.randn(2,12,2,channels);a=torch.ones(2,12,2,dtype=torch.bool);a[0,2]=False
            kwargs=dict(available=a,history_calendar=calendar(slots=new.spatial.slots))
            rng=torch.get_rng_state().clone();y=old(x,**kwargs);torch.set_rng_state(rng);z=new(x,**kwargs)
            self.assertTrue(torch.equal(y,z),domain);z.square().mean().backward()
            for t in extra:self.assertGreater(t.grad.abs().sum(),0)

    def test_full_reference_vjp_four_corners(self):
        # Fixed FP32 fixture; separate synthetic contractions, no frozen alpha or beta.
        from ch4.spatial_v10 import SourceLagSpatialResponse
        from torch.nn import functional as F
        torch.manual_seed(10321)
        for ds in (20,11,9):
            for no_i,no_r in ((False,False),(True,False),(False,True),(True,True)):
                mod=SourceLagSpatialResponse(3,ds,2024,slots=24 if ds!=9 else 288,
                    no_source_value=no_i,no_receiver_lag=no_r)
                with torch.no_grad():
                    for p in (mod.F_s,mod.F_b,mod.W_R,mod.L_R,mod.output.weight,mod.context_query.weight):
                        p.normal_(0,.08)
                s=torch.randn(1,12,3,64,requires_grad=True)
                c=torch.randn(1,12,3,ds,requires_grad=True)
                a=torch.tensor([[[(t+j)%4!=0 and t not in (0,4) for j in range(3)] for t in range(12)]])
                cal=calendar(slots=mod.slots)[:1]
                actual,_=mod(s,c,a,history_calendar=cal)
                g=mod.calendar(cal,1);er=mod.receiver_embedding.weight;es=mod.source_embedding.weight
                packed=torch.cat((s.masked_fill(~a[...,None],0),c,a[...,None]),-1)
                summary=F.gelu(mod.history(packed.transpose(1,2).reshape(1,3,-1))+mod.calendar_B(g[:,-1:]))
                ell=mod.query(torch.cat((summary,er[None]),-1)).reshape(3,4,16)
                key=mod.key(torch.cat((summary,es[None]),-1)).reshape(3,4,16)
                x=torch.cat((s,c),-1)[0]
                q=mod.context_query(x).reshape(12,3,4,16)
                scale=(1+F.linear(es,mod.F_s).tanh()).view(3,4,16)
                shift=F.linear(es,mod.F_b).view(3,4,16)
                qr=F.linear(x,mod.W_R).view(12,3,4,16)
                control=[];payload=[]
                for t in range(12):
                    ids=a[0,t].nonzero().flatten().tolist()
                    v=mod.value(x[t]).reshape(3,4,16)
                    if not ids:
                        control.append(s.new_zeros(4,16,16));payload.append(control[-1]);continue
                    beta=key[ids].softmax(0)
                    control.append(sum(beta[u,:,:,None]*v[j,:,None,:] for u,j in enumerate(ids)))
                    payload.append(control[-1] if no_i else sum(beta[u,:,:,None]*(scale[j]*v[j]+shift[j])[:,None,:] for u,j in enumerate(ids)))
                messages=[]
                for k in range(12):
                    alpha=(ell+(q[k,:,:,None,:]*control[k][None]).sum(-1)/4).softmax(-1)
                    legal=[t for t in range(k+1) if a[0,t].any()]
                    m=(alpha[...,None]*payload[k]).sum(-2)
                    if legal and not no_r:
                        logits=[]
                        for t in legal:
                            content=(qr[k,:,:,None,:]*control[t]).sum(-1)
                            bias=0 if k==t else er @ mod.L_R[:,k-t-1].T
                            logits.append((content+(bias if k==t else bias[...,None]))/4)
                        probs=torch.stack(logits,-1).softmax(-1)
                        for j,t in enumerate(legal):
                            m=m+(alpha[...,None]*(probs[...,j,None]-1/len(legal))*payload[t]).sum(-2)
                    messages.append(m.reshape(3,64).masked_fill(~a[0,k,:,None],0))
                m=torch.stack(messages)[None]
                gamma=mod.calendar_gamma(s,m,c,er,g)
                expected=mod.output(mod.w0(m)+mod.right(mod.left(m)*gamma)).masked_fill(~a[...,None],0)
                close(actual,expected)
                params=dict(s=s,c=c,**dict(mod.named_parameters()))
                cot=torch.linspace(-.7,.9,actual.numel()).reshape_as(actual)/actual.numel()
                ga=torch.autograd.grad(actual,tuple(params.values()),cot,allow_unused=True)
                gb=torch.autograd.grad(expected,tuple(params.values()),cot,allow_unused=True)
                for name,u,v in zip(params,ga,gb):
                    with self.subTest(ds=ds,no_i=no_i,no_r=no_r,gradient=name):
                        if u is None or v is None:self.assertIs(u,v)
                        else:close(u,v)

    def test_identity_exchange_and_receiver_read(self):
        from ch4.spatial_v10 import SourceLagSpatialResponse
        torch.manual_seed(10322)
        mod=SourceLagSpatialResponse(2,9,2024,slots=288)
        es=torch.zeros(2,16);es[0,0]=1;es[1,1]=1
        values=torch.zeros(1,1,2,4,16);values[:,:,0]=1;values[:,:,1]=2
        with torch.no_grad():mod.F_s[0,0]=1
        a=mod.source_payload(values,es).mean(2);b=mod.source_payload(values.flip(2),es).mean(2)
        self.assertGreater((a-b).abs().max(),.1)
        with torch.no_grad():mod.F_b[1,0]=2
        z=mod.source_payload(torch.zeros_like(values),es)
        self.assertGreater((z[:,:,0]-z[:,:,1]).abs().max(),1.)
        # Identical zero observations isolate the additive source-identity term.
        left = .75*z[:,:,0] + .25*z[:,:,1]
        right = .25*z[:,:,0] + .75*z[:,:,1]
        close((left-right).flatten(), torch.nn.functional.linear(es,mod.F_b).diff(dim=0).flatten()*-.5)
        self.assertGreater((left-right).abs().max(),.5)
        x=torch.zeros(1,12,2,73);ctrl=torch.zeros(1,12,4,16,16);ctrl[:,1,:,:,0]=1
        payload=ctrl.clone();alpha=torch.full((1,12,4,2,16),1/16)
        a=torch.ones(1,12,2,dtype=torch.bool);a[:,0]=False;a[:,3]=False
        with torch.no_grad():mod.L_R[0,0,0]=3
        out=mod.receiver_read(x,es,ctrl,payload,alpha,a)
        self.assertGreater((out[:,2,0,0]-out[:,2,0,1]).abs().max(),.05)
        self.assertEqual(out[:,:2].count_nonzero(),0)
        with torch.no_grad():mod.L_R.zero_();mod.W_R[0,0]=4
        x[:,2,1,0]=1
        out=mod.receiver_read(x,es,ctrl,payload,alpha,a)
        self.assertGreater((out[:,2,0,0]-out[:,2,0,1]).abs().max(),.05)
        future=ctrl.clone();future[:,3:]+=2
        self.assertTrue(torch.equal(out[:,:3],mod.receiver_read(x,es,future,future,alpha,a)[:,:3]))
        close(mod.receiver_read(x,es,ctrl,torch.ones_like(ctrl),alpha,a),torch.zeros_like(out))

    def test_control_invariance_mask_permutation_and_batch(self):
        from ch4.spatial_v10 import SourceLagSpatialResponse
        torch.manual_seed(10323)
        mod=SourceLagSpatialResponse(3,11,2024,slots=24)
        for p in (mod.F_s,mod.F_b,mod.W_R,mod.L_R,mod.output.weight):
            with torch.no_grad():p.normal_(0,.1)
        s=torch.randn(2,12,3,64,requires_grad=True);c=torch.randn(2,12,3,11)
        a=torch.ones(2,12,3,dtype=torch.bool);a[0]=False;a[1,3:5]=False;a[1,1,0]=False
        with torch.no_grad():s[1,2,0].zero_()
        cal=calendar(slots=24)
        captured=[]
        original=mod.receiver_read
        def trace(x,er,c0,ci,alpha,available):
            captured.append((c0.detach().clone(),ci.detach().clone(),alpha.detach().clone()))
            return original(x,er,c0,ci,alpha,available)
        from ch4.spatial_v10 import history_softmax
        betas=[];time=[]
        relation=mod.calendar_relation
        def capture_relation(*args):
            ell,beta=relation(*args);betas.append(beta.detach().clone());return ell,beta
        def capture_time(scores,legal):
            p=history_softmax(scores,legal)
            time.append((scores.detach().clone(),p.detach().clone()))
            valid=legal.expand_as(p)
            close(p.sum(-1),valid.any(-1).float())
            self.assertEqual(p[~valid].count_nonzero(),0)
            return p
        rng=torch.get_rng_state().clone()
        with patch.object(mod,'receiver_read',side_effect=trace),patch.object(mod,'calendar_relation',side_effect=capture_relation),patch('ch4.spatial_v10.history_softmax',side_effect=capture_time):
            y,_=mod(s,c,a,history_calendar=cal);mod.no_source_value=True
            torch.set_rng_state(rng)
            mod(s,c,a,history_calendar=cal);mod.no_source_value=False
        self.assertTrue(torch.equal(betas[0],betas[1]))
        self.assertEqual(len(time),48)
        for k in range(12):
            self.assertTrue(torch.equal(time[2*k][0],time[24+2*k][0]))
            legal=a[:,:k+1].any(-1)
            self.assertEqual(time[2*k][0].shape,(2,4,3,16,k+1))
            single=legal.sum(-1)==1
            close(time[2*k][1][single],time[2*k+1][1][single])
        self.assertTrue(torch.equal(captured[0][0],captured[1][0]))
        self.assertTrue(torch.equal(captured[0][2],captured[1][2]))
        self.assertGreater((captured[0][1]-captured[1][1]).abs().max(),0)
        self.assertEqual(y[~a].count_nonzero(),0)
        ids=torch.tensor([2,0,1])
        z,_=mod(s[:,:,ids],c[:,:,ids],a[:,:,ids],ids,cal);close(y[:,:,ids],z)
        z,_=mod(s[1:],c[1:],a[1:],history_calendar=cal[1:]);close(y[1:],z)
        y.sum().backward();self.assertTrue(torch.isfinite(s.grad).all())

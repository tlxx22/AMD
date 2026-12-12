"""Synthetic FP32 pair and contrast tests, with separately exact cache checks."""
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
NEW_NAMES=('pair_query.weight','pair_key.weight','gate.weight','gate.bias','contrast.weight')
def close(a,b):
    torch.testing.assert_close(a,b,atol=1e-6,rtol=1e-5)
class CountRev(Count):
    @property
    def stdev(self):return self.module.stdev

class PairScale(unittest.TestCase):
    @classmethod
    def setUpClass(cls):torch.set_num_threads(2)
    def exact_common(self,a,b):
        aa=dict(a.named_parameters());bb=dict(b.named_parameters())
        self.assertEqual([n for n in bb if n in aa],list(aa))
        for n,p in aa.items():self.assertTrue(torch.equal(p,bb[n]),n)

    def test_double_disabled_cache_exact_outputs_grad_clip_adam_cycle_rng(self):
        from ch4.worker import make_model
        from ch4 import bd_spec_v8 as v8, bd_spec_v11 as v11
        from ch4.prepare_bd_v11 import PARENT_PLAN
        from ch4.runtime_io import read
        parent=read(read(read(PARENT_PLAN)['parent_development_plan']['path'])['parent_development_plan']['path'])
        for domain,profile,channels,p,ds in PROFILES_CASES:
            original = next(t for t in parent['tasks'] if t['domain']==domain and t['model']==v8.REVISION)
            original = copy.deepcopy(original)
            original['N']=2
            torch.manual_seed(2024);old=make_model(original,{});before=torch.get_rng_state().clone()
            torch.manual_seed(2024);new=make_model(v11.transform(original,v11.CONTROL_REVISION),{})
            self.assertTrue(torch.equal(before,torch.get_rng_state()))
            cal=calendar(slots=old.spatial.slots)
            with torch.no_grad():old.spatial.output.weight.normal_(0,.02);new.spatial.output.weight.copy_(old.spatial.output.weight)
            x=torch.randn(2,12,2,channels);a=torch.ones(2,12,2,dtype=torch.bool);a[0,2,1]=False
            self.exact_common(old,new)
            for training in (False,True):
                aa=copy.deepcopy(old).train(training);bb=copy.deepcopy(new).train(training)
                with patch.object(bb.spatial.pair_query,'forward',side_effect=AssertionError('unused A')),patch.object(bb.spatial.contrast,'forward',side_effect=AssertionError('unused T')):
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
            for no_pair,scaled in ((False,False),(False,True),(True,False)):
                torch.manual_seed(2024);model=Chapter4PairScaleModel(channels,p,2,no_pair=no_pair,receiver_scaled=scaled,**kw).eval()
                x=torch.randn(2,12,2,channels);saved=x.clone();a=torch.ones(2,12,2,dtype=torch.bool);cal=calendar(slots=model.spatial.slots)
                native=copy.deepcopy(model.temporal).eval();flat=x.permute(0,2,1,3).reshape(4,12,channels)
                ref=native(flat)[:,:,0].reshape(2,2,p).permute(0,2,1)
                self.assertTrue(torch.equal(model(x,available=a,history_calendar=cal),ref))
                self.assertTrue(torch.equal(model(x,available=a,spatial_disabled=True),ref))
                with torch.no_grad():model.spatial.output.weight.normal_(0,.02)
                model.temporal.model.head=Count(model.temporal.model.head);model.temporal.u=Count(model.temporal.u)
                model.temporal.model.revin_layer=CountRev(model.temporal.model.revin_layer);model.temporal.model.downsample_layers[0]=Count(model.temporal.model.downsample_layers[0])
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

    def test_registration_and_disabled_grad(self):
        import os,json
        from pathlib import Path
        from ch4.worker import make_model
        from ch4.bd_spec_v11 import transform,ALL_MODELS
        from ch4.runtime_io import read
        e=Path(os.environ['M7_CPU_EVIDENCE'])
        plan=read(e.parents[1]/'development-plan.json')
        rows=[]
        for task in plan['tasks'][:4]+plan['tasks'][12:20]:
            ds=task['structure']['space']['state_dim']
            b=6144+4*(65+ds)
            d=96*task['P']
            self.assertEqual(b+d,{20:6580,11:6544,9:7592}[ds])
            weights=None
            for i,revision in enumerate(ALL_MODELS):
                torch.manual_seed(2024)
                net=make_model(transform(task,revision),{})
                state=torch.get_rng_state().clone()
                params=dict(net.named_parameters())
                self.assertEqual(tuple(n.split('spatial.')[1] for n in list(params)[-5:]),NEW_NAMES)
                self.assertTrue(all(t.dtype==torch.float32 for t in params.values()))
                if weights is None:weights=copy.deepcopy(net);rng=state
                self.exact_common(weights,net)
                self.assertTrue(torch.equal(rng,state))
                self.assertTrue(all(not t.count_nonzero() for t in list(params.values())[-3:]))
                self.assertEqual(sum(t.numel() for t in list(params.values())[-5:]),b+d)
                total=sum(t.numel() for t in params.values())
                disabled=(0,b,0,b+d)[i]
                if i==0 or (task['domain'] in ('UrbanEV','PEMS08')):
                    rows.append(dict(domain=task['domain'],H=task['H'],model=revision,base_v8=total-b-d,
                                     registered=total,enabled=total-disabled,disabled=disabled,B_added=b,D_added=d))
        self.assertEqual(len(rows),27)
        (e/'parameters.json').write_text(json.dumps(rows,indent=2)+'\n')
        layer=PairScaleSpatialResponse(3,9,2024,slots=288,pred_len=12,no_pair=True,reference=False)
        opt=torch.optim.Adam(layer.parameters())
        with torch.no_grad():layer.contrast.weight.fill_(.02)
        a=torch.ones(2,12,3,dtype=torch.bool)
        with patch.object(layer.gate,'forward',side_effect=AssertionError),patch('ch4.spatial_v11.pair_read',side_effect=AssertionError):
            s=torch.randn(2,12,3,64);c=torch.randn(2,12,3,9);cal=calendar(slots=288)
            g=layer.calendar(cal,2)
            got=layer.messages(s,c,a,*layer.inputs(s,c,a,None),g)[0]
            self.assertTrue(torch.equal(got,layer.calendar_aggregate(s,c,a,g)[0]))
            layer(s,c,a,history_calendar=cal)[1].square().mean().backward()
            opt.step()
        for n in NEW_NAMES[:-1]:
            t=dict(layer.named_parameters())[n]
            self.assertIsNone(t.grad);self.assertNotIn(t,opt.state)

    def test_pair_reference_vjp_masks_and_identities(self):
        from ch4.spatial_v11 import packed_sum,pair_read
        from torch.nn.functional import gelu
        torch.manual_seed(981)
        for domain,profile,channels,p,ds in PROFILES_CASES:
            layer=PairScaleSpatialResponse(4,ds,2024,slots=288 if ds==9 else 24,pred_len=p,no_pair=False,reference=False)
            with torch.no_grad():
                for mod in (layer.gate,layer.output,layer.contrast,layer.calendar_B,layer.calendar_D,layer.context_query):
                    mod.weight.normal_(0,.04)
            a=torch.rand(2,12,4)>.3
            a[:,0]=False;a[:,1]=False;a[:,1,0]=True;a[:,:,3]=False;a[:,11,1]=False
            s=torch.randn(2,12,4,64);s[:,1,0]=0;s.requires_grad_()
            c=torch.randn(2,12,4,ds,requires_grad=True)
            cal=calendar(slots=layer.slots)
            er,es=layer.inputs(s,c,a,None)
            g=layer.calendar(cal,2)
            got=layer(s,c,a,history_calendar=cal)
            x=torch.cat((s,c),-1)
            v=torch.stack([layer.value(x[:,k]) for k in range(12)],1).view(2,12,4,4,16)
            u=gelu(layer.history(torch.cat((s.masked_fill(~a[...,None],0),c,a.float()[...,None]),-1).transpose(1,2).flatten(2))+layer.calendar_B(g[:,-1:]))
            def norm(mod,e):
                raw=mod(torch.cat((u,e.expand(2,-1,-1)),-1)).reshape(2,4,4,16).transpose(1,2)
                return raw,raw/(1+(raw*raw).sum(-1,keepdim=True)).sqrt()
            rawq,q=norm(layer.pair_query,er);rawk,key=norm(layer.pair_key,es)
            scores=(q@key.transpose(2,3))*8
            num,den=packed_sum(scores.exp(),v,a)
            direct=pair_read(rawq,rawk,v,a)
            reference=torch.zeros_like(v)
            for b in range(2):
                for h in range(4):
                    for k in range(12):
                        valid=a[b,k]
                        vv=v[b,k,valid,h]
                        logits=scores[b,h,:,valid]
                        close(den[b,k,:,h,0],logits.exp().sum(-1))
                        close(num[b,k,:,h],logits.exp()@vv)
                        if valid.any():reference[b,k,:,h]=logits.softmax(-1)@vv
            close(direct,reference)
            self.assertTrue(torch.equal(direct,pair_read(rawq,rawk,v.masked_fill(~a[...,None,None],1000),a)))
            close(direct[:,1],v[:,1,:1].expand(-1,4,-1,-1))
            route,_=layer.calendar_aggregate(s,c,a,g)
            w=layer.gate(x).sigmoid()[...,None]
            msg=((1-w)*route.reshape_as(v)+w*reference).flatten(-2).masked_fill(~a[...,None],0)
            close(layer.messages(s,c,a,er,es,g)[0],msg)
            pre=layer.condition[0](torch.cat((s,msg,c,er.expand(2,12,-1,-1)),-1))
            gamma=layer.condition[2](gelu(pre+layer.calendar_D(g)[:,:,None])).tanh()
            hidden=layer.output(layer.w0(msg)+layer.right(layer.left(msg)*gamma)).masked_fill(~a[...,None],0)
            z=((1+gamma)*layer.left(msg-v.flatten(-2))).masked_fill(~a[...,None],0)
            readout=torch.einsum('bknd,pkd->bnp',z,layer.contrast.weight.reshape(p,12,8))
            ref=hidden,readout
            for t,r in zip(got,ref):close(t,r)
            self.assertFalse(got[0][~a].count_nonzero());self.assertFalse(got[1][:,3].count_nonzero())
            self.assertTrue(got[1][:,1].count_nonzero())
            cot=tuple(torch.randn_like(t)/100 for t in got)
            variables=dict(layer.named_parameters(),s=s,c=c)
            grads=[torch.autograd.grad(out,tuple(variables.values()),cot) for out in (got,ref)]
            for n,left,right in zip(variables,*grads):
                self.assertTrue(torch.isfinite(left).all() and left.count_nonzero(),n)
                close(left,right)
            with torch.no_grad():
                perm=torch.tensor([2,0,3,1])
                other=layer(s[:,:,perm],c[:,:,perm],a[:,:,perm],perm,cal)
                close(other[0],got[0][:,:,perm]);close(other[1],got[1][:,perm])
                for out,orig in zip(layer(s[:1],c[:1],a[:1],history_calendar=cal[:1]),got):close(out,orig[:1])
                for out in layer(s,c,a&False,history_calendar=cal):self.assertFalse(out.count_nonzero())
                layer.value.weight.zero_()
                if layer.value.bias is not None:layer.value.bias.fill_(.3)
                close(layer(s,c,a,history_calendar=cal)[1],torch.zeros_like(readout))

    def test_fixed_exchange_and_rank(self):
        from ch4.spatial_v11 import pair_read,phi
        q=torch.ones(1,4,2,16);key=q.clone();key[:,:,0].neg_()
        v=torch.zeros(1,12,2,4,16);a=torch.ones(1,12,2,dtype=torch.bool)
        changed=v.clone();changed[:,:,0]+=1;changed[:,:,1]-=1
        beta=torch.full((16,2),.5)
        self.assertTrue(torch.equal(beta@v.transpose(2,3),beta@changed.transpose(2,3)))
        self.assertGreater((pair_read(q,key,v,a)-pair_read(q,key,changed,a)).abs().max(),.5)
        angle=torch.arange(17)*2*torch.pi/17
        x=torch.zeros(17,16);x[:,0]=angle.cos();x[:,1]=angle.sin()
        kernel=(8*(phi(x)@phi(x).T)).softmax(-1)
        sv=torch.linalg.svdvals(kernel)
        print('17-gon FP32 minimum singular value',sv[-1].item())
        self.assertEqual(torch.linalg.matrix_rank(kernel).item(),17)
        zero=torch.zeros(16,requires_grad=True)
        close(torch.autograd.grad(phi(zero).sum(),zero)[0],torch.ones_like(zero))

    def test_receiver_scale_and_local_derivatives(self):
        torch.manual_seed(624)
        for domain,profile,channels,p,ds in PROFILES_CASES:
            net=Chapter4PairScaleModel(channels,p,2,domain=domain,state_profile=profile,features=sum(PROFILES[profile],[])).eval()
            with torch.no_grad():net.spatial.contrast.weight.normal_(0,.02)
            a=torch.ones(2,12,2,dtype=torch.bool)
            x=torch.randn(2,12,2,channels);x[0,:,0,0]*=1e-6;x[1,:,0,0]*=4
            cal=calendar(slots=net.spatial.slots)
            raw=[];normalized=[]
            net.spatial.contrast.register_forward_hook(lambda mod,args,out:raw.append(out))
            rev=net.temporal.model.revin_layer
            rev.register_forward_pre_hook(lambda mod,args:normalized.append(args[0]) if args[1]=='denorm' else None)
            args=dict(available=a,history_calendar=cal,return_diagnostics=True)
            for stage in range(2):
                if stage:
                    with torch.no_grad():net.spatial.output.weight.normal_(0,.03)
                net.receiver_scaled=False
                rng=torch.get_rng_state()
                y,d=net(x,**args)
                net.receiver_scaled=True;torch.set_rng_state(rng)
                yy,dd=net(x,**args)
                base=d['Ybase'];r=d['contrast']
                self.assertTrue(torch.equal(base,dd['Ybase']) and torch.equal(r,dd['contrast']))
                self.assertFalse(torch.equal(y,base))
                self.assertTrue(torch.equal(y,base+r))
                sigma=rev.stdev[:,:,0].reshape(2,1,2)
                self.assertFalse(sigma.requires_grad);self.assertLess(sigma[0,0,0],.004);self.assertGreater(sigma[1,0,0],1.)
                close(sigma,(x[...,0].var(1,unbiased=False,keepdim=True)+1e-5).sqrt())
                close(y-yy,(1-sigma)*r)
                mean=rev.mean[:,:,0].reshape(2,1,2)
                close(yy,(normalized[-1][:,:,0].reshape(2,2,p).transpose(1,2)+r)*sigma+mean)
                cot=torch.randn_like(y)
                close(torch.autograd.grad(y,raw[-2],cot)[0],cot.transpose(1,2))
                close(torch.autograd.grad(yy,raw[-1],cot)[0],(cot*sigma).transpose(1,2))

    def test_nonzero_uniform_payload_and_nonzero_disabled(self):
        torch.manual_seed(844)
        for domain,profile,channels,p,ds in PROFILES_CASES:
            net=Chapter4PairScaleModel(channels,p,3,domain=domain,state_profile=profile,features=sum(PROFILES[profile],[])).eval()
            layer=net.spatial
            with torch.no_grad():
                layer.contrast.weight.normal_(0,.02)
                layer.output.weight.normal_(0,.03)
            x=torch.randn(2,12,3,channels)
            flat=x.transpose(1,2).reshape(6,12,channels)
            native=copy.deepcopy(net.temporal)(flat)[:,:,0].reshape(2,3,p).transpose(1,2)
            with patch.object(layer,'forward',side_effect=AssertionError):
                self.assertTrue(torch.equal(net(x,spatial_disabled=True),native))
            a=torch.ones(2,12,3,dtype=torch.bool);a[:,2,2]=False;a[:,4]=False
            s=torch.randn(2,12,1,64).expand(-1,-1,3,-1)
            c=torch.randn(2,12,1,ds).expand(-1,-1,3,-1)
            cal=calendar(slots=layer.slots)
            own=layer.value(torch.cat((s[:,0],c[:,0]),-1))
            self.assertGreater(own.abs().sum(),1.)
            self.assertTrue(torch.equal(own[:,0],own[:,1]))
            with patch.object(layer.value,'forward',wraps=layer.value.forward) as value,patch.object(layer,'calendar_gamma',wraps=layer.calendar_gamma) as gamma:
                hidden,out=layer(s,c,a,history_calendar=cal)
                self.assertEqual((value.call_count,gamma.call_count),(12,1))
            close(out,torch.zeros_like(out))
            self.assertTrue(hidden.abs().sum()>0)

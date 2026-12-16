"""I14 CPU only. Synthetic tensors, real parameter keys and production dispatch."""
import copy
import os
import unittest
from pathlib import Path
from unittest.mock import patch

import torch
from torch.nn.functional import gelu
from ch4 import bd_spec_v14 as spec
from ch4.runtime_io import read, write_new
from ch4.model_v14 import HiddenPairSpatial
from ch4.optimization import optimizer_and_scheduler
from ch4.protocol import resolved_optimization
from ch4.worker import make_model, predict
from tests.test_ch4_bd_v3 import PROFILES_CASES
from tests.test_ch4_bd_v8 import calendar
from tests.test_ch4_bd_v11 import close, NEW_NAMES

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT.parent/'amd-execution-evidence/m7/M7-BD-hiddenpair-v14-implementation-r1'
OFF = {'E00': NEW_NAMES, 'E10': NEW_NAMES[-1:], 'E11': (), 'E01': NEW_NAMES[:-1]}
KEYS = dict(zip(('E10','E00','E11','E01'), spec.ALL_MODELS))


def small():
    for t in read(PACKAGE/'development-plan.json')['tasks']:
        if (t['domain'], t['H']) in [('UrbanEV',3),('AMS',1),('PEMS08',1)]:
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
        for name in ('output','calendar_B','calendar_D','context_query','contrast','gate'):
            if hasattr(m.spatial,name):
                getattr(m.spatial,name).weight.normal_(0,.02)


class I14(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        torch.set_num_threads(2)

    def same(self, a, b):
        for n,v in a.state_dict().items():
            self.assertTrue(torch.equal(v,b.state_dict()[n]),n)
        for n,v in a.named_buffers():
            self.assertTrue(torch.equal(v,dict(b.named_buffers())[n]),n)

    def test_01(self):
        rows=[]
        for t in read(PACKAGE/'development-plan.json')['tasks']:
            torch.manual_seed(2024)
            old=make_model(spec.pair.transform(t,spec.pair.REVISION),{})
            rng=torch.get_rng_state()
            for cell in KEYS:
                m=model(t,cell)
                self.assertTrue(torch.equal(rng,torch.get_rng_state()))
                self.assertEqual(list(old.state_dict()),list(m.state_dict()))
                self.assertEqual(list(dict(old.named_parameters())),list(dict(m.named_parameters())))
                self.same(old,m)
                params=dict(m.spatial.named_parameters())
                self.assertTrue(all(p.requires_grad for p in params.values()))
                off=sum(params[n].numel() for n in OFF[cell])
                self.assertEqual(off,(96*t['P'] if cell in ('E00','E10') else 0)+
                    (6144+4*(65+m.state_dim) if cell in ('E00','E01') else 0))
                total=sum(p.numel() for p in m.parameters())
                rows.append(dict(id=t['id'],cell=cell,logical_model=KEYS[cell],registered=total,
                                 inactive=off,enabled=total-off,disabled_keys=list(OFF[cell])))
        write_new(Path(os.environ['M7_CPU_EVIDENCE'])/'parameters.json',rows)
        for t in small():
            m=model(t,'E10').eval()
            b=batch(t)
            flat=b['x'].transpose(1,2).reshape(4,12,t['C'])
            temporal=copy.deepcopy(m.temporal)
            ref=temporal(flat)[:,:,t['target_idx']].reshape(2,2,t['P']).transpose(1,2)
            self.assertTrue(torch.equal(m(**b),ref))

    def test_02(self):
        torch.manual_seed(981)
        for domain,profile,channels,p,ds in PROFILES_CASES:
            layer=HiddenPairSpatial(4,ds,2024,slots=288 if ds==9 else 24,pred_len=p,no_pair=False,reference=False)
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
            got,mask=layer(s,c,a,history_calendar=cal)
            self.assertTrue(torch.equal(mask,a))
            x=torch.cat((s,c),-1)
            v=torch.stack([layer.value(x[:,k]) for k in range(12)],1).view(2,12,4,4,16)
            u=gelu(layer.history(torch.cat((s.masked_fill(~a[...,None],0),c,a.float()[...,None]),-1).transpose(1,2).flatten(2))+layer.calendar_B(g[:,-1:]))
            def project(mod,e):
                return mod(torch.cat((u,e.expand(2,-1,-1)),-1)).reshape(2,4,4,16).transpose(1,2)
            q,key=project(layer.pair_query,er),project(layer.pair_key,es)
            norm=lambda x:x/(1+x.square().sum(-1,keepdim=True)).sqrt()
            scores=8*(norm(q)@norm(key).transpose(2,3))
            ell=project(layer.query,er)
            src=project(layer.key,es).transpose(-1,-2)
            cq=layer.context_query(x).view(2,12,4,4,16)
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
            close(layer.messages(s,c,a,er,es,g)[0],msg)
            pre=layer.condition[0](torch.cat((s,msg,c,er.expand(2,12,-1,-1)),-1))
            gamma=layer.condition[2](gelu(pre+layer.calendar_D(g)[:,:,None])).tanh()
            hidden=layer.output(layer.w0(msg)+layer.right(layer.left(msg)*gamma)).masked_fill(~a[...,None],0)
            close(got,hidden)
            cot=torch.randn_like(got)/100
            variables=dict(layer.named_parameters(),s=s,c=c)
            grads=[torch.autograd.grad(out,tuple(variables.values()),cot,allow_unused=True) for out in (got,hidden)]
            for n,left,right in zip(variables,*grads):
                if n=='contrast.weight':
                    self.assertIsNone(left);self.assertIsNone(right)
                else:
                    self.assertTrue(torch.isfinite(left).all() and left.count_nonzero(),n)
                    close(left,right)
        for t in small():
            base=model(t,'E10').eval()
            excite(base)
            b=batch(t)
            pairs={}
            for cell in KEYS:
                m=model(t,cell).eval()
                m.load_state_dict(base.state_dict(),strict=True)
                b['x'].requires_grad_()
                y,d=m(**b,return_diagnostics=True)
                path=d.get('Ybase',y)
                self.assertTrue(d['delta_H'].count_nonzero())
                if 'contrast' in d:close(y,path+d['contrast'])
                v=dict(m.named_parameters(),x=b['x'])
                grad=torch.autograd.grad(path,tuple(v.values()),torch.ones_like(path)/100,allow_unused=True)
                pairs[cell]=(path,d,dict(zip(v,grad)))
            for i,j in [('E10','E11'),('E00','E01')]:
                l,r=pairs[i],pairs[j]
                close(l[0],r[0])
                for k in ('H_before_late','H_after','delta_H'):close(l[1][k],r[1][k])
                for k,val in l[2].items():
                    if val is None:self.assertIsNone(r[2][k],k)
                    else:close(val,r[2][k])

    def test_03(self):
        for t in small():
            m=model(t,'E10')
            excite(m)
            before=m.spatial.contrast.weight.detach().clone()
            opt,_=optimizer_and_scheduler(m,t['training'],2)
            order=[]
            native=m.temporal.model
            for layer,name in [(native.revin_layer,'revin'),(native.downsample_layers[0],'stem'),
                               (m.spatial,'hidden'),(native.head,'head'),(m.temporal.u,'U')]:
                layer.register_forward_pre_hook(lambda module,args,label=name:order.append(args[1] if label=='revin' else label))
            original=m.temporal._block
            def block(*args):
                order.append('block')
                return original(*args)
            with patch.object(m.temporal,'_block',side_effect=block),patch.object(m.spatial,'_readout',side_effect=AssertionError),patch.object(m.spatial.contrast,'forward',side_effect=AssertionError):
                m(**batch(t)).square().mean().backward()
            self.assertEqual(order,['norm','stem','block','hidden','head','U','denorm'])
            opt.step()
            for n,p in m.spatial.named_parameters():
                if n=='contrast.weight':
                    self.assertTrue(torch.equal(before,p));self.assertIsNone(p.grad);self.assertNotIn(p,opt.state)
                else:
                    self.assertIsNotNone(p.grad,n);self.assertIn(p,opt.state)

    def test_04(self):
        for t in small():
            m=model(t,'E10').eval()
            excite(m)
            b=batch(t)
            native=m.temporal.model
            idx=t['target_idx']
            inputs={}
            def tap(name):
                def hook(mod,args,out):
                    inputs[name]=(args[0].clone(),out.clone())
                return hook
            for n,mod in [('head',native.head),('U',m.temporal.u),('rev',native.revin_layer)]:
                mod.register_forward_hook(tap(n))
            y,d=m(**b,return_diagnostics=True)
            h=d['H_before_late'].clone()
            h[:,idx]+=d['delta_H'].permute(0,2,3,1).reshape(4,64,12)
            self.assertTrue(torch.equal(h,d['H_after']) and torch.equal(h,inputs['head'][0]))
            self.assertTrue(torch.equal(h[:,idx].flatten(1),inputs['U'][0]))
            raw=inputs['head'][1].transpose(1,2).clone()
            raw[:,:,idx]+=inputs['U'][1]
            self.assertTrue(torch.equal(raw,inputs['rev'][0]))
            rev=native.revin_layer
            self.assertFalse(rev.affine or rev.subtract_last)
            self.assertEqual(rev.eps,1e-5)
            close(inputs['rev'][1],raw*rev.stdev+rev.mean)
            self.assertTrue(torch.equal(y,inputs['rev'][1][:,:,idx].reshape(2,2,t['P']).transpose(1,2)))
            original=make_model(spec.pair.transform(t,spec.pair.REVISION),{})
            self.assertEqual(original.temporal.spec.value,m.temporal.spec.value)
            self.assertIs(type(original.temporal),type(m.temporal))

    def test_05(self):
        from ch4.spatial_v11 import packed_sum
        for t in small():
            m=model(t,'E10').eval()
            excite(m)
            b=batch(t);a=b['available']
            a[0]=False;a[:,1]=False
            b['x'][1,3,0]=0
            self.assertTrue(a[1,3,0] and not b['x'].is_contiguous())
            with patch('ch4.spatial_v11.packed_sum',wraps=packed_sum) as call:
                y,d=m(**b,return_diagnostics=True)
            self.assertEqual(call.call_count,1)
            kernel,value,mask=call.call_args.args
            self.assertEqual(kernel.shape,(2,4,2,2))
            self.assertEqual(value.shape,(2,12,2,4,16))
            self.assertTrue(torch.equal(a,mask))
            self.assertFalse(d['delta_H'][~a].count_nonzero())
            self.assertTrue(torch.isfinite(y).all())
            z=predict(m,dict(b,future_calendar=object(),y=object()),{}, {},'cpu',0)[0]
            self.assertTrue(torch.equal(y,z))
            for invalid in (None,torch.ones_like(b['history_calendar'])):
                with self.assertRaises(ValueError):m(**dict(b,history_calendar=invalid))

    def reference(self,cell):
        from contextlib import ExitStack
        for t in small():
            if t['domain']=='AMS':continue
            _,revision,_,_=spec.CONTROLS[cell]
            old_task=(spec.calendar if cell=='E00' else spec.pair).transform(t,revision)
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
                if train:y.square().mean().backward()
                return y,torch.get_rng_state()
            with ExitStack() as stack:
                for name in set(n.split('.')[0] for n in disabled):
                    stack.enter_context(patch.object(getattr(new.spatial,name),'forward',side_effect=AssertionError))
                if cell=='E00':
                    stack.enter_context(patch.object(new.spatial,'messages',side_effect=AssertionError))
                for step in range(4):
                    start=torch.get_rng_state()
                    oa.zero_grad(set_to_none=True);ob.zero_grad(set_to_none=True)
                    for train in (False,True):
                        y,rng=run(old,train);z,end=run(new,train)
                        self.assertTrue(torch.equal(y,z) and torch.equal(rng,end))
                        self.same(old,new)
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

    def test_06(self):self.reference('E00')
    def test_07(self):self.reference('E11')
    def test_08(self):self.reference('E01')

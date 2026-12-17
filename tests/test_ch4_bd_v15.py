"""Restricted synthetic cases. No model data or production weights."""
import os
from pathlib import Path
import unittest
from unittest.mock import patch
import torch
import torch.nn.functional as F
from ch4 import bd_spec_v15 as spec
from ch4.model_v15 import Chapter4MessageGateModel, GateMoments, observed_validation
from ch4.optimization import optimizer_and_scheduler
from ch4.runtime_io import read, write_new
from ch4.worker import make_model, predict, evaluate
from tests.test_ch4_bd_v11 import close
from tests.test_ch4_bd_v8 import calendar

E = Path(__file__).resolve().parents[2]/'amd-execution-evidence/m7/M7-BD-messagegate-v15-implementation-r1'
NEW = ('Q.', 'G.', 'C_D.', 'O.')
OLD = ('w0', 'left', 'right', 'condition', 'output', 'calendar_D', 'contrast')


def tasks():
    return read(E/'development-plan.json')['tasks']


def small():
    return [dict(t, N=2) for t in tasks() if not t['ablation'] and
            (t['domain'], t['H']) in [('UrbanEV', 3), ('AMS', 1), ('PEMS08', 1)]]


def build(t):
    torch.random.default_generator.manual_seed(2024)
    return make_model(t, {})


def batch(t):
    x = torch.randn(2, t['N'], 12, t['C']).transpose(1, 2)
    a = torch.ones(x.shape[:3], dtype=torch.bool)
    a[0, 2, -1] = False
    return dict(x=x, available=a, history_calendar=calendar(slots=288 if t['P']==12 else 24))


@torch.no_grad()
def excite(d):
    for layer in (d.G, d.O, d.C_D, d.calendar_B, d.context_query, d.gate):
        layer.weight.normal_(0, .04)


def record(name, rows):
    write_new(Path(os.environ['M7_CPU_EVIDENCE'])/name, rows)


class I15(unittest.TestCase):
    def setUp(self):
        torch.random.default_generator.manual_seed(2024)

    def exact(self, a, b):
        torch.testing.assert_close(a, b, atol=0, rtol=0)

    def test_parameters(self):
        rows = []
        initial = {}
        for task in tasks():
            ref = build(spec.previous.transform(task))
            rng = torch.get_rng_state()
            m = build(task)
            self.assertIsInstance(m, Chapter4MessageGateModel)
            self.assertEqual(m.mode, task['ablation'] or 'full')
            self.exact(torch.get_rng_state(), rng)
            prior = ref.state_dict()
            for k, v in m.state_dict().items():
                if not k.startswith(tuple('spatial.'+n for n in NEW)):
                    self.exact(v, prior[k])
            for collection in (m.spatial.named_modules(), m.spatial.named_parameters(),
                               m.spatial.state_dict().items()):
                self.assertFalse(any(n.split('.')[0] in OLD for n, _ in collection))
            self.assertEqual([n for n in ref.state_dict() if n not in m.state_dict()],
                             [n for n in prior if n.startswith(tuple('spatial.'+i+'.' for i in OLD))])
            common = {p.data_ptr() for p in ref.parameters()}
            self.assertTrue(common.isdisjoint(p.data_ptr() for p in m.parameters()))
            first = initial.setdefault(m.state_dim, m)
            if m is not first:
                self.assertTrue({p.data_ptr() for p in first.parameters()}.isdisjoint(p.data_ptr() for p in m.parameters()))
            params = dict(m.spatial.named_parameters())
            for n, p in params.items():
                if n.startswith(NEW):
                    self.exact(p, dict(first.spatial.named_parameters())[n])
            total = sum(p.numel() for p in m.parameters())
            count = sum(p.numel() for n,p in params.items() if n.startswith(NEW))
            self.assertEqual(count, {20:12000, 11:11712, 9:11648}[m.state_dim])
            self.assertEqual(sum(p.numel() for p in ref.parameters())-total, 4424 if task['P']==12 else 3368)
            # Trace the effective graph at two synthetic nodes. N only sizes the embeddings.
            reduced = dict(task, N=2)
            probe = build(reduced)
            predict(probe, batch(reduced), reduced, {}, 'cpu', 0)[0].sum().backward()
            self.assertEqual(list(dict(probe.named_parameters())), list(dict(m.named_parameters())))
            dead = [n for n,p in probe.named_parameters() if p.grad is None]
            off = [n for n in dead if n.startswith('spatial.')]
            self.assertEqual(set(off), {'spatial.'+n for n in params if n.startswith(NEW[:3])}
                             if m.mode=='static_gate' else set())
            inactive = sum(dict(m.named_parameters())[k].numel() for k in dead)
            rows.append(dict(id=task['id'], mode=m.mode, registered=total, D=count, graph_connected=total-inactive,
                             control_idle=count-4096 if off else 0, all_disconnected_keys=dead,
                             graph_check='two nodes, actual N registration and parameter counts'))
        record('parameters.json', rows)

    def test_temporal(self):
        self.assertEqual(len(small()), 3)
        for t in small():
            for name in spec.MODELS:
                m = build(spec.transform(t, name)).eval()
                temporal = build(dict(t, model='ModernTCN-UV-v10')).temporal.eval()
                b = batch(t)
                flat = b['x'].transpose(1,2).reshape(4,12,t['C'])
                idx = t['target_idx']
                ref = temporal(flat)[:,:,idx].reshape(2,2,t['P']).transpose(1,2)
                self.exact(m(**b), ref)
                excite(m.spatial)
                calls = []
                native = m.temporal.model
                handles = [native.revin_layer.register_forward_pre_hook(lambda _,a: calls.append(a[1])),
                           native.head.register_forward_pre_hook(lambda _,a: calls.append('head')),
                           m.temporal.u.register_forward_pre_hook(lambda _,a: calls.append(a[0].clone()))]
                try:
                    y, d = m(**b, return_diagnostics=True)
                finally:
                    for handle in handles:
                        handle.remove()
                self.assertEqual(calls[:2], ['norm','head'])
                self.assertEqual((len(calls),calls[-1]), (4,'denorm'))
                expected = d['H_before_late'].clone()
                self.assertGreater(d['delta_H'].abs().max().item(),0)
                expected[:,idx] += d['delta_H'].permute(0,2,3,1).reshape(4,64,12)
                self.exact(expected,d['H_after'])
                self.exact(calls[2],expected[:,idx].flatten(1))
                self.assertEqual(y.shape,(2,t['P'],2))

    def test_messages(self):
        for t in small():
            new = build(t).spatial
            old = build(spec.previous.transform(t)).spatial
            excite(new)
            with torch.no_grad():
                for n,p in old.named_parameters():
                    if n in dict(new.named_parameters()):
                        p.copy_(dict(new.named_parameters())[n])
            s = torch.randn(2,12,2,64,requires_grad=True)
            c = torch.randn(2,12,2,new.state_dim,requires_grad=True)
            a = torch.rand(2,12,2)>.25
            a[:,2] = False
            cal = calendar(slots=new.slots)
            g = new.calendar(cal,2)
            r, src = new.inputs(s,c,a,None)
            actual = new.messages(s,c,a,r,src,g)[0]
            expected = old.calendar_aggregate(s,c,a,old.calendar(cal,2))[0]
            close(actual,expected)
            names = [n for n,_ in new.named_parameters() if not n.startswith(NEW)]
            v = torch.randn_like(actual)
            def grads(m,y):
                return torch.autograd.grad(y,[s,c]+[dict(m.named_parameters())[n] for n in names],v)
            for x,y in zip(grads(new,actual),grads(old,expected),strict=True):
                close(x,y)
            close(new(s,c,a,history_calendar=cal)[0],new.response(s,expected,c,r,g,a))

    def check_gate(self, mode):
        for t in small():
            d = build(spec.transform(t,mode)).spatial
            excite(d)
            s,m,c,r,g = [torch.randn(*shape,requires_grad=True) for shape in
                         [(2,12,2,64),(2,12,2,64),(2,12,2,d.state_dim),(2,16),(2,12,16)]]
            a = torch.rand(2,12,2)>.2
            z = torch.cat([s,m,c,r.expand(2,12,2,16)],-1)
            pre = F.linear(z,d.Q.weight,d.Q.bias)+F.linear(g,d.C_D.weight)[:,:,None]
            logits = F.linear(F.gelu(pre),d.G.weight,d.G.bias)
            if mode.endswith('headwise'):
                gate = torch.cat([x.mean(-1,keepdim=True).sigmoid().expand_as(x)
                                  for x in logits.split(16,-1)],-1)
                self.assertFalse(torch.allclose(gate[...,0],gate[...,16]))
                self.assertFalse(torch.allclose(gate[...,0],logits[...,:16].sigmoid().mean(-1)))
                self.assertEqual(d.G.weight.shape,(64,32))
                self.assertEqual(d.G.weight.stride(),(32,1))
            else:
                gate = logits.sigmoid()
            self.assertTrue(((gate>=0)&(gate<=1)).all())
            close(d.gates(s,m,c,r,g),gate)
            ref = F.linear(gate*m,d.O.weight).masked_fill(~a[...,None],0)
            got = d.response(s,m,c,r,g,a)
            close(got,ref)
            args = dict(S=s,m=m,c=c,receiver=r,g=g)
            args.update({n:p for n,p in d.named_parameters() if n.startswith(NEW)})
            v = torch.randn_like(ref)
            for key,x,y in zip(args,torch.autograd.grad(got,list(args.values()),v),
                               torch.autograd.grad(ref,list(args.values()),v),strict=True):
                close(x,y)
                self.assertTrue(torch.isfinite(x).all() and x.abs().max()>0,key)

    def test_response(self):
        self.check_gate(spec.REVISION)

    def test_headwise(self):
        self.check_gate(spec.MODELS[2])

    def test_static(self):
        t = spec.transform(small()[0],spec.MODELS[1])
        m = build(t)
        d = m.spatial
        excite(d)
        frozen = {p:p.clone().detach() for k,p in d.named_parameters() if k.startswith(NEW[:3])}
        opt,sch = optimizer_and_scheduler(m,t['training'],t['steps_per_epoch'])
        fail = AssertionError('static called a gate module')
        with patch.object(d.Q,'forward',side_effect=fail), patch.object(d.G,'forward',side_effect=fail), \
             patch.object(d.C_D,'forward',side_effect=fail):
            for _ in range(3):
                opt.zero_grad(set_to_none=True)
                m(**batch(t)).square().mean().backward()
                torch.nn.utils.clip_grad_norm_(m.parameters(),5,error_if_nonfinite=True)
                opt.step()
                sch.step()
                for p,x in frozen.items():
                    self.assertIsNone(p.grad)
                    self.assertNotIn(p,opt.state)
                    self.exact(x,p)
                for layer in (d.calendar_B,d.receiver_embedding,d.O):
                    self.assertGreater(layer.weight.grad.abs().max().item(),0)
            msg = torch.randn(2,12,2,64)
            a = torch.ones(2,12,2,dtype=torch.bool)
            self.exact(d.response(None,msg,None,None,None,a),d.O(.5*msg))

    def test_boundaries(self):
        t = small()[0]
        with self.assertRaises(ValueError):
            build(dict(t,state_profile='unknown'))
        with self.assertRaises(ValueError):
            spec.transform(t,'unknown')
        with self.assertRaises(ValueError):
            Chapter4MessageGateModel(t['C'],1,2,domain=t['domain'],state_profile=t['state_profile'],
                                     features=t['features'],target_idx=t['target_idx'],mode='invalid')
        for n in (1,2):
            d = build(dict(t,N=n)).spatial
            excite(d)
            s = torch.randn(2,12,n,64)
            c = torch.randn(2,12,n,20)
            a = torch.ones(2,12,n,dtype=torch.bool)
            a[:,3] = False
            a[0,6,0] = False
            cal = calendar(slots=24)
            r,_ = d.inputs(s,c,a,None)
            zero = torch.zeros_like(s)
            self.exact(d.response(s,zero,c,r,d.calendar(cal,2),a),zero)
            self.exact(d(s,c,~torch.ones_like(a),history_calendar=cal)[0],zero)
            s[:,1]=0
            y,_ = d(s,c,a,history_calendar=cal)
            self.assertTrue(y[:,1].abs().max()>0)
            self.exact(y[~a],zero[~a])
            idx = torch.arange(n).flip(0)
            close(d(s[:,:,idx],c[:,:,idx],a[:,:,idx],idx,cal)[0],y[:,:,idx])
            s[0] += 1
            self.exact(d(s,c,a,history_calendar=cal)[0][1],y[1])
            for bad in ((1.,0.),(.01,1.),(0.,7.),(float('nan'),1.)):
                x = cal.clone()
                x[0,0] = torch.tensor(bad)
                with self.assertRaises(ValueError):
                    d(s,c,a,history_calendar=x)

    def test_optimizer(self):
        rows = []
        t = small()[0]
        m = build(t)
        opt,sch = optimizer_and_scheduler(m,t['training'],t['steps_per_epoch'])
        self.assertEqual(sch.total_steps,t['max_updates'])
        params = {n:p for n,p in m.spatial.named_parameters() if n.startswith(NEW)}
        for step in range(1,4):
            opt.zero_grad(set_to_none=True)
            y = m(**batch(t))
            (y-torch.randn_like(y)).square().mean().backward()
            before = {n:p.detach().clone() for n,p in params.items()}
            grads = {n:p.grad.abs().max().item() if p.grad is not None else None for n,p in params.items()}
            for k,start in [('O',1),('G',2),('C_D',3),('Q',3)]:
                self.assertEqual(grads[k+'.weight']>0,step>=start)
            norm = torch.nn.utils.clip_grad_norm_(m.parameters(),5,error_if_nonfinite=True)
            opt.step()
            sch.step()
            for p in params.values():
                self.assertEqual(opt.state[p]['step'].item(),step)
                self.assertTrue(torch.isfinite(p).all())
            rows.append(dict(step=step,gradient_max=grads,norm_before_clip=norm.item(),
                             changed={n:not torch.equal(p,before[n]) for n,p in params.items()},
                             adam_state=list(params),weight_decay=opt.param_groups[0]['weight_decay']))
        record('optimizer.json',rows)

    def test_observer(self):
        evidence = []
        for key in spec.MODELS:
            t = spec.transform(small()[0],key)
            m = build(t).eval()
            d = m.spatial
            excite(d)
            state = list(m.state_dict())
            bind = dict(task_id=t['id'],commit='synthetic',config_sha256='fixture')
            b = batch(t)
            b['y'] = torch.randn(2,1,2)
            b['mask'] = torch.ones_like(b['y'],dtype=torch.bool)
            b['origin'] = torch.tensor([0,1])
            class Loader(list):
                dataset = range(2)
            args = (m, Loader([b]),t,{'target_scale':[1.,1.]},'cpu',
                    Path(os.environ['M7_CPU_EVIDENCE'])/'fixture-access.jsonl',lambda:None)
            baseline = evaluate(*args,'test')
            self.assertNotIn('message_gate',baseline)
            self.assertIsNone(d.observer)
            rng = torch.get_rng_state()
            result = observed_validation(evaluate,*args,4,bind)
            self.exact(rng,torch.get_rng_state())
            row = result.pop('message_gate')
            self.assertEqual(result,baseline)
            self.assertEqual(row['valid_context_count'],int(b['available'].sum()))
            self.assertEqual((row['task_id'],row['epoch']), (t['id'],4))
            self.assertIsNone(d.observer)
            self.assertEqual(state,list(m.state_dict()))
            evidence.append(row)
            for head in row['heads']:
                if key.endswith('static_gate'):
                    self.assertEqual((head['mean'],head['variance']),(.5,0))
                else:
                    self.assertGreater(head['conditional_variance'],0)
                self.assertEqual(head['within_head_variance']>0,key==spec.REVISION)
            with self.assertRaises(ArithmeticError):
                observed_validation(lambda *_:1/0,*args,5,bind)
            self.assertIsNone(d.observer)
            def run(observe,train):
                m.train(train)
                torch.random.default_generator.manual_seed(455)
                m.zero_grad(set_to_none=True)
                d.observer = GateMoments() if observe else None
                try:
                    y = predict(m,b,t,{},'cpu',0)[0]
                    y.sum().backward()
                    if observe:
                        self.assertEqual(d.observer.count,0 if train else int(b['available'].sum()))
                    return [y.detach(),torch.get_rng_state()]+[p.grad for p in m.parameters() if p.grad is not None]
                finally:
                    d.observer = None
            for training in (True,False):
                for x,z in zip(run(False,training),run(True,training),strict=True):
                    self.exact(x,z)
        o = GateMoments()
        xs = []
        for scale in (0.,1e-6,.01):
            a = torch.rand(2,12,3)<.7 if scale else torch.zeros(2,12,3,dtype=torch.bool)
            h = (.5+scale*torch.randn(2,12,3,64)).requires_grad_()
            o.add(h,a)
            xs.append(h.detach()[a].double())
            if not scale:
                self.assertEqual(o.count,0)
                self.assertTrue(all(v is None for r in o.summary()['heads'] for k,v in r.items() if k!='head'))
                continue
            x = torch.cat(xs).view(-1,4,16)
            for i,row in enumerate(o.summary()['heads']):
                z=x[:,i]
                for k,v in dict(mean=z.mean(),variance=z.var(correction=0),
                                within_head_variance=z.var(1,correction=0).mean(),
                                conditional_variance=z.var(0,correction=0).mean()).items():
                    torch.testing.assert_close(row[k],v.item(),atol=1e-18,rtol=1e-8)
        self.assertTrue(all(v.numel()<=64 and v.grad_fn is None for v in vars(o).values()
                            if torch.is_tensor(v)))
        record('observer.json',evidence)

"""Small FP32 synthetic cases only. No checkpoint or dataset loader."""
import json
import os
from pathlib import Path
import unittest
from unittest.mock import patch
import torch
from torch.nn import functional as F
from ch4.model import ModernTCNUV, temporal_spec
from ch4.model_v13 import Chapter4ForecastTransportModel
from ch4.optimization import optimizer_and_scheduler
from ch4.spatial_v13 import ForecastTransport, aggregate, collect
from ch4.worker import make_model, predict

E = Path(__file__).resolve().parents[2]/'amd-execution-evidence/m7/M7-BD-forecasttransport-v13-implementation-r1'
MODES = ('full', 'history_transport', 'linear_response')


def close(a, b, label=''):
    torch.testing.assert_close(a, b, atol=1e-6, rtol=1e-5, msg=lambda s: label+' '+s)


def size(module):
    return sum(p.numel() for p in module.parameters())


def seed():
    torch.random.default_generator.manual_seed(2024)


def compare_vjp(actual, expected, named):
    close(actual, expected)
    cot = torch.randn_like(actual)/actual.numel()
    params = tuple(named.values())
    a = torch.autograd.grad(actual, params, cot)
    b = torch.autograd.grad(expected, params, cot)
    for name, x, y in zip(named, a, b):
        close(x, y, name)
        assert torch.isfinite(x).all() and x.abs().max() > 0, name


def inputs(p=12, n=4):
    return [torch.randn(2, n, 48, requires_grad=True), torch.randn(2, n, 48, requires_grad=True),
            torch.randn(2, p, n, requires_grad=True), torch.ones(2, n, dtype=torch.bool)]


def reference(layer, rx, sx, q, live):
    # No production aggregation or shape helpers. Explicit effective route matrix.
    b, p, n = q.shape
    def lin(name, x):
        mod = getattr(layer, name)
        return F.linear(x, mod.weight, mod.bias)
    def project(name, x):
        return lin(name, x).reshape(b, n, 4, 16).permute(0, 2, 1, 3)
    beta = project('collector', sx).transpose(2, 3).masked_fill(~live[:, None, None], -torch.inf).softmax(-1)
    keys = beta @ project('route_key', sx)
    query, key = project('pair_Q', rx), project('pair_K', sx)
    normalize = lambda x: x / torch.sqrt(1 + (x*x).sum(3, keepdim=True))
    scores = 8 * (normalize(query) @ normalize(key).transpose(2, 3))
    direct = scores.masked_fill(~live[:, None, None], -torch.inf).softmax(-1)
    gate = lin('pair_gate', rx).permute(0, 2, 1).unsqueeze(-1).sigmoid()
    results = []
    for i in range(p):
        qi = q[:, i, :, None].masked_fill(~live[..., None], 0.)
        u = torch.full_like(qi, 0 if p == 1 else -1 + 2*i/(p-1))
        xi = project('output_query', torch.cat([rx, qi, u], -1))
        alpha = (project('ell', rx) + xi @ keys.transpose(2, 3) * .25).softmax(-1)
        v = F.gelu(project('value', torch.cat([sx, qi], -1)))
        v = v.masked_fill(~live[:, None, :, None], 0.)
        m = (1-gate)*((alpha @ beta) @ v) + gate*(direct @ v)
        results.append(m.transpose(1, 2).reshape(b, n, 64))
    return torch.stack(results, 1)


class I13(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        torch.set_num_threads(2)
        cls.plan = json.loads((E/'development-plan.json').read_bytes())

    def setUp(self):
        seed()
        self.layer = ForecastTransport(4, 9, 2024, 288, 'full')

    def test_temporal(self):
        for idx in (0, 1, 2, 3, 12, 18, 19):
            t = dict(self.plan['tasks'][idx], N=4)
            seed()
            model = make_model(t, {}).eval()
            seed()
            original = ModernTCNUV(temporal_spec(t['C'], t['P'], t['target_idx'])).eval()
            self.assertEqual(list(original.state_dict()), list(model.temporal.state_dict()))
            for k, v in original.state_dict().items():
                self.assertTrue(torch.equal(v, model.temporal.state_dict()[k]), k)
            x = torch.randn(2, 12, 4, t['C'])
            a = torch.rand(2, 12, 4) > .3
            a[0, :, :] = False
            x[1, 0, 1] = 0
            a[1, 0, 1] = True
            cal = torch.zeros(2, 12, 2)
            calls, saved = [], {}
            def hook(name):
                def log(module, args, out):
                    calls.append(args[1] if name == 'revin' else name)
                    if name == 'head':
                        saved['h'] = args[0].clone()
                return log
            native = model.temporal.model
            for name, mod in [('revin', native.revin_layer), ('stem', native.downsample_layers[0]),
                              ('V', model.temporal.v), ('head', native.head), ('U', model.temporal.u)]:
                mod.register_forward_hook(hook(name))
            with patch.object(model.temporal, '_block', wraps=model.temporal._block) as block:
                y, d = model(x, available=a, history_calendar=cal, return_diagnostics=True)
                self.assertEqual(block.call_count, 1)
            self.assertEqual(calls, ['norm','stem','V','head','U','denorm'])
            self.assertTrue(torch.equal(saved['h'], d['encoded']))
            self.assertTrue(torch.equal(d['S'], saved['h'][:, t['target_idx']].reshape(2,4,64,12).permute(0,3,1,2)))
            ref = original(x.transpose(1,2).reshape(8,12,t['C']))[:, :, t['target_idx']]
            close(d['qT'], ref.reshape(2,4,t['P']).transpose(1,2))
            self.assertTrue(torch.equal(y, d['qT']))
            self.assertTrue(torch.equal(y, predict(model, dict(x=x, available=a, history_calendar=cal),t,{},'cpu',0)[0]))
            torch.nn.init.normal_(model.spatial.D_output.weight)
            z = model(x, available=a, history_calendar=cal)
            self.assertTrue(torch.equal(z[0], y[0]))
            self.assertFalse(torch.equal(z[1], y[1]))

    def test_registration(self):
        old = json.loads(Path(self.plan['parent_development_plan']['path']).read_bytes())
        rows = []
        for t, prior in zip(self.plan['tasks'],old['tasks'],strict=True):
            seed()
            original = ModernTCNUV(temporal_spec(t['C'],t['P'],t['target_idx']))
            rng = torch.get_rng_state()
            models = []
            for mode in MODES:
                seed()
                model = Chapter4ForecastTransportModel(t['C'],t['P'],t['N'],domain=t['domain'],
                    state_profile=t['state_profile'],features=t['features'],target_idx=t['target_idx'],mode=mode)
                self.assertTrue(torch.equal(rng,torch.get_rng_state()))
                params = list(model.named_parameters(remove_duplicate=False))
                self.assertEqual(len({v.data_ptr() for k,v in params}), len(params))
                models.append(model)
            seed()
            model = make_model(t,{})
            self.assertEqual(model.mode,t['ablation'] or 'full')
            for other in models:
                for k,v in model.state_dict().items():
                    self.assertTrue(torch.equal(v,other.state_dict()[k]),k)
            s = model.spatial
            d = sum(v.numel() for k,v in s.named_parameters() if k.startswith('D_'))
            b = 47516+384*s.state_dim+32*t['N']+8*s.slots
            self.assertEqual((size(s),d,size(model)),(b+3712,3712,size(original)+b+3712))
            for v in (s.calendar_B.weight,s.pair_gate.weight,s.pair_gate.bias,s.D_output.weight):
                self.assertFalse(v.any())
            prior_count = size(make_model(prior,{}))
            rows.append(dict(id=t['id'],temporal=size(original),B=b,D=d,total=size(model),
                             previous=prior_count,delta=size(model)-prior_count,
                             graph=size(model)-(size(s.D_condition) if s.mode=='linear_response' else 0)))
        with (Path(os.environ['M7_CPU_EVIDENCE'])/'parameters.json').open('x') as f:
            json.dump(rows,f,indent=2)

    def test_transport_vjp(self):
        l = self.layer
        torch.nn.init.normal_(l.pair_gate.weight, std=.1)
        for p in (1,12):
            rx,sx,q,live = inputs(p)
            live[1,2] = False
            with patch('torch.exp', wraps=torch.exp) as exp, patch('torch.cat', wraps=torch.cat) as cat:
                m,_,_ = l.transport(rx,sx,q,live)
                self.assertEqual(exp.call_count,1)
                self.assertEqual(exp.call_args.args[0].shape,(2,4,4,4))
                self.assertEqual(sum(tuple(x.args[0][0].shape)==(2,4,4,16*p) for x in cat.call_args_list),1)
            named = {k:v for k,v in l.named_parameters() if k.split('.')[0] in
                     ('value','output_query','ell','collector','route_key','pair_gate','pair_Q','pair_K')}
            compare_vjp(m,reference(l,rx,sx,q,live),dict(named,rx=rx,sx=sx,q=q))

        # Include the history encoder, identities, calendar and their input gradients.
        torch.nn.init.normal_(l.calendar_B.weight, std=.1)
        s = torch.randn(2,12,4,64,requires_grad=True)
        c = torch.randn(2,12,4,9,requires_grad=True)
        a = torch.rand(2,12,4)>.3
        a[:,0]=live
        a[1,:,2]=False
        cal = torch.zeros(2,12,2)
        diag = {}
        l(s,c,a,None,cal,q,diag)
        h = torch.cat([s.masked_fill(~a[...,None],0.), c, a.float()[...,None]],-1)
        g = torch.cat([l.tod_embedding.weight[0],l.dow_embedding.weight[0]])
        t = F.gelu(F.linear(h.permute(0,2,1,3).reshape(2,4,-1),l.history.weight,l.history.bias)
                   + F.linear(g,l.calendar_B.weight))
        r,x = [torch.cat((t,w.weight[None].expand(2,-1,-1)), -1)
               for w in (l.receiver_embedding,l.source_embedding)]
        named = {k:w for k,w in l.named_parameters() if not k.startswith('D_')}
        compare_vjp(diag['message'],reference(l,r,x,q,live),dict(named,S=s,c=c,q=q))

    def test_prediction_signal(self):
        l = self.layer
        rx,sx,q,a = inputs()
        fixed = torch.zeros_like(q,requires_grad=True)
        d,e = {},{}
        m,v,c = l.transport(rx,sx,fixed,a,d)
        self.assertGreater((d['alpha'][:,0]-d['alpha'][:,-1]).abs().max(),1e-7)
        changed = fixed.detach().clone()
        changed[:,0,0] = 4
        z,w,_ = l.transport(rx,sx,changed,a,e)
        self.assertFalse(torch.equal(d['alpha'][:,0,:,0],e['alpha'][:,0,:,0]))
        self.assertFalse(torch.equal(w[:,0,0],v[:,0,0]))
        self.assertFalse(torch.equal(m[:,0,1],z[:,0,1]))
        self.assertTrue(torch.equal(m[:,1:],z[:,1:]))
        grad = torch.autograd.grad(m[0,0,1].sum(), fixed)[0]
        self.assertGreater(grad[0,0,0].abs(),0)
        self.assertFalse(grad[1:].any())
        self.assertFalse(grad[:,1:].any())
        self.assertFalse(l.transport(*inputs(1))[2][...,-1].any())

    def test_validity(self):
        a = torch.tensor([[False]*4,[False,True,False,False]])
        beta = collect(torch.randn(2,4,16,4),a)
        self.assertTrue(torch.isfinite(beta).all())
        self.assertFalse(beta[0].any())
        self.assertTrue((beta[1,:,:,1]==1).all())
        v = torch.full((2,12,4,64),float('nan'))
        v[1,:,1] = torch.randn(12,64)
        alpha = torch.randn(2,12,4,4,16).softmax(-1)
        m,own = aggregate(v,a,beta,alpha,torch.rand(2,4,4,4),torch.rand(2,1,4,4,1))
        self.assertTrue(torch.isfinite(m).all() and torch.isfinite(own).all())
        self.assertFalse(m[0].any())
        close(m[1],own[1,:,1:2].expand_as(m[1]))
        for n in (1,4):
            rx,sx,q,live = inputs(12,n)
            l = ForecastTransport(n,9,2024,288,'full')
            torch.nn.init.normal_(l.D_output.weight,std=.1)
            z = l.transport(rx,sx[:,:1].expand_as(sx),q[:,:,:1].expand_as(q),live)
            close(l.respond(*z),torch.zeros_like(q))
        s,c = torch.randn(2,12,4,64),torch.randn(2,12,4,9)
        mask = torch.zeros(2,12,4,dtype=torch.bool)
        mask[0,2,1] = True
        s[0,2,1] = 0
        d = {}
        self.layer(s,c,mask,None,torch.zeros(2,12,2),torch.zeros(2,12,4),d)
        self.assertTrue((d['beta'][0,:,:,1]==1).all())

    def test_independence(self):
        l = self.layer
        torch.nn.init.normal_(l.D_output.weight,std=.1)
        s,c = torch.randn(2,12,4,64),torch.randn(2,12,4,9)
        a,q = torch.rand(2,12,4)>.4,torch.randn(2,12,4)
        cal = torch.zeros(2,12,2)
        perm = torch.tensor([2,0,3,1])
        z = l(s,c,a,None,cal,q)
        close(z[:,:,perm],l(s[:,:,perm],c[:,:,perm],a[:,:,perm],perm,cal,q[:,:,perm]))
        close(z[:1],l(s[:1],c[:1],a[:1],None,cal[:1],q[:1]))
        with self.assertRaises(ValueError):
            l(s,c,a,torch.zeros_like(perm),cal,q)

    def test_response_vjp(self):
        l = self.layer
        torch.nn.init.normal_(l.D_output.weight,std=.1)
        for p in (1,12):
            m,v,c = [torch.randn(2,p,4,n,requires_grad=True) for n in (64,64,50)]
            z = l.respond(m,v,c)
            r = c @ l.D_condition.weight.T + l.D_condition.bias
            a,b = [F.gelu(r+x@l.D_message.weight.T) for x in (m,v)]
            ref = ((a-b)*l.D_output.weight).sum(-1)
            named = {k:w for k,w in l.named_parameters() if k.startswith('D_')}
            compare_vjp(z,ref,dict(named,m=m,v=v,c=c))
            self.assertFalse(l.respond(m,m,c).any())
            self.assertFalse(torch.equal(z,l.respond(m,v,torch.zeros_like(c))))

    def test_history_control(self):
        l = ForecastTransport(4,9,2024,288,'history_transport')
        torch.nn.init.normal_(l.D_output.weight,std=.1)
        rx,sx,q,a = inputs()
        d = {}
        m,v,c = l.transport(rx,sx,q,a,d)
        for x in (m,v,d['alpha']):
            close(x,x[:,:1].expand_as(x))
        self.assertTrue(torch.equal(m,l.transport(rx,sx,q+1,a)[0]))
        self.assertTrue(torch.equal(q,c[...,-2]))
        self.assertTrue(torch.equal(c[:,0,:,-1],-torch.ones_like(q[:,0])))
        opt,sch = optimizer_and_scheduler(l,self.plan['tasks'][0]['training'],5)
        l.respond(m,v,c).square().mean().backward()
        self.assertTrue(q.grad.any())
        opt.step()
        sch.step()
        for w,n in [(l.value.weight,1),(l.output_query.weight,2)]:
            self.assertFalse(w.grad[:,-n:].any())
            self.assertTrue(w.grad[:,:-n].any())
            self.assertIn(w,opt.state)

    def test_linear_control(self):
        l = ForecastTransport(4,9,2024,288,'linear_response')
        opt,sch = optimizer_and_scheduler(l,self.plan['tasks'][0]['training'],5)
        with patch.object(l.D_condition,'forward',side_effect=AssertionError):
            for i in range(3):
                opt.zero_grad(set_to_none=True)
                m,v,c = l.transport(*inputs())
                z = l.respond(m,v,c)
                self.assertTrue(torch.equal(z,l.D_output(l.D_message(m-v)).squeeze(-1)))
                (z-1).square().mean().backward()
                torch.nn.utils.clip_grad_norm_(l.parameters(),5,error_if_nonfinite=True)
                opt.step()
                sch.step()
        for k,w in l.named_parameters():
            if k.startswith('D_condition'):
                self.assertIsNone(w.grad)
                self.assertNotIn(w,opt.state)
            elif not k.startswith(('history','receiver_embedding','source_embedding','calendar','tod','dow')):
                self.assertIn(w,opt.state)

    def test_gradient_start(self):
        for idx in (0,19,20,21):
            t = dict(self.plan['tasks'][idx],N=4)
            model = make_model(t,{})
            opt,sch = optimizer_and_scheduler(model,t['training'],5)
            # Determine the native connectivity by an independent same-shape temporal graph.
            original = ModernTCNUV(temporal_spec(t['C'],t['P'],t['target_idx']))
            original.load_state_dict(model.temporal.state_dict())
            saved = torch.get_rng_state()
            original(torch.randn(8,12,t['C']))[..., t['target_idx']].sum().backward()
            torch.set_rng_state(saved)
            native = dict(original.named_parameters())
            for step in range(2):
                opt.zero_grad(set_to_none=True)
                x = torch.randn(2,12,4,t['C'])
                y = model(x,available=torch.ones(2,12,4,dtype=torch.bool),history_calendar=torch.zeros(2,12,2))
                (y-torch.randn_like(y)).square().mean().backward()
                for k,w in model.named_parameters():
                    if k.startswith('temporal.'):
                        expected = native[k[len('temporal.'):]].grad
                        self.assertEqual(w.grad is None, expected is None, k)
                        if expected is None:
                            self.assertNotIn(w,opt.state)
                            continue
                    if model.mode=='linear_response' and k.startswith('spatial.D_condition'):
                        self.assertIsNone(w.grad)
                        self.assertNotIn(w,opt.state)
                        continue
                    self.assertIsNotNone(w.grad,k)
                    self.assertTrue(torch.isfinite(w.grad).all(),k)
                    if k.startswith('spatial.') and not step:
                        self.assertEqual(bool(w.grad.any()),k=='spatial.D_output.weight',k)
                if step:
                    for name in ('history','pair_Q','value','D_message','output_query'):
                        self.assertTrue(getattr(model.spatial,name).weight.grad.any(),name)
                torch.nn.utils.clip_grad_norm_(model.parameters(),5,error_if_nonfinite=True)
                opt.step()
                sch.step()

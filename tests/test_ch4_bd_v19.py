"""I19 CPU only. Synthetic tensors, real parameter keys and production dispatch."""
import copy
import os
import unittest
from pathlib import Path
from unittest.mock import patch

import torch
from torch.nn.functional import gelu
from ch4 import bd_spec_v19 as spec
from ch4.runtime_io import read, write_new
from ch4.worker import evaluate
from torch.nn import functional as F
import math
from ch4.optimization import optimizer_and_scheduler
from ch4.protocol import resolved_optimization
from ch4.worker import make_model, predict
from tests.test_ch4_bd_v8 import calendar
from tests.test_ch4_bd_v11 import close

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT.parent/'amd-execution-evidence/m7/M7-BD-basisview-v19-implementation-r1'
FRESH=('full','no_B','no_D')
KEYS=dict(zip(FRESH,spec.ALL_MODELS,strict=True))
OUT=Path(os.environ['M7_CPU_EVIDENCE'])
def small():
    for t in read(PACKAGE/'development-plan.json')['tasks']:
        if t['model']==spec.REVISION and (t['domain'], t['H']) in [('UrbanEV',3),('AMS',1),('PEMS08',1)]:
            yield dict(t, N=17)


def model(t, cell):
    torch.manual_seed(2024)
    return make_model(spec.transform(t, KEYS[cell]), {})


def batch(t):
    x = torch.randn(2,17,12,t['C']).transpose(1,2)
    a = torch.ones(2,12,17,dtype=torch.bool)
    a[0,2,1] = False
    return dict(x=x, available=a, history_calendar=calendar(slots=288 if t['P']==12 else 24))



from ch4.spatial_v19 import BasisView, frame
from ch4.model_v19 import Totals, keep_best_nodes, observed_validation
from ch4.imports import sha

def excite(layer):
    with torch.no_grad():
        layer.output.weight.normal_(0, .04)
        if hasattr(layer, 'D'):
            layer.D.last.weight.normal_(0, .08)
            layer.D.last.bias.normal_(0, .03)
            for branch in (layer.D.transport, layer.D.local, layer.D.difference):
                branch.bias.normal_(0, .02)


def toy(mode='full', n=17):
    net = BasisView(n, 9, 288, mode)
    excite(net)
    s, c = [(torch.randn(2,12,n,d)*.3).requires_grad_() for d in (64,9)]
    a = torch.rand(2,12,n)>.2
    a[:,0] = False
    a[:,1] = False
    a[:,1,0] = True
    a[:,2] = False
    a[:,2,:2] = True
    return net, (s,c,a,torch.arange(n),calendar())


def orth(x):
    q,r = torch.linalg.qr(x, mode='reduced')
    return q * (1 - 2*(r.diag().detach()<0).to(q.dtype))


def linear(m,x):
    return F.linear(x,m.weight,m.bias)


def query(b,s,c,a,cal,slots):
    idx = (cal[...,0]*slots).round().long()
    day = cal[...,1].long()
    den = a.sum(-1,keepdim=True).clamp_min(1)
    w = a.unsqueeze(-2).to(s.dtype)
    avg = (w@s).squeeze(-2)/den
    var = (w@(s-avg.unsqueeze(2)).square()).squeeze(-2)/den
    std = torch.where(a.any(-1,keepdim=True),torch.sqrt(var+1e-6),0.)
    g = torch.cat((avg,std,(w@c).squeeze(-2)/den,a.sum(-1,keepdim=True)/a.size(2),
                   b.tod.weight[idx], b.dow.weight[day]),-1)
    q = gelu(linear(b.query,g))
    modes = torch.tanh(b.sigma)
    k = linear(b.key,modes)
    alpha = torch.softmax(F.linear(q,k)*.25,dim=-1)
    return q,k,alpha,torch.einsum('bkm,mr->bkr',alpha,modes)


def matrix(b,gain,a,ids):
    v = a.to(gain.dtype)
    common = v.unsqueeze(-1)*v.unsqueeze(-2)/v.sum(-1).clamp_min(1)[...,None,None]
    center = torch.diag_embed(v)-common
    p,q = orth(b.theta_p)[ids],orth(b.theta_q)[ids]
    return common + (center @ p @ torch.diag_embed(gain)) @ (q.T @ center)


def consume(d,z,m,c,a,cal):
    t = 2*math.pi*(cal[...,0]*d.slots).round()/d.slots
    w = 2*math.pi*cal[...,1]/7
    cond = torch.stack((a.float().mean(-1),t.sin(),t.cos(),w.sin(),w.cos()),-1)
    gate = torch.cat((z,m,c,cond[:,:,None].repeat(1,1,z.size(2),1)),dim=-1)
    beta = linear(d.last,gelu(linear(d.first,gate))).softmax(dim=-1)
    features = [gelu(linear(op,x)).masked_fill(~a[...,None],0.)
                for op,x in zip((d.transport,d.difference,d.local),(m,z-m,z))]
    u = [beta[...,j:j+1]*v for j,v in enumerate(features)]
    return sum(u),beta,features,u


def dense(layer,data):
    s,c,a,ids,cal = data
    s,c = (v.masked_fill(~a[...,None],0.) for v in (s,c))
    z = linear(layer.value,torch.cat((s,c),dim=-1))
    if layer.mode=='no_B':
        w = a.float()
        m = ((w[...,None]*w.unsqueeze(-2)) / w.sum(-1).clamp_min(1)[...,None,None]) @ z
    else:
        gain = query(layer.B,s,c,a,cal,layer.slots)[-1]
        m = matrix(layer.B,gain,a,ids) @ z
    r = m if layer.mode=='no_D' else consume(layer.D,z,m,c,a,cal)[0]
    return linear(layer.output,r).masked_fill(~a[...,None],0.)


class I19(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        torch.set_num_threads(2)

    def setUp(self):
        torch.manual_seed(921)

    def test_01(self):
        rows=[]
        plan=read(PACKAGE/'development-plan.json')
        for t,row in zip(plan['tasks'],read(PACKAGE/'resource-assessment.json')['rows'],strict=True):
            mode=t['ablation'] or 'full'
            torch.manual_seed(2024)
            rng=torch.get_rng_state()
            from ch4 import spatial_v19
            with patch.object(spatial_v19,'private',wraps=spatial_v19.private) as priv:
                layer=BasisView(t['N'],{3:9,4:11,11:20}[t['C']],288 if t['P']==12 else 24,mode)
                self.assertEqual([a.args[0] for a in priv.call_args_list],
                    [39070]+([39081] if mode!='no_B' else [])+([39082] if mode!='no_D' else []))
            self.assertTrue(torch.equal(rng,torch.get_rng_state()))
            from ch4.spatial_v18 import RoutedCenter
            old=RoutedCenter(t['N'],layer.d,layer.slots,'no_D')
            self.same(layer.value,old.value)
            self.same(layer.output,old.output)
            if mode!='no_D':
                self.assertTrue((layer.D.last.weight==0).all())
                self.assertTrue((layer.D.last.bias==0).all())
            m=model(t,mode)
            end=torch.get_rng_state()
            ref=model(t,'full')
            self.assertTrue(torch.equal(end,torch.get_rng_state()))
            self.assertEqual(m.mode,mode)
            for key,p in m.state_dict().items():
                self.assertTrue(torch.equal(p,ref.state_dict()[key]),key)
            for key,p in layer.state_dict().items():
                self.assertTrue(torch.equal(p,m.spatial.state_dict()[key]),key)
            counts={k:0 for k in ('time','B','D','shared')}
            params=dict(m.named_parameters())
            for key,p in params.items():
                k=key.split('.')[1]
                counts['time' if key.startswith('temporal.') else k if k in ('B','D') else 'shared']+=p.numel()
            self.assertEqual((t['domain'],t['H'],mode,counts),(row['domain'],row['H'],row['mode'],row['counts']))
            tiny=dict(t,N=17)
            toy_net=model(tiny,mode)
            toy_net(**batch(tiny)).square().mean().backward()
            off={k for k,p in toy_net.named_parameters() if p.grad is None}
            independent=copy.deepcopy(m.temporal)
            independent(torch.randn(4,12,t['C'])).square().mean().backward()
            self.assertEqual(off,{'temporal.'+k for k,p in independent.named_parameters() if p.grad is None})
            idle=sum(params[k].numel() for k in off)
            import hashlib
            digests={k:hashlib.sha256(p.detach().numpy().tobytes()).hexdigest() for k,p in params.items()}
            rows.append(dict(initial_sha256=digests,id=t['id'],mode=mode,registered=sum(counts.values()),counts=counts,
                             off=sorted(off),inactive=idle,connected=sum(counts.values())-idle))
        self.assertEqual(len(rows),22)
        write_new(OUT/'parameters.json',rows)

    def test_02(self):
        binding=read(PACKAGE/'development-plan.json')['source_binding']
        for rel in ('moderntcn_dev_v10/model.py','moderntcn_dev_v9/model.py','moderntcn_dev_v3/modules.py'):
            self.assertEqual(sha(ROOT/rel),binding[str(ROOT/rel)])
            self.assertEqual(sha(ROOT/rel),sha(ROOT.parent/'CH4-v10-BD-v18'/rel))
        for t in small():
            for mode in FRESH if t['domain']!='AMS' else ['full']:
                for train in [True,False]:
                    self.time_check(t,mode,train)

    def compare(self,m,ref,y,z,inputs):
        close(y,z)
        cot=torch.randn_like(y)/100
        def grads(net,out):
            items=dict(net.named_parameters(),**inputs)
            return dict(zip(items,torch.autograd.grad(out,tuple(items.values()),cot,allow_unused=True)))
        left,right=grads(m,y),grads(ref,z)
        self.assertEqual(set(left),set(right))
        for name,v in left.items():
            with self.subTest(parameter=name):
                if v is None:self.assertIsNone(right[name])
                else:close(v,right[name])
        return left


    def test_03(self):
        for n in (17,33):
            layer,data = toy(n=n)
            b = layer.B.double()
            for raw in (b.theta_p,b.theta_q):
                v,r = frame(raw)
                close(v,orth(raw))
                self.assertTrue((torch.diagonal(v.T@raw)>=0).all())
                close(v.T@v,torch.eye(16,dtype=v.dtype))
            s,c,a,ids,cal = data
            s,c = [x.double().masked_fill(~a[...,None],0) for x in (s,c)]
            z = torch.randn_like(s).masked_fill(~a[...,None],0)
            count = a.sum(2,keepdim=True).double()
            den = count.clamp_min(1)
            g = query(b,s,c,a,cal,288)[-1]
            mat = matrix(b,g,a,ids)
            close(mat@a.double().unsqueeze(-1),a.double().unsqueeze(-1))
            close(mat.sum(-2),a.double())
            close(torch.linalg.matrix_norm(mat,2),a.any(-1).double())
            self.assertTrue((torch.linalg.matrix_rank(mat)<=count.squeeze(-1).clamp_max(17)).all())
            m = b(z,s,c,a,ids,((cal[...,0]*288).round().long(),cal[...,1].long()),
                  count,den,count/n,None)
            close(m,mat@z)
            close(m.sum(2),z.sum(2))
            self.assertTrue(torch.equal(m[:,0],torch.zeros_like(m[:,0])))
            close(m[:,1],z[:,1])
        with self.assertRaises(ValueError):
            BasisView(15,9,288,'full')

    def test_04(self):
        layer,(s,c,a,ids,cal) = toy()
        b = layer.B
        ref = copy.deepcopy(b)
        n = a.sum(2,keepdim=True).float()
        clock = ((cal[...,0]*288).round().long(),cal[...,1].long())
        raw = dict(s=s,c=c)
        s,c = s.masked_fill(~a[...,None],0.),c.masked_fill(~a[...,None],0.)
        actual = b.conditions(s,c,a,n.clamp_min(1),n/17,clock)
        expected = query(ref,raw["s"],raw["c"],a,cal,288)
        self.assertEqual([tuple(v.shape) for v in actual],[(2,12,16),(5,16),(2,12,5),(2,12,16)])
        for x,y in zip(actual,expected):close(x,y)
        self.assertTrue((actual[-1].abs()<=1).all() and b.sigma.min()<0<b.sigma.max())
        flat = lambda xs: torch.cat([x.flatten() for x in xs])
        grads = self.compare(b,ref,flat(actual),flat(expected),raw)
        for key in raw:
            self.assertTrue((grads[key][~a]==0).all())
            self.assertGreater(grads[key][a].norm(),0)

    def test_05(self):
        for n in (17,33):
            layer,(s,c,a,ids,cal) = toy(n=n)
            b = layer.B
            ref = copy.deepcopy(b)
            raw = dict(s=s,c=c,z=torch.randn_like(s,requires_grad=True))
            z = raw['z'].masked_fill(~a[...,None],0.)
            s,c = (torch.where(a[...,None],v,0.) for v in (s,c))
            count = a.sum(2,keepdim=True).float()
            clock = ((cal[...,0]*288).round().long(),cal[...,1].long())
            m = b(z,s,c,a,ids,clock,count,count.clamp_min(1),count/n,None)
            alt = matrix(ref,query(ref,raw["s"],raw["c"],a,cal,288)[-1],a,ids)@raw["z"]
            grads = self.compare(b,ref,m,alt,raw)
            for key in raw:
                self.assertTrue((grads[key][~a]==0).all())
                self.assertGreater(grads[key][a].norm(),0)
            for k,v in grads.items():
                self.assertGreater(v.norm(),0,k)

    def test_06(self):
        l,(z,c,a,ids,cal) = toy()
        d = l.D
        m = torch.randn_like(z).requires_grad_()
        ref = copy.deepcopy(d)
        clock = ((cal[...,0]*288).round().long(),cal[...,1].long())
        r = d(z,m,c,a,a.float().mean(-1,keepdim=True),clock,None)
        alt,gate,_,_ = consume(ref,z,m,c,a,cal)
        self.assertGreater(gate.std(),0)
        self.assertEqual(d.first.in_features,142)
        self.assertEqual(len({id(x.weight) for x in (d.transport,d.difference,d.local)}),3)
        grads = self.compare(d,ref,r,alt,dict(z=z,m=m,c=c))
        self.assertTrue(all(g is not None and g.norm()>0 for g in grads.values()))

    def test_07(self):
        for t in small():
            m = model(t,'full').eval()
            excite(m.spatial)
            ref = copy.deepcopy(m)
            data = batch(t)
            data['x'].requires_grad_()
            pred,info = m(**data,return_diagnostics=True)
            alt,delta = self.oracle(ref,data)
            close(info['delta'],delta)
            self.assertGreater(delta.norm(),0)
            self.assertTrue(torch.equal(info['encoded'][:,1:],info['joined'][:,1:]))
            self.assertNotEqual(info['encoded'].data_ptr(),info['joined'].data_ptr())
            self.compare(m,ref,pred,alt,dict(raw=data['x']))

    def test_08(self):
        for mode in FRESH:
            l,(s,c,a,ids,cal) = toy(mode)
            clean = l(s,c,a,ids,cal)
            for v in (s,c):
                with torch.no_grad():
                    v[~a]=float('nan')
                    v[:,0]=float('inf')
            y = l(s,c,a,ids,cal)
            self.assertTrue(torch.equal(y,clean))
            self.assertTrue((y[~a]==0).all())
            y.square().sum().backward()
            for p in [s,c,*l.parameters()]:
                self.assertTrue(torch.isfinite(p.grad).all())
            for x in (s,c):self.assertTrue((x.grad[~a]==0).all())

    def test_09(self):
        for mode in FRESH:
            l,data = toy(mode,33)
            s,c,a,ids,cal=data
            idx = torch.randperm(33)
            class Capture:
                def basis(self,count,rho,alpha,gain,*rest):
                    self.alpha,self.gain=alpha,gain
                def views(self,mask,beta,*rest):
                    self.beta=beta
            both,single=Capture(),Capture()
            y = l(*data,observer=both)
            l(s[:1],c[:1],a[:1],ids,cal[:1],observer=single)
            for key in vars(both):
                close(getattr(both,key)[:1],getattr(single,key))
            close(l(s[:,:,idx],c[:,:,idx],a[:,:,idx],idx,cal), y[:,:,idx])
            for i in range(2):
                close(l(s[i:i+1],c[i:i+1],a[i:i+1],ids,cal[i:i+1]), y[i:i+1])
            with self.assertRaises(ValueError):l(s,c,a,ids*0,cal)
            for col,value in [(0,1.),(0,.001),(1,.5),(1,7)]:
                bad = cal.clone()
                bad[0,1,col] = value
                with self.assertRaises(ValueError):l(s,c,a,ids,bad)
            for t in small():
                if t['domain']=='AMS' and mode!='full':continue
                m = model(t,mode).eval()
                excite(m.spatial)
                data = batch(t)
                pred = m(**data)
                self.assertEqual(pred.shape,(2,t['P'],17))
                close(pred[:1],m(**{k:v[:1] for k,v in data.items()}))

    def deletion(self,mode):
        l,data = toy(mode)
        self.assertFalse(hasattr(l,mode[-1]))
        active = 'D' if mode=='no_B' else 'B'
        ref = copy.deepcopy(l)
        with patch.object(torch.linalg,'qr',wraps=torch.linalg.qr) as qr:
            y = l(*data)
            self.assertEqual(qr.call_count,0 if mode=='no_B' else 2)
        grads = self.compare(l,ref,y,dense(ref,data),dict(s=data[0],c=data[1]))
        self.assertTrue(all(x.norm()>0 for k,x in grads.items() if k.startswith(active+'.')))
        self.assertFalse(any(k.startswith(mode[-1]+'.') for k in grads))
        self.assertGreater(y.norm(),0)

    def test_10(self):
        self.deletion('no_B')

    def test_11(self):
        self.deletion('no_D')

    def test_12(self):
        log=[]
        for t in small():
            if t['domain']=='AMS':continue
            for mode in FRESH:
                m=model(t,mode)
                data=batch(t)
                opt,sch=optimizer_and_scheduler(m,t['training'],2)
                self.assertEqual(sch.total_steps,t['training']['max_epochs']*2)
                self.assertEqual(opt.param_groups[0]['weight_decay'],1e-4 if t['P']==12 else 1e-5)
                for step in range(4):
                    opt.zero_grad(set_to_none=True)
                    loss=(m(**data)-1).square().mean()
                    loss.backward()
                    params=dict(m.named_parameters())
                    before={k:p.detach().clone() for k,p in params.items()}
                    grad={k:None if p.grad is None else float(p.grad.norm()) for k,p in params.items()}
                    norm=torch.nn.utils.clip_grad_norm_(m.parameters(),5,error_if_nonfinite=True)
                    lr=sch.get_last_lr()
                    opt.step()
                    sch.step()
                    self.assertEqual(sch.last_epoch,step+1)
                    self.assertTrue(torch.isfinite(loss))
                    for k,p in params.items():
                        self.assertTrue(torch.isfinite(p).all())
                        self.assertEqual(p in opt.state,grad[k] is not None)
                        if k.startswith('spatial.'):
                            self.assertFalse(mode!='full' and k.startswith('spatial.'+mode[-1]+'.'))
                            self.assertIsNotNone(grad[k])
                            if step==0 and not k.startswith('spatial.output'):self.assertEqual(grad[k],0)
                            if step==1 and k.startswith('spatial.D.') and 'first' in k:self.assertEqual(grad[k],0)
                        if p in opt.state:
                            for a in opt.state[p].values():self.assertTrue(torch.isfinite(a).all())
                    for k,start in [('output',0),('value',1),('B.query',1),('D.transport',1),('D.first',2),('D.last',1)]:
                        key='spatial.'+k+'.weight'
                        if key in params and step>=start:self.assertGreater(grad[key],0,key)
                    log.append(dict(mode=mode,domain=t['domain'],step=step+1,loss=float(loss),before_clip=float(norm),
                        lr=lr,decay=opt.param_groups[0]['weight_decay'],gradient_norm=grad,adam=[k for k,p in params.items() if p in opt.state],
                        change={k:float((p.detach()-before[k]).norm()) for k,p in params.items()}))
        write_new(OUT/'startup.json',log)

    def test_13(self):
        import tempfile
        class Loader(list):
            dataset=range(4)
        for t in small():
            if t['domain']=='AMS':continue
            for mode in FRESH:
                m=model(t,mode).eval()
                excite(m.spatial)
                b=batch(t)
                b['available'][:,4]=False
                b['available'][1,:,1]=False
                obs=Totals(mode)
                m.observer=obs
                rng=torch.get_rng_state()
                pred,d=m(**b,return_diagnostics=True)
                end=torch.get_rng_state()
                pred.sum().backward()
                grads={k:p.grad.clone() for k,p in m.named_parameters() if p.grad is not None}
                m.zero_grad(set_to_none=True)
                m.observer=None
                torch.set_rng_state(rng)
                y=m(**b)
                self.assertTrue(torch.equal(pred,y) and torch.equal(end,torch.get_rng_state()))
                y.sum().backward()
                for k,p in m.named_parameters():
                    if k in grads:self.assertTrue(torch.equal(p.grad,grads[k]),k)
                b.update(y=torch.randn_like(y),mask=torch.ones_like(y,dtype=torch.bool),origin=torch.arange(2))
                b['mask'][0,:,1]=False
                obs.outputs(pred,b['y'],b['mask'])
                stats,nodes=obs.summary()
                err=pred.double()-b['y'].double()
                for i,row in enumerate(nodes):
                    e=err[:,:,i][b['mask'][:,:,i]]
                    self.assertEqual(row['count'],e.numel())
                    self.assertAlmostEqual(row['sum_abs_error'],float(e.abs().sum()),12)
                    self.assertAlmostEqual(row['sum_squared_error'],float(e.square().sum()),12)
                mask=b['available']
                def get(k):return d[k][:,t['target_idx']].reshape(2,17,64,12).permute(0,3,1,2)
                s,j=get('encoded'),get('joined')
                self.assertTrue(torch.equal(s+d['delta'],j))
                for k,row in enumerate(stats['hidden']):
                    a=mask.clone()
                    if k<12:a[:,torch.arange(12)!=k]=False
                    u,v,w=s[a].double(),d['delta'][a].double(),j[a].double()
                    self.assertEqual(row['element_count'],u.numel())
                    for key,val in zip(('carrier_sq_sum','delta_sq_sum','carrier_delta_sum','joined_sq_sum'),(u*u,v*v,u*v,w*w)):
                        self.assertTrue(math.isclose(row[key],float(val.sum()),abs_tol=1e-12,rel_tol=1e-12))
                    if not u.numel():self.assertIsNone(row['cosine']);self.assertIsNone(row['ratio'])
                self.assertEqual(stats['basis'] is None,mode=='no_B')
                self.assertEqual(stats['views'] is None,mode=='no_D')
                if mode!='no_B':
                    self.assertEqual(len(stats['qr']),1)
                    self.assertTrue(all(v>0 for v in stats['qr'][0]['min_abs_diag_R']))
                    self.assertEqual(stats['basis'][4]['context_count'],0)
                    self.assertIsNone(stats['basis'][4]['d_max_abs'])
                    self.assertEqual(stats['basis'][-1]['context_count'],int(mask.any(-1).sum()))
                if mode!='no_D':
                    self.assertEqual(stats['views'][4]['beta_count'],0)
                    for r in stats['views']:
                        self.assertTrue(math.isclose(sum(r['weighted_sq_sum'])+2*sum(r['weighted_inner']),
                            r['response_sq_sum'],rel_tol=1e-5,abs_tol=1e-6))
                for key in ('views','basis'):
                    if stats[key] is None:continue
                    rows = stats[key]
                    for k,v in rows[-1].items():
                        if k in ('history_slot','reason') or 'min' in k or 'max' in k:continue
                        expected = sum(torch.as_tensor(r[k],dtype=torch.double) for r in rows[:-1])
                        close(torch.as_tensor(v,dtype=torch.double),expected)
                if mode!='no_D':
                    layer=m.spatial
                    cond=m._receiver_state(b['x'],b['x'].transpose(1,2).flatten(0,1))
                    cond=cond.masked_fill(~mask[...,None],0.)
                    z=linear(layer.value,torch.cat([s.masked_fill(~mask[...,None],0.),cond],-1))
                    cal=b['history_calendar']
                    if mode=='no_B':
                        msg=(z.sum(2)/mask.sum(2,keepdim=True).clamp_min(1))[:,:,None].expand_as(z)
                    else:
                        _,_,alpha,gain=query(layer.B,s.masked_fill(~mask[...,None],0.),cond,mask,cal,layer.slots)
                        msg=matrix(layer.B,gain,mask,torch.arange(17))@z
                        close(torch.tensor(stats['basis'][-1]['alpha_sum']),alpha[mask.any(-1)].sum(0))
                    _,gate,h,u=consume(layer.D,z,msg,cond,mask,cal)
                    close(torch.tensor(stats['views'][-1]['beta_sum']),gate[mask].sum(0))
                    close(torch.tensor(stats['views'][-1]['weighted_sq_sum']),
                          torch.stack([v[mask].square().sum() for v in u]))
                with tempfile.TemporaryDirectory() as tmp:
                    args=(m,Loader([b,b]),t,{'target_scale':[1.]*17},'cpu',Path(tmp)/'log',lambda:None)
                    with patch.object(m,'forward',wraps=m.forward) as run:
                        val=observed_validation(evaluate,*args,2,dict(commit='fixture',config_sha256='fixture'))
                        self.assertEqual(run.call_count,2)
                    self.assertEqual(val['hidden_fusion']['all']['context_count'],int(mask.sum())*2)
                    self.assertEqual(val['basis_view']['mode'],mode)
                    self.assertIsNone(m.observer)
                    keep_best_nodes(val,True)
                    rows=val['best_node_aggregate']['nodes']
                    base=val['formal_train_standardized']
                    self.assertEqual(sum(r['count'] for r in rows),base['count'])
                    for k,f in [('sae','sum_abs_error'),('sse','sum_squared_error')]:
                        self.assertTrue(math.isclose(base[k],sum(r[f] for r in rows),rel_tol=1e-12,abs_tol=1e-12))
                    keep_best_nodes(val,False)
                    self.assertNotIn('best_node_aggregate',val)
                    plain=evaluate(*args,'test')
                    self.assertNotIn('basis_view',plain)
                    self.assertEqual(base,plain['formal_train_standardized'])
                    with self.assertRaises(ZeroDivisionError):
                        observed_validation(lambda *args:1/0,*args,3,{})
                    self.assertIsNone(m.observer)
                    m.train()
                    with patch.object(Totals,'hidden',side_effect=AssertionError):m(**{k:b[k] for k in ('x','available','history_calendar')})

    def test_14(self):
        from torch.utils._python_dispatch import TorchDispatchMode
        records={}
        for mode in FRESH:
            n=33
            net,data=toy(mode,n)
            shapes=[];ptrs={}
            def inspect(x):
                if isinstance(x,torch.Tensor):
                    self.assertLess(x.shape.count(n),2)
                    self.assertFalse(n in x.shape and 5 in x.shape and 64 in x.shape)
                    self.assertNotEqual(x.numel(),2*12*n*64*5)
                if isinstance(x,(list,tuple)):
                    for y in x:inspect(y)
            class Watch(TorchDispatchMode):
                def __torch_dispatch__(self,func,types,args=(),kwargs=None):
                    result=func(*args,**(kwargs or {}))
                    inspect(result)
                    return result
            def pack(x):
                store=x.untyped_storage()
                key=ptrs.setdefault(store.data_ptr(),len(ptrs))
                shapes.append(dict(shape=list(x.shape),dtype=str(x.dtype),storage=key,bytes=store.nbytes()))
                inspect(x)
                return x
            with Watch(),torch.autograd.graph.saved_tensors_hooks(pack,lambda t:t):
                with patch.object(torch.linalg,'qr',wraps=torch.linalg.qr) as qr:
                    net(*data).square().sum().backward()
                    self.assertEqual(qr.call_count,0 if mode=='no_B' else 2)
                    for call in qr.call_args_list:
                        self.assertEqual(call.kwargs['mode'],'reduced')
                        self.assertEqual(call.args[0].shape,(n,16))
            self.assertTrue(shapes)
            self.assertLess(len(ptrs),len(shapes))
            self.assertTrue(all(item['bytes'] >= math.prod(item['shape']) for item in shapes))
            records[mode]=shapes
        write_new(OUT/'saved-storage.json',records)
        for r in read(PACKAGE/'resource-assessment.json')['rows']:
            self.assertEqual(r['unit_bytes'],r['b']*r['N']*12*64*4)
            self.assertEqual(r['GiB'],sum(r['terms'].values())/2**30)
            self.assertLess(r['GiB'],48)

    def same(self, a, b):
        for n,v in a.state_dict().items():
            self.assertTrue(torch.equal(v,b.state_dict()[n]),n)
        for n,v in a.named_buffers():
            self.assertTrue(torch.equal(v,dict(b.named_buffers())[n]),n)


    def time_check(self,t,cell,train):
        m=model(t,cell).train(train)
        ref=copy.deepcopy(m.temporal)
        b=batch(t)
        flat=b['x'].transpose(1,2).reshape(34,12,t['C'])
        start=torch.get_rng_state()
        target=ref(flat)[:,:,t['target_idx']].reshape(2,17,t['P']).transpose(1,2)
        end=torch.get_rng_state()
        torch.set_rng_state(start)
        calls=[]
        def capture(name):
            return lambda *args:calls.append(name)
        for name,module in [('rev',m.temporal.model.revin_layer),('V',m.temporal.v),
                            ('head',m.temporal.model.head),('U',m.temporal.u),('BD',m.spatial)]:
            module.register_forward_hook(capture(name))
        got=m(**b)
        self.assertEqual(calls,['rev','V','BD','head','U','rev'])
        self.assertTrue(torch.equal(end,torch.get_rng_state()) and torch.equal(got,target))
        self.same(ref,m.temporal)

    def oracle(self,m,data):
        raw,a,cal=data['x'],data['available'],data['history_calendar']
        _,_,n,C=raw.shape
        X=raw.transpose(1,2).flatten(0,1)
        tm=m.temporal
        net=tm.model
        Z=net.revin_layer(X,'norm').transpose(1,2)
        H=net.downsample_layers[0](Z.reshape(-1,1,12)).view(2*n,C,64,12)
        block=net.stages[0].blocks[0]
        def ffn(v,i):
            op=lambda s:getattr(block,'ffn'+str(i)+s)
            return op('drop2')(op('pw2')(op('act')(op('drop1')(op('pw1')(v)))))
        v=block.dw(H.flatten(1,2)).reshape(-1,64,12)
        mid=ffn(block.norm(v).reshape(2*n,-1,12),1).reshape_as(H)
        idx=m.target_idx
        mixed=mid+tm.v(mid,Z,X)
        f=ffn(mixed.transpose(1,2).flatten(1,2),2)
        encoded=H+f.reshape(2*n,64,C,12).transpose(1,2)
        s=encoded[:,idx].reshape(2,n,64,12).permute(0,3,1,2)
        hidden=dense(m.spatial,(s,m._receiver_state(raw,X),a,torch.arange(n),cal))
        embed=torch.zeros_like(encoded)
        embed[:,idx]=hidden.permute(0,2,3,1).flatten(0,1)
        out=encoded+embed
        y=net.head(out).transpose(1,2).clone()
        y[:,:,idx]=y[:,:,idx]+tm.u(out[:,idx].flatten(1))
        return net.revin_layer(y,'denorm')[:,:,idx].view(2,n,-1).transpose(1,2),hidden

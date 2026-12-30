"""Run only through the registered protected synthetic driver."""
import copy
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import numpy as np
import pandas as pd
import torch
from ch4 import candidate_protocol as cp, candidate_data as data
from ch4.candidate_models import CLASSES, build_candidate, uniform_hidden
from ch4.bd_spec import PROFILES
from ch4.data import GraphWindows, fit_scaler
from ch4.graphs import geographic_neighbors
from ch4.native_graphs import laplacian_encoding, save_fixed_artifacts
from ch4.optimization import training_loss, optimizer_and_scheduler
from ch4.imports import sha
from ch4.runtime_io import read
from ch4.worker import make_model, predict
from tests.candidate_fixture import walk, stop_tests

E=Path(os.environ['M7_CPU_EVIDENCE']).parents[1]


def batch(n,c,h=3):
    x=np.random.default_rng(154).normal(size=(28,n,c)).astype('f4')
    d=GraphWindows(x,x[...,0],np.isfinite(x[...,0]),pd.date_range('2024-02-27',periods=28,freq='h'),0,28,offset=h)
    return next(iter(torch.utils.data.DataLoader(d,batch_size=2,num_workers=0)))


def supports(n):
    near=np.stack([np.arange(n),np.roll(np.arange(n),1),np.full(n,-1)],1)
    return dict(geo=near,sem=near[:,[1,0,2]])


def activate(model):
    with torch.no_grad():
        s=model.spatial
        for k,w in s.named_parameters():
            if not w.any():
                w.normal_(0,.02)


def trace(model,x,t):
    return predict(model,x,t,supports(t['N']),'cpu',0)[0]


def close(x,y):
    torch.testing.assert_close(x,y,atol=1e-6,rtol=1e-5)


class Candidates(unittest.TestCase):
    def setUp(self):
        torch.set_num_threads(2)
        torch.manual_seed(2024)
        self.c=read(E/'development-plan.json')
        self.work=tempfile.TemporaryDirectory()
        self.addCleanup(self.work.cleanup)
        self.base=Path(self.work.name)

    def test_producers(self):
        for ver in cp.VERSIONS:
            t=next(t for t in self.c['tasks'] if t['chapter_version']==ver and t['mode']=='full' and t['domain']=='JHB')
            with self.subTest(v=ver):
                torch.manual_seed(2024)
                a=CLASSES[ver](4,1,35,domain='JHB',features=t['features'],state_profile='CHARGED',target_idx=0,seed=2024).eval()
                state=torch.get_rng_state()
                torch.manual_seed(2024)
                b=make_model(t,{}).eval()
                self.assertTrue(torch.equal(state,torch.get_rng_state()))
                self.assertEqual(type(a),type(b))
                self.assertEqual(a.state_dict().keys(),b.state_dict().keys())
                for k,p in a.state_dict().items():
                    self.assertTrue(torch.equal(p,b.state_dict()[k]),k)
                activate(a)
                b.load_state_dict(a.state_dict(),strict=True)
                sample=batch(35,4,1)
                traces=[]
                for model in (a,b):
                    x=sample['x'].clone().requires_grad_()
                    y=trace(model,dict(sample,x=x),t)
                    grads=torch.autograd.grad(y.square().mean(),[x,*model.parameters()],allow_unused=True)
                    traces.append([y,*grads])
                    self.assertTrue(grads[0].abs().sum()>0)
                for ref,test in zip(*traces,strict=True):
                    if ref is None:self.assertIsNone(test)
                    else:close(test,ref)

    def test_deletions(self):
        for ver in cp.VERSIONS:
            for mode in ('no_B','no_D'):
                with self.subTest(v=ver,mode=mode):
                    t=next(t for t in self.c['tasks'] if t['chapter_version']==ver and t['mode']==mode and t['domain']==cp.MP)
                    model=make_model(t,{}).eval()
                    spatial=model.spatial
                    keys=set(dict(spatial.named_parameters()))
                    if ver in (4,5):
                        b={k for k in keys if k.split('.')[1:2] in (['v'],['q'],['k'],['offset_bias']) or 'lag_' in k}
                        d={k for k in keys if any(s in k for s in ('condition','readout','theta','wq','omega','Wm','left','right','w0','embedding')) and 'lag_' not in k}
                        self.assertEqual(any('lag_' in k for k in keys),ver==5 and mode=='no_D')
                        self.assertEqual('C.weight' in keys,mode=='no_D')
                    else:
                        b={k for k in keys if any(s in k for s in ('history','key','query','value','source_embedding','gate','calendar_B'))}
                        d={k for k in keys if k.split('.')[1] in ('Q','G','C_D','O','condition','calendar_D','left','right','w0','output')}
                        self.assertFalse(any('contrast' in k for k in keys))
                    self.assertEqual(bool(b),mode=='no_D')
                    self.assertEqual(bool(d),mode=='no_B')
                    opt,sch=optimizer_and_scheduler(model,t['training'],t['steps_per_epoch'])
                    sample=batch(7,6)
                    names=dict(spatial.named_parameters())
                    for step in (0,1):
                        opt.zero_grad(set_to_none=True)
                        y=trace(model,sample,t)
                        y.square().sum().backward()
                        if step==0 and t['adapter']=='linear_readout':
                            self.assertEqual(spatial.C.weight.numel(),1536)
                            self.assertFalse(spatial.C.weight.any())
                            self.assertTrue(spatial.C.weight.grad.abs().sum()>0)
                            self.assertFalse(any(names[k].grad is not None and names[k].grad.any() for k in b))
                            q=model(sample['x'],spatial_disabled=True)
                            self.assertTrue(torch.equal(q,y))
                        if step==1:
                            self.assertTrue(any(names[k].grad is not None and names[k].grad.abs().sum()>0 for k in b|d))
                            q=model(sample['x'],spatial_disabled=True)
                            self.assertFalse(torch.equal(q,y))
                            if ver==5 and mode=='no_D':
                                self.assertTrue(names['geo.lag_E'].grad.abs().sum()>0)
                        torch.nn.utils.clip_grad_norm_(model.parameters(),5,error_if_nonfinite=True)
                        opt.step()
                        sch.step()
                    self.assertTrue(set(opt.state)<=set(model.parameters()))
                    self.assertTrue(set(spatial.parameters())<=set(opt.state))
                    self.assertEqual(sch.total_steps,t['max_updates'])

    def test_linear_axes(self):
        from ch4.spatial_v5 import corrected_message,lag_context,joint_and_lag
        for v in (4,5):
            with self.subTest(v=v):
                t=next(t for t in self.c['tasks'] if t['chapter_version']==v and t['mode']=='no_D' and t['domain']==cp.MP)
                model=make_model(t,{}).eval()
                activate(model)
                s=model.spatial
                a=batch(7,6)
                a['available'][:,0]=False
                ids=[torch.as_tensor(k) for k in supports(7).values()]
                calls=[]
                handlers=[layer.register_forward_hook(lambda m,i,o:calls.append(m)) for layer in
                          (model.temporal.model.head,model.temporal.u,model.temporal.model.revin_layer)]
                y,info=model(a['x'],*ids,a['available'],return_diagnostics=True)
                for handle in handlers:handle.remove()
                self.assertEqual(calls,[model.temporal.model.revin_layer,model.temporal.model.head,model.temporal.u,model.temporal.model.revin_layer])
                state=model._receiver_state(a['x'],a['x'].transpose(1,2).reshape(-1,12,6))
                z=s.project(info['H_before'][:,0].reshape(2,7,64,12).permute(0,3,1,2))
                q=info['standardized_before'][:,:,0].reshape(2,7)
                expected=[]
                for br,nb in zip([s.geo,s.sem],ids):
                    if v==4:m,_=br.aggregate(z,state,nb,a['available'])
                    else:
                        m0,_,stats=joint_and_lag(br,z,state,nb,a['available'])
                        m,_=corrected_message(br,m0,stats,lag_context(br,z,state,stats[0]),q,0.)
                    self.assertFalse(m[:,0].any())
                    expected.append(m)
                ref=torch.einsum('sbknc,pskc->bpn',torch.stack(expected),s.C.weight.view(1,2,12,64))
                close(ref,info['delta_q'])
                self.assertTrue(torch.isfinite(y).all())

    def test_masked_bridges(self):
        a=torch.rand(2,12,7)>.28
        a[:,3,:]=False
        z=torch.randn(2,12,7,64,requires_grad=True)
        f=uniform_hidden(z,a)
        for k in range(12):
            for b in range(2):
                if a[b,k].any():
                    close(f[b,k,a[b,k]],z[b,k,a[b,k]].mean(0).expand_as(f[b,k,a[b,k]]))
        self.assertFalse(f[~a].any())
        for v in (4,5):
            m=build_candidate(v,'no_B',cp.MP,sum(PROFILES[cp.MP],[]),7)
            nb=torch.tensor([[0,1,-1],[2,3,6],[-1,-1,-1],[4,6,3],[0,1,5],[5,4,2],[1,5,6]])
            for br in (m.spatial.geo,m.spatial.sem):
                msg,ok=br.aggregate(z,None,nb,a)
                for k in range(12):
                    for i in range(7):
                        js=[z[0,k-d,j] for d in br.offsets for j in nb[i] if j>=0 and d<=k and a[0,k,i] and a[0,k-d,j]]
                        self.assertEqual(ok[0,k,i].item(),bool(js))
                        close(msg[0,k,i],torch.stack(js).mean(0) if js else torch.zeros(64))
                grad=torch.autograd.grad(msg.sum(),z)[0]
                self.assertFalse(grad[~a].any())

    def test_data(self):
        u=np.arange(24,dtype=float)[:,None]
        np.testing.assert_array_equal(data.bucket(u,False)[:,0],[66,210])
        np.testing.assert_array_equal(data.bucket(u,True)[:,0],[5.5,17.5])
        u[5]=np.nan
        self.assertTrue(np.isnan(data.bucket(u,False)[0,0]))
        times=pd.date_range('2024-01-01',periods=4,freq='h').to_numpy()
        raw=np.array([np.nan,0.,np.nan,8.]).reshape(-1,1,1)
        mu,sd=fit_scaler(raw[:3],np.isfinite(raw[:3]))
        arrays=data.transformed(times,raw,dict(mean=mu,scale=sd))
        self.assertEqual(sd.tolist(),[1.])
        self.assertEqual(arrays['x'][:,0,0].tolist(),[0.,0.,0.,8.])
        self.assertEqual(arrays['valid'][:,0].tolist(),[False,True,False,True])
        np.testing.assert_array_equal(arrays['x'][0,0,1:],[0,1,0,1,0])
        for domain in (cp.ST,cp.MP):
            points=data.SPLIT[domain]
            times=pd.date_range(data.EPOCH[domain],periods=points[-1],freq='h')
            x=np.arange(points[-1],dtype=np.float32)[:,None,None]
            for h in (cp.HORIZONS if domain==cp.ST else (3,)):
                counts=cp.sizes(domain,h,points)
                for left,right,count in zip([0]+points,points,counts):
                    ds=GraphWindows(x,x[:,:,0],np.ones_like(x[:,:,0],bool),times,left,right,offset=h)
                    self.assertEqual(len(ds),count)
                    self.assertEqual(ds[0]['x'][-1].item()+h,ds[0]['y'].item())
                    self.assertEqual(ds[-1]['y'].item(),right-1)
                    if left:self.assertEqual(ds[0]['y'].item(),left)
        a,d=data.association(np.column_stack([np.arange(6.),-np.arange(6.),np.ones(6)]))
        self.assertTrue(np.isinf(d[0,2]) and a[0,1]==0 and d[0,1]==2)
        a,d=data.association(np.arange(70.).reshape(10,7))
        self.assertEqual(geographic_neighbors(d).shape,(7,7))
        for n in (8,32):
            with self.assertRaises(ValueError):laplacian_encoding(a,n)
            l=laplacian_encoding(a,n,mp_seven=True)
            self.assertEqual(l.shape,(7,n))
            self.assertFalse(l[:,6:].any())
        close(torch.tensor(data.physical([0,1],[0,0])[0,1]),torch.tensor(np.pi*6371.0088/180,dtype=torch.float64))

    def test_new_matrix(self):
        for domain in (cp.ST,cp.MP):
            n=7 if domain==cp.MP else 247
            graph=np.eye(n,dtype='f4')
            graph+=np.roll(graph,1,axis=0)+np.roll(graph,-1,axis=0)
            folder=self.base/domain
            files=save_fixed_artifacts(folder,graph,dict(reviewed_migration='fixture',domain=domain,source_sha256='fixture'),non_pems=True)
            for k,x in [('pattern_keys',np.random.default_rng(2).normal(size=(16,3,1))),('dtw_matrix',np.abs(np.subtract.outer(np.arange(n),np.arange(n))))]:
                p=folder/(k+'.npy')
                np.save(p,x)
                files[k]=dict(path=str(p),sha256=sha(p))
            for t in self.c['tasks']:
                if t['domain']!=domain or (t['H']!=3 and t['model']!='TESTAM'):continue
                with self.subTest(domain=domain,model=t['model'],h=t['H']):
                    torch.manual_seed(2024)
                    x=batch(n,t['C'],t['H'])
                    x['x'].requires_grad_()
                    task=dict(t,native_artifacts={k:files[k] for k in t['native_roles']})
                    model=make_model(task,{}).train()
                    selected=[]
                    if t['model']=='TESTAM':
                        model.model.register_forward_hook(lambda mdl,i,o:selected.append(o))
                    x['mask'][0,0,-1]=False
                    # Two native implementations divide centered x in-place after
                    # var saved it. Production inputs have no gradient. Keep that
                    # native run and compare to the extra input-VJP fixture.
                    native=None
                    if t['model'] in ('TimeXer','iTransformer'):
                        baseline=copy.deepcopy(model)
                        state=torch.get_rng_state()
                        pred,other=predict(baseline,dict(x,x=x['x'].detach()),t,supports(n),'cpu',0)
                        obj,_=training_loss(pred,x['y'],x['mask'],other,t['training'],1)
                        obj.backward()
                        native=(pred,dict(baseline.named_parameters()))
                        torch.set_rng_state(state)
                        # Copy the actual saved tensors before later in-place operations.
                        with torch.autograd.graph.saved_tensors_hooks(lambda a:a.detach().clone(),lambda a:a):
                            y,extra=predict(model,x,t,supports(n),'cpu',0)
                    else:
                        y,extra=predict(model,x,t,supports(n),'cpu',0)
                    self.assertEqual(y.shape,(2,1,n))
                    if selected:
                        raw,g,e=selected[0]
                        i=t['H']-1
                        close(y,raw[:,0,:,i:i+1].transpose(1,2))
                        close(extra['gate'],g[:,:,i:i+1])
                        close(extra['experts'],e[:,:,i:i+1])
                        self.assertEqual(t['structure']['values']['selected_slots'],[i])
                    loss,_=training_loss(y,x['y'],x['mask'],extra,t['training'],1)
                    self.assertTrue(torch.isfinite(loss))
                    loss.backward()
                    self.assertTrue(torch.isfinite(x['x'].grad).all())
                    self.assertTrue(any(w.grad is not None and w.grad.any() for w in model.parameters()))
                    self.assertTrue(all(w.grad is None or torch.isfinite(w.grad).all() for w in model.parameters()))
                    if native is not None:
                        self.assertTrue(torch.equal(native[0],y))
                        for k,w in model.named_parameters():
                            grad=native[1][k].grad
                            if grad is None:self.assertIsNone(w.grad)
                            else:close(w.grad,grad)
                    total=sum(w.numel() for w in model.parameters())
                    space=sum(w.numel() for w in model.spatial.parameters()) if t['chapter_version'] else 0
                    print('PARAM',domain,t['model'],t['H'],total,space,flush=True)
                    if t['chapter_version']:self.assertEqual(model.state_dim,18 if domain==cp.ST else 10)
                    del model,y,loss,extra

    def test_ledger(self):
        cp.validate(self.c)
        tasks=self.c['tasks']
        self.assertEqual([len([t for t in tasks[:190] if t['chapter_version']==v]) for v in cp.VERSIONS],[38]*5)
        self.assertEqual(len([t for t in tasks if t['adapter']=='linear_readout']),42)
        self.assertEqual(len({r['claim'] for r in self.c['reuse']['records']}),66)
        for idx,key,val in [(0,'mode','full'),(12,'dataset_variant','remove_zero'),(-1,'state_dim',11),(-1,'H',1)]:
            with self.subTest(at=idx,key=key):
                bad=copy.deepcopy(self.c)
                bad['tasks'][idx][key]=val
                with self.assertRaises(ValueError):
                    cp.validate(bad)

    def test_stop(self):
        stop_tests(self,self.base,self.c)

    def test_groups_and_publish(self):
        walk(self,self.base,self.c,E)

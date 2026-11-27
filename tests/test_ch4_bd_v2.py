"""Synthetic-only v2 contracts. No real observations/checkpoints/CUDA or optimizer steps."""
import copy
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import torch
from torch.nn import functional as F
from ch4.bd_spec import PROFILES, REVISION, SCOPE, ORDER, spatial_spec, validate_task
from ch4.spatial_v2 import history_state, HistoryRelationBranch, HistorySpatialResponse
from ch4.spatial import SpatialResponse
from ch4.model import Chapter4Model
from ch4.model_v2 import Chapter4HistoryStateModel
from ch4.protocol import validate_plan
from ch4.runtime_io import write_new, read
from ch4 import queue

ROOT=Path(__file__).resolve().parents[1]
EVIDENCE=ROOT.parent/'amd-execution-evidence/m7/M7-BD-histstate-v2-implementation-r1'


def dense(branch,z,c,e,neighbors,available):
    # Independent pair loop and linear algebra, not production projections/gather.
    b,k,n,_=z.shape;msg=torch.zeros_like(z)
    for bi in range(b):
        for ki in range(k):
            for i in range(n):
                if not available[bi,ki,i]:continue
                pairs=[(j,ki-d,d) for j in range(n) if j in neighbors[i].tolist()
                       for d in branch.offsets if ki>=d and available[bi,ki-d,j]]
                if not pairs:continue
                query=F.linear(torch.cat((z[bi,ki,i],c[bi,ki,i])),branch.q.weight).reshape(4,16)
                heads=[]
                for h in range(4):
                    scores=[];values=[]
                    for j,t,d in pairs:
                        key=F.linear(torch.cat((z[bi,t,j],c[bi,t,j])),branch.k.weight).reshape(4,16)
                        scores.append((query[h]*key[h]).sum()/4+(branch.offset_bias[str(d)][h] if d else 0))
                        values.append(F.linear(z[bi,t,j],branch.v.weight).reshape(4,16)[h])
                    p=torch.softmax(torch.stack(scores),0)
                    heads.append(sum(p[a]*v for a,v in enumerate(values)))
                msg[bi,ki,i]=torch.cat(heads)
    ctx=torch.cat((z,e[None,None].expand(b,k,-1,-1),c),-1)
    gamma=torch.tanh(F.linear(F.gelu(F.linear(ctx,branch.condition[0].weight,branch.condition[0].bias)),branch.condition[2].weight,branch.condition[2].bias))
    return F.linear(msg,branch.w0.weight)+F.linear(F.linear(msg,branch.left.weight)*gamma,branch.right.weight)


class HistState(unittest.TestCase):
    @classmethod
    def setUpClass(cls):torch.set_num_threads(2)

    def test_three_profiles_hand_calculation(self):
        for domain,p,ds in [('UrbanEV','UrbanEV',20),('AMS','CHARGED',11),('PEMS04','PEMS',9)]:
            f,g=PROFILES[p];features=f+g
            x=torch.arange(12,dtype=torch.float32)[None,:,None,None].expand(1,12,2,len(features)).clone()
            x+=torch.arange(len(features))[None,None,None,:]*100
            before=x.clone();c=history_state(x,domain,p,features)
            self.assertEqual(c.shape,(1,12,2,ds));self.assertTrue(torch.equal(x,before))
            self.assertTrue(torch.equal(c[...,0],torch.full((1,12,2),5.5)))
            torch.testing.assert_close(c[...,1],torch.full((1,12,2),torch.log1p(torch.tensor(143/12)).item()),atol=1e-6,rtol=1e-5)
            nf=len(f);self.assertTrue(torch.equal(c[...,2:2+nf],x[...,:nf]))
            self.assertTrue(torch.equal(c[:,0,:,2+nf:2+2*nf],torch.zeros(1,2,nf)))
            self.assertTrue(torch.equal(c[:,1:,:,2+nf:2+2*nf],torch.ones(1,11,2,nf)))
            self.assertTrue(torch.equal(c[...,2+2*nf:-1],x[...,nf:]))
            self.assertTrue(torch.equal(c[:,0,:,-1],torch.zeros(1,2)))
            self.assertTrue(torch.equal(c[:,1:,:,-1],torch.ones(1,11,2)))

    def test_profile_features_domain_and_finite_rejection(self):
        x=torch.zeros(1,12,2,4);f=PROFILES['CHARGED'][0]
        for domain,p,features in [('PEMS04','CHARGED',f),('AMS','PEMS',f),('AMS','CHARGED',f[::-1])]:
            with self.assertRaises(ValueError):history_state(x,domain,p,features)
        x[0,0,0,1]=float('nan')
        with self.assertRaises(ValueError):history_state(x,'AMS','CHARGED',f)

    def test_sparse_dense_all_offsets_source_state_masks(self):
        torch.manual_seed(28)
        z=torch.randn(2,6,3,64);c=torch.randn(2,6,3,9);e=torch.randn(3,16)
        nb=torch.tensor([[0,2,-1],[1,-1,-1],[0,2,-1]])
        available=torch.ones(2,6,3,dtype=torch.bool);available[0,:,1]=False;available[1,0,2]=False
        for offsets in [(0,1,2,4),(0,1)]:
            branch=HistoryRelationBranch(offsets,9)
            with torch.no_grad():
                for d,v in branch.offset_bias.items():v.copy_(torch.arange(4)*.13+int(d)*.17)
            actual,valid=branch(z,c,e,nb,available);reference=dense(branch,z,c,e,nb,available)
            torch.testing.assert_close(actual,reference,atol=1e-6,rtol=1e-5)
            self.assertTrue(torch.equal(actual[0,:,1],torch.zeros_like(actual[0,:,1])))
            self.assertFalse(valid[0,:,1].any())
            empty,_=branch(z,c,e,torch.full_like(nb,-1),available)
            self.assertTrue(torch.equal(empty,torch.zeros_like(empty)))
            bad=nb.clone();bad[0,0]=3
            with self.assertRaises(ValueError):branch(z,c,e,bad,available)

    def test_parameter_counts_offsets_and_initialization(self):
        for ds,increment in [(20,5772),(11,2892),(9,2252)]:
            old=SpatialResponse(3);new=HistorySpatialResponse(3,ds)
            self.assertEqual(sum(p.numel() for p in new.parameters())-sum(p.numel() for p in old.parameters()),increment)
            self.assertEqual(sum(p.numel() for n,p in new.named_parameters() if 'offset_bias' in n),16)
            self.assertEqual(set(new.geo.offset_bias),{'1','2','4'});self.assertEqual(set(new.sem.offset_bias),{'1'})
            self.assertEqual(len({p.data_ptr() for b in [new.geo,new.sem] for p in b.offset_bias.values()}),4)
            self.assertTrue(torch.equal(new.output.weight,torch.zeros_like(new.output.weight)))
            for branch in [new.geo,new.sem]:
                self.assertTrue(torch.equal(branch.w0.weight,torch.eye(64)))
                self.assertTrue(torch.equal(branch.condition[0].bias,torch.zeros(32)))
                for bias in branch.offset_bias.values():self.assertTrue(torch.equal(bias,torch.zeros(4)))

    def test_temporal_rng_and_exact_zero_disabled_p1_p12(self):
        for domain,p,channels,pred in [('UrbanEV','UrbanEV',11,1),('AMS','CHARGED',4,1),('PEMS04','PEMS',3,12)]:
            torch.manual_seed(2024);old=Chapter4Model(channels,pred,2);rng=torch.get_rng_state()
            torch.manual_seed(2024);new=Chapter4HistoryStateModel(channels,pred,2,domain=domain,state_profile=p,features=sum(PROFILES[p],[])).eval()
            self.assertTrue(torch.equal(rng,torch.get_rng_state()))
            for key,value in old.temporal.state_dict().items():self.assertTrue(torch.equal(value,new.temporal.state_dict()[key]),key)
            x=torch.randn(1,12,2,channels);g=torch.tensor([[0,1],[0,1]]);v=torch.ones(1,12,2,dtype=torch.bool)
            reference=copy.deepcopy(new.temporal).eval()
            expected=reference(x.permute(0,2,1,3).reshape(2,12,channels))[:,:,0].reshape(1,2,pred).permute(0,2,1)
            counts=dict(head=0,u=0,norm=0,denorm=0,space=0)
            def mark(name):
                def hook(*args):counts[name]+=1
                return hook
            def norm(m,args):counts[args[1]]+=1
            hooks=[new.temporal.model.head.register_forward_pre_hook(mark('head')),new.temporal.u.register_forward_pre_hook(mark('u')),
                   new.temporal.model.revin_layer.register_forward_pre_hook(norm),new.spatial.register_forward_pre_hook(mark('space'))]
            actual,d=new(x,g,g,v,return_diagnostics=True)
            self.assertTrue(torch.equal(expected,actual));self.assertTrue(torch.equal(d['H_before'],d['H_after']))
            self.assertEqual(counts,dict(head=1,u=1,norm=1,denorm=1,space=1))
            for hook in hooks:hook.remove()
            self.assertTrue(torch.equal(expected,new(x,spatial_disabled=True)))
            with torch.no_grad():new.spatial.output.weight.fill_(.01)
            _,d=new(x,g,g,v,return_diagnostics=True)
            self.assertTrue(torch.equal(d['H_before'][:,1:],d['H_after'][:,1:]))
            self.assertFalse(torch.equal(d['H_before'][:,0],d['H_after'][:,0]))

    def test_shared_state_q_k_gamma_and_gradients(self):
        torch.manual_seed(41)
        x=torch.randn(1,12,3,3);x.requires_grad_();c=history_state(x,'PEMS04','PEMS',PROFILES['PEMS'][0])
        h=torch.randn(1,12,3,64);g=torch.tensor([[0,1],[1,2],[2,0]]);v=torch.ones(1,12,3,dtype=torch.bool)
        m=HistorySpatialResponse(3,9)
        with torch.no_grad():torch.nn.init.xavier_uniform_(m.output.weight)
        z=m.project(h);changed=c.detach().clone();changed[0,2,1,3]+=.4;changed[0,2,1,6]+=.3
        for branch in [m.geo,m.sem]:
            q,k,value=branch.projections(z,c);q2,k2,v2=branch.projections(z,changed)
            self.assertFalse(torch.equal(q,q2));self.assertFalse(torch.equal(k,k2));self.assertTrue(torch.equal(value,v2))
            ctx=torch.cat((z,m.embedding.weight[None,None].expand(1,12,-1,-1),c),-1)
            ctx2=ctx.clone();ctx2[...,-9:]=changed
            self.assertFalse(torch.equal(branch.condition(ctx),branch.condition(ctx2)))
        out,_=m(h,c,g,g,v);out.square().sum().backward()
        self.assertGreater(float(x.grad[...,1:].abs().sum()),0)
        for b in [m.geo,m.sem]:
            for param in [b.q.weight,b.k.weight,b.condition[0].weight,*b.offset_bias.values()]:
                self.assertIsNotNone(param.grad);self.assertTrue(torch.isfinite(param.grad).all());self.assertGreater(float(param.grad.abs().sum()),0)
        # State at a future position cannot change an earlier receiver, holding hidden H fixed.
        c2=c.detach().clone();c2[:,8:]+=20
        earlier,_=m(h,c2,g,g,v)
        self.assertTrue(torch.equal(out[:,:8].detach(),earlier[:,:8].detach()))

    def test_explicit_dispatch_keeps_v1_v10(self):
        from ch4.worker import make_model
        plan=read(EVIDENCE/'development-plan.json');task=copy.deepcopy(plan['tasks'][-1]);task['N']=2
        self.assertIsInstance(make_model(task,{}),Chapter4HistoryStateModel)
        for name in ['ModernTCN-UV-v10','ch4_v10_pdformer_him_v1']:
            old=dict(task,model=name);model=make_model(old,{})
            self.assertIs(type(model),Chapter4Model)
            self.assertEqual(model.spatial is None,name=='ModernTCN-UV-v10')

    def test_exact12_scope_original216_and_science_rejection(self):
        p=read(EVIDENCE/'development-plan.json');self.assertTrue(validate_plan(p))
        self.assertEqual(len(p['tasks']),12);self.assertEqual(sum(t['max_updates'] for t in p['tasks']),370400)
        self.assertEqual(p['resource_plan']['waves'],[[t['id']] for t in p['tasks']])
        self.assertFalse(p['execution_authorized']);self.assertEqual([(t['domain'],t['H']) for t in p['tasks']],ORDER)
        old=read(ROOT.parent/'CH4-v10-spatial/ch4/comparison-plan.json');self.assertTrue(validate_plan(old))
        for mutation in ['missing','duplicate','order','offset','profile','lr','node','temporal','scope']:
            bad=copy.deepcopy(p)
            if mutation=='missing':bad['tasks'].pop()
            elif mutation=='duplicate':bad['tasks'][1]=copy.deepcopy(bad['tasks'][0])
            elif mutation=='order':bad['tasks'].reverse()
            elif mutation=='offset':bad['tasks'][0]['structure']['space']['geo_offsets']=[0,1]
            elif mutation=='profile':bad['tasks'][0]['state_profile']='PEMS'
            elif mutation=='lr':bad['tasks'][0]['training']['lr']=.01
            elif mutation=='node':bad['tasks'][0]['node_order'].reverse()
            elif mutation=='temporal':bad['tasks'][0]['structure']['time']['G']=6
            else:bad['scope']='arbitrary'
            with self.subTest(mutation=mutation),self.assertRaises(ValueError):validate_plan(bad)
        bad=copy.deepcopy(old);bad['tasks']=bad['tasks'][:12]
        with self.assertRaises(ValueError):validate_plan(bad)

    def test_metadata_and_draft_auth_fail_closed(self):
        p=read(EVIDENCE/'development-plan.json');t=p['tasks'][0];meta=read(Path(t['data_path'])/'metadata.json')
        self.assertTrue(validate_task(t,meta));meta['features']=meta['features'][::-1]
        with self.assertRaises(ValueError):validate_task(t,meta)
        with tempfile.TemporaryDirectory() as tmp:
            auth=Path(tmp)/'auth.json';write_new(auth,dict(scope=SCOPE,review_approved=False,commit=None))
            with patch.object(queue,'verify_gpu_allocation',side_effect=AssertionError('GPU query forbidden')):
                with self.assertRaises(PermissionError):queue.admission(EVIDENCE/'development-plan.json',auth,online=False)

    def test_all12_freeze_then_once_claim_synthetic(self):
        p=read(EVIDENCE/'development-plan.json')
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);write_new(root/'config.json',p);(root/'claims').mkdir()
            for t in p['tasks']:
                d=root/t['id'];d.mkdir();(d/'best.pt').write_bytes(b'synthetic opaque bytes; never loaded')
                from ch4.imports import sha
                write_new(d/'train-result.json',dict(task_id=t['id'],training_complete=True,test_accesses=0,best_sha256=sha(d/'best.pt'),binding={'synthetic':t['id']}))
            last=root/p['tasks'][-1]['id']/'train-result.json';backup=last.read_bytes();last.unlink()
            with self.assertRaises(FileNotFoundError):queue.freeze_best(p,root)
            self.assertFalse((root/'frozen-best.json').exists())
            last.write_bytes(backup);self.assertEqual(len(queue.freeze_best(p,root)),12)
            for t in p['tasks']:
                queue.claim_test(root,t['id'])
                with self.assertRaises(FileExistsError):queue.claim_test(root,t['id'])
            self.assertEqual(len(list((root/'claims').iterdir())),12)

    def test_synthetic12_supervisor_full_seal(self):
        from tests.test_ch4_supervisor import Supervisor
        c=copy.deepcopy(read(EVIDENCE/'development-plan.json'));c['fixture_only']=True
        # Real queue, 24 ordinary CPU subprocesses, freeze/claim/seal; only external
        # admission and model worker are replaced by the existing synthetic helper.
        with tempfile.TemporaryDirectory(dir=EVIDENCE,prefix='synthetic12-') as tmp:
            base=Path(tmp);helper=Supervisor()
            a=dict(commit='synthetic-v2-only',resource_plan=dict(global_lock=str(base/'fixture.lock'),waves=c['resource_plan']['waves']))
            write_new(base/'auth.json',a);helper.execute(base,c,a)
            folder=base/'attempt';ids=[t['id'] for t in c['tasks']]
            self.assertEqual((folder/'fixture-events.jsonl').read_text().splitlines(),['train '+i for i in ids]+['test '+i for i in ids])
            complete=read(folder/'complete.json')
            self.assertEqual((complete['training_tasks'],complete['formal_test_evaluations']),(12,12))
            self.assertEqual(complete['test_usage'],'development_feedback_not_blind')
            self.assertEqual(complete['cumulative_ch4_test_evaluations'],228)
            self.assertEqual(read(folder/'runtime.json')['scope'],SCOPE)
            self.assertEqual(len(list((folder/'claims').iterdir())),12)
            with self.assertRaises(FileExistsError):queue.claim_test(folder,ids[0])


if __name__=='__main__':unittest.main()

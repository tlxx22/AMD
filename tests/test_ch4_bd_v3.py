"""Bounded synthetic CPU tests for msgcond-v3; no real arrays/checkpoints or updates."""
import copy
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import torch
from torch import nn
from torch.nn import functional as F
from ch4.bd_spec import PROFILES
from ch4.bd_spec_v3 import REVISION,SCOPE,ORDER,revision_task,validate_task
from ch4.spatial_v2 import HistorySpatialResponse
from ch4.spatial_v3 import MessageSpatialResponse,MessageConditionedBranch
from ch4.model import Chapter4Model
from ch4.model_v2 import Chapter4HistoryStateModel
from ch4.model_v3 import Chapter4MessageConditionedModel
from ch4.runtime_io import read,write_new
from ch4.protocol import validate_plan
from ch4 import queue

ROOT=Path(__file__).resolve().parents[1]
EVIDENCE=ROOT.parent/'amd-execution-evidence/m7/M7-BD-msgcond-v3-implementation-r1'
PARENT=ROOT.parent/'amd-execution-evidence/m7/M7-BD-histstate-v2-implementation-r1'
PROFILES_CASES=[('UrbanEV','UrbanEV',11,1,20),('AMS','CHARGED',4,1,11),('PEMS04','PEMS',3,12,9)]


def dense_message(branch,z,state,embedding,neighbors,available):
    # Explicit scalar node/history/head loops, independent of production gather/einsum.
    b,k,n,_=z.shape;msg=torch.zeros_like(z)
    for bi in range(b):
        for ki in range(k):
            for i in range(n):
                if not available[bi,ki,i]:continue
                pairs=[(j,ki-d,d) for j in range(n) if j in neighbors[i].tolist()
                       for d in branch.offsets if ki>=d and available[bi,ki-d,j]]
                if not pairs:continue
                q=F.linear(torch.cat((z[bi,ki,i],state[bi,ki,i])),branch.q.weight).reshape(4,16)
                heads=[]
                for h in range(4):
                    scores=[];values=[]
                    for j,t,d in pairs:
                        key=F.linear(torch.cat((z[bi,t,j],state[bi,t,j])),branch.k.weight).reshape(4,16)
                        scores.append((q[h]*key[h]).sum()/4+(branch.offset_bias[str(d)][h] if d else 0))
                        values.append(F.linear(z[bi,t,j],branch.v.weight).reshape(4,16)[h])
                    prob=torch.softmax(torch.stack(scores),0)
                    heads.append(sum(prob[a]*v for a,v in enumerate(values)))
                msg[bi,ki,i]=torch.cat(heads)
    return msg


class Count(nn.Module):
    """Fixture-only transparent call counter; no hooks or message injection."""
    def __init__(self,module):super().__init__();self.module=module;self.calls=[]
    def forward(self,*args,**kwargs):
        self.calls.append(args[1] if len(args)>1 and isinstance(args[1],str) else 'call')
        return self.module(*args,**kwargs)


class CaptureGELU(nn.Module):
    def __init__(self):super().__init__();self.value=None
    def forward(self,a):self.value=a.detach().clone();return F.gelu(a)


class MsgCond(unittest.TestCase):
    @classmethod
    def setUpClass(cls):torch.set_num_threads(2)

    def test_common_parameters_rng_and_optimizer_registration_three_profiles(self):
        from ch4.optimization import optimizer_and_scheduler
        from ch4.protocol import resolved_optimization
        for domain,profile,c,p,ds in PROFILES_CASES:
            torch.manual_seed(2024);old=HistorySpatialResponse(3,ds);rng=torch.get_rng_state().clone()
            torch.manual_seed(2024);new=MessageSpatialResponse(3,ds)
            self.assertTrue(torch.equal(rng,torch.get_rng_state()))
            a=old.state_dict();b=new.state_dict();self.assertEqual(set(b)-set(a),{'geo.Wm','sem.Wm'})
            for name,value in a.items():self.assertTrue(torch.equal(value,b[name]),name)
            self.assertEqual(sum(p.numel() for p in new.parameters())-sum(p.numel() for p in old.parameters()),4096)
            params=dict(new.named_parameters())
            for key in ['geo.Wm','sem.Wm']:
                self.assertEqual(tuple(params[key].shape),(32,64));self.assertTrue(params[key].requires_grad)
                self.assertTrue(torch.equal(params[key],torch.zeros(32,64)))
            self.assertNotEqual(params['geo.Wm'].data_ptr(),params['sem.Wm'].data_ptr())
            opt,scheduler=optimizer_and_scheduler(new,resolved_optimization(REVISION,domain),3)
            self.assertEqual({id(p) for g in opt.param_groups for p in g['params']},{id(p) for p in new.parameters()})
            self.assertEqual(len(opt.param_groups),1) # No per-Wm optimizer exception, no step.

    def test_zero_extension_exact_full_wrapper_nonzero_output_three_profiles(self):
        for domain,profile,c,p,ds in PROFILES_CASES:
            kwargs=dict(domain=domain,state_profile=profile,features=sum(PROFILES[profile],[]))
            torch.manual_seed(2024);old=Chapter4HistoryStateModel(c,p,2,**kwargs).eval();rng=torch.get_rng_state().clone()
            torch.manual_seed(2024);new=Chapter4MessageConditionedModel(c,p,2,**kwargs).eval()
            self.assertTrue(torch.equal(rng,torch.get_rng_state()))
            for key,val in old.state_dict().items():self.assertTrue(torch.equal(val,new.state_dict()[key]),key)
            x=torch.randn(1,12,2,c);g=torch.tensor([[0,1],[1,0]]);valid=torch.ones(1,12,2,dtype=torch.bool)
            for nonzero in [False,True]:
                if nonzero:
                    w=torch.randn_like(old.spatial.output.weight)*.03
                    with torch.no_grad():old.spatial.output.weight.copy_(w);new.spatial.output.weight.copy_(w)
                a,da=old(x,g,g,valid,return_diagnostics=True);b,db=new(x,g,g,valid,return_diagnostics=True)
                self.assertTrue(torch.equal(a,b));self.assertTrue(torch.equal(da['H_after'],db['H_after']))
                if nonzero:self.assertFalse(torch.equal(db['H_before'][:,0],db['H_after'][:,0]))
                self.assertTrue(torch.equal(db['H_before'][:,1:],db['H_after'][:,1:]))
            self.assertTrue(torch.equal(old(x,spatial_disabled=True),new(x,spatial_disabled=True)))

    def test_zero_extension_exact_branch_nonzero_message(self):
        torch.manual_seed(92);a=HistorySpatialResponse(3,9);b=MessageSpatialResponse(3,9)
        z=torch.randn(1,6,3,64);c=torch.randn(1,6,3,9);e=torch.randn(3,16)
        nb=torch.tensor([[0,2,-1],[1,-1,-1],[2,0,1]]);valid=torch.ones(1,6,3,dtype=torch.bool)
        for name in ['geo','sem']:
            old=getattr(a,name);new=getattr(b,name)
            with torch.no_grad():
                for p in [old.condition[0].weight,new.condition[0].weight]:p.mul_(1.2)
            x,vx=old(z,c,e,nb,valid);y,vy=new(z,c,e,nb,valid)
            self.assertGreater(float(x.abs().sum()),0);self.assertTrue(torch.equal(x,y));self.assertTrue(torch.equal(vx,vy))

    def test_nonzero_formula_own_message_dense_and_masks(self):
        torch.manual_seed(37);s=MessageSpatialResponse(3,9)
        z=torch.randn(1,6,3,64);c=torch.randn(1,6,3,9);e=torch.randn(3,16)
        nb=torch.tensor([[0,2,-1],[1,-1,-1],[2,0,1]]);valid=torch.ones(1,6,3,dtype=torch.bool);valid[0,0,2]=False;valid[0,:,1]=False
        context=torch.cat((z,e[None,None].expand(1,6,-1,-1),c),-1)
        messages={name:dense_message(getattr(s,name),z,c,e,nb,valid) for name in ['geo','sem']}
        self.assertFalse(torch.equal(messages['geo'],messages['sem']))
        for name in ['geo','sem']:
            branch=getattr(s,name)
            with torch.no_grad():branch.Wm.copy_(torch.randn(32,64)*.025)
            cap=CaptureGELU();branch.condition[1]=cap
            m=messages[name];a=F.linear(context,branch.condition[0].weight,branch.condition[0].bias)+F.linear(m,branch.Wm)
            gamma=torch.tanh(F.linear(F.gelu(a),branch.condition[2].weight,branch.condition[2].bias))
            actual,legal=branch(z,c,e,nb,valid)
            reference=F.linear(m,branch.w0.weight)+F.linear(F.linear(m,branch.left.weight)*gamma,branch.right.weight)
            torch.testing.assert_close(cap.value,a,atol=1e-6,rtol=1e-5)
            torch.testing.assert_close(branch.condition_gamma(context,m),gamma,atol=1e-6,rtol=1e-5)
            torch.testing.assert_close(actual,reference,atol=1e-6,rtol=1e-5)
            self.assertFalse(torch.equal(gamma,branch.condition_gamma(context,messages['sem' if name=='geo' else 'geo'])))
            self.assertFalse(torch.equal(gamma,branch.condition_gamma(context,m-z)))
            empty,legal=branch(z,c,e,torch.full_like(nb,-1),valid)
            self.assertTrue(torch.equal(empty,torch.zeros_like(empty)));self.assertFalse(legal.any())
            self.assertTrue(torch.equal(actual[0,:,1],torch.zeros_like(actual[0,:,1])))

    def test_gradient_zero_output_then_nonzero_output(self):
        torch.manual_seed(31);s=MessageSpatialResponse(3,9)
        h=torch.randn(1,6,3,64,requires_grad=True);c=torch.randn(1,6,3,9);g=torch.tensor([[0,1],[1,2],[2,0]]);valid=torch.ones(1,6,3,dtype=torch.bool)
        out,_=s(h,c,g,g,valid);out.sum().backward()
        self.assertGreater(float(s.output.weight.grad.abs().sum()),0)
        for branch in [s.geo,s.sem]:
            self.assertIsNotNone(branch.Wm.grad);self.assertTrue(torch.equal(branch.Wm.grad,torch.zeros_like(branch.Wm)))
        s.zero_grad(set_to_none=True);h.grad=None
        with torch.no_grad():s.output.weight.copy_(torch.randn_like(s.output.weight)*.02)
        out,_=s(h,c,g,g,valid);out.square().sum().backward()
        for branch in [s.geo,s.sem]:
            self.assertTrue(torch.isfinite(branch.Wm.grad).all());self.assertGreater(float(branch.Wm.grad.abs().sum()),0)
        self.assertTrue(torch.isfinite(h.grad).all());self.assertGreater(float(h.grad.abs().sum()),0)

    def test_single_head_u_norm_denorm_target_mask_contract(self):
        for domain,profile,c,p,ds in [PROFILES_CASES[0],PROFILES_CASES[2]]:
            torch.manual_seed(2024);m=Chapter4MessageConditionedModel(c,p,2,domain=domain,state_profile=profile,features=sum(PROFILES[profile],[])).eval()
            native=m.temporal.model;native.head=Count(native.head);native.revin_layer=Count(native.revin_layer);m.temporal.u=Count(m.temporal.u)
            with torch.no_grad():m.spatial.output.weight.fill_(.01);m.spatial.geo.Wm.fill_(.02);m.spatial.sem.Wm.fill_(-.01)
            x=torch.randn(1,12,2,c);g=torch.tensor([[0,1],[0,1]]);valid=torch.ones(1,12,2,dtype=torch.bool)
            out,d=m(x,g,g,valid,return_diagnostics=True)
            self.assertEqual(tuple(out.shape),(1,p,2));self.assertEqual(native.head.calls,['call']);self.assertEqual(m.temporal.u.calls,['call']);self.assertEqual(native.revin_layer.calls,['norm','denorm'])
            self.assertTrue(torch.equal(d['H_before'][:,1:],d['H_after'][:,1:]))
            empty,d=m(x,g,g,torch.zeros_like(valid),return_diagnostics=True)
            self.assertTrue(torch.equal(d['H_before'],d['H_after']));self.assertTrue(torch.isfinite(empty).all())

    def test_explicit_v3_v2_v1_v10_dispatch(self):
        from ch4.worker import make_model
        t=copy.deepcopy(read(EVIDENCE/'development-plan.json')['tasks'][-1]);t['N']=2
        self.assertIs(type(make_model(t,{})),Chapter4MessageConditionedModel)
        v2=copy.deepcopy(read(PARENT/'development-plan.json')['tasks'][-1]);v2['N']=2
        self.assertIs(type(make_model(v2,{})),Chapter4HistoryStateModel)
        for name in ['ModernTCN-UV-v10','ch4_v10_pdformer_him_v1']:
            model=make_model(dict(v2,model=name),{});self.assertIs(type(model),Chapter4Model)
            self.assertEqual(model.spatial is None,name=='ModernTCN-UV-v10')

    def test_exact_parent_science_order_budgets_and_wrong_identity(self):
        p=read(EVIDENCE/'development-plan.json');parent=read(PARENT/'development-plan.json')
        self.assertTrue(validate_plan(p));self.assertTrue(validate_plan(parent))
        self.assertEqual(p['tasks'],[revision_task(t) for t in parent['tasks']])
        self.assertEqual([(t['domain'],t['H']) for t in p['tasks']],ORDER)
        self.assertEqual((len(p['tasks']),sum(t['training']['max_epochs'] for t in p['tasks']),sum(t['max_updates'] for t in p['tasks'])),(12,900,370400))
        self.assertFalse(p['execution_authorized']);self.assertEqual(p['previous_test_evaluations'],228)
        self.assertEqual(p['resource_plan']['waves'],[[t['id']] for t in p['tasks']])
        for change in ['scope','profile','msg','B','state','order','duplicate','lr','batch','time','data','prior']:
            bad=copy.deepcopy(p);t=bad['tasks'][0]
            if change=='scope':bad['scope']='m7-bd-histstate-v2-12-v1'
            elif change=='profile':t['state_profile']='PEMS'
            elif change=='msg':t['structure']['space']['message_conditioning']['bias']=True
            elif change=='B':t['structure']['space']['geo_offsets']=[0,1]
            elif change=='state':t['features'].reverse()
            elif change=='order':bad['tasks'].reverse()
            elif change=='duplicate':bad['tasks'][1]=copy.deepcopy(t)
            elif change=='lr':t['training']['lr']=.002
            elif change=='batch':t['training']['batch']=16
            elif change=='time':t['structure']['time']['G']=6
            elif change=='data':t['data_path']+='-wrong'
            else:bad['previous_test_evaluations']=240
            with self.subTest(change=change),self.assertRaises(ValueError):validate_plan(bad)
        original=read(ROOT.parent/'CH4-v10-spatial/ch4/comparison-plan.json');self.assertTrue(validate_plan(original))
        original['tasks']=original['tasks'][:12]
        with self.assertRaises(ValueError):validate_plan(original)

    def test_old_auth_draft_and_wrong_revision_rejected_before_gpu(self):
        p=read(EVIDENCE/'development-plan.json')
        with tempfile.TemporaryDirectory() as tmp:
            with patch.object(queue,'verify_gpu_allocation',side_effect=AssertionError('GPU forbidden')):
                for i,a in enumerate([dict(scope='m7-bd-histstate-v2-12-v1',review_approved=True,commit='synthetic'),dict(scope=SCOPE,review_approved=False,commit=None),dict(scope=SCOPE,review_approved=True,commit='synthetic',formal_training_authorized=True,model_revision='ch4_v10_bd_histstate_v2',test_usage='development_feedback_not_blind')]):
                    path=Path(tmp)/f'fixture-auth-{i}.json';write_new(path,a)
                    with self.assertRaises(PermissionError):queue.admission(EVIDENCE/'development-plan.json',path,online=False)

    def test_synthetic12_all_train_freeze_test_once_seal(self):
        from tests.test_ch4_supervisor import Supervisor
        c=copy.deepcopy(read(EVIDENCE/'development-plan.json'));c['fixture_only']=True
        with tempfile.TemporaryDirectory(dir=EVIDENCE.parent,prefix='m7-v3-synthetic12-') as tmp:
            base=Path(tmp);a=dict(commit='synthetic-v3-only',resource_plan=dict(global_lock=str(base/'lock'),waves=c['resource_plan']['waves']))
            write_new(base/'auth.json',a);helper=Supervisor()
            def check_all_before_seal(config,folder):
                ids=[t['id'] for t in config['tasks']]
                self.assertEqual(len(read(folder/'frozen-best.json')['tasks']),12)
                self.assertEqual((folder/'fixture-events.jsonl').read_text().splitlines(),['train '+i for i in ids]+['test '+i for i in ids])
            helper.execute(base,c,a,seal_hook=check_all_before_seal)
            f=base/'attempt';complete=read(f/'complete.json');ids=[t['id'] for t in c['tasks']]
            self.assertEqual((complete['training_tasks'],complete['formal_test_evaluations']),(12,12))
            self.assertEqual(complete['model_revision'],REVISION);self.assertEqual(complete['cumulative_ch4_test_evaluations'],240)
            self.assertEqual(complete['test_usage'],'development_feedback_not_blind');self.assertEqual(read(f/'runtime.json')['scope'],SCOPE)
            self.assertEqual(len(list((f/'claims').iterdir())),12)
            with self.assertRaises(FileExistsError):queue.claim_test(f,ids[0])
            # Persist only the small synthetic completion trace, not fixture weights/results.
            evidence=dict(fixture_only=True,complete=complete,events=(f/'fixture-events.jsonl').read_text().splitlines(),claims=12,receipts=len(list((f/'receipts').iterdir())))
            write_new(EVIDENCE/'synthetic12-evidence.json',evidence)


if __name__=='__main__':unittest.main()

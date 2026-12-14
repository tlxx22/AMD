"""Exact22 production supervisor with synthetic workers; historical references stay references."""
import copy,tempfile,unittest
from pathlib import Path
from ch4 import queue
from ch4.runtime_io import read,write_new
from ch4.bd_spec_v12 import MODELS,SCOPE,REVISION,expected_tasks
from ch4.protocol import validate_plan
from ch4.grouped_execution import checked_groups,freeze_path,verify_group_seal
from tests.test_ch4_grouped_v4 import Grouped
ROOT=Path(__file__).resolve().parents[1]
E=ROOT.parent/'amd-execution-evidence/m7/M7-BD-scaleread-v12-implementation-r1'


class GroupedV12(Grouped):
    def execute(self,base,c):
        from tests.v12_admission_fixture import execute
        execute(base,c)

    def plan(self):return read(E/'development-plan.json')

    def test_v12_exact22_science_budget_and_cached_controls(self):
        p=self.plan();parent=read(p['parent_development_plan']['path'])
        self.assertTrue(validate_plan(p));self.assertEqual(p['tasks'],expected_tasks(parent))
        self.assertEqual([len(g['task_ids']) for g in checked_groups(p)],[12,1,1,1,1,1,1,1,3])
        for i,m in enumerate(MODELS):
            tasks=[t for t in p['tasks'] if t['model']==m]
            self.assertEqual((len(tasks),sum(t['training']['max_epochs'] for t in tasks),sum(t['max_updates'] for t in tasks)),(12,900,370400) if i==0 else (5,400,155500))
        old={(t['domain'],t['H']):t for t in parent['tasks'] if t['model']=='ch4_v10_bd_pairscale_v11'}
        for t in p['tasks']:
            a=copy.deepcopy(t);b=copy.deepcopy(old[t['domain'],t['H']])
            for x in (a,b):
                for k in ('model','model_revision','id','ablation'):x.pop(k)
                x['structure'].pop('space')
            self.assertEqual(a,b)
        self.assertEqual(p['resource_plan']['waves'],[[t['id']] for t in p['tasks']]);self.assertFalse(p['execution_authorized'])
        for mode in ('duplicate','missing','group','order','scope','training','state','prior'):
            q=copy.deepcopy(p)
            if mode=='duplicate':q['tasks'][-1]=q['tasks'][0]
            elif mode=='missing':q['tasks'].pop()
            elif mode=='group':q['execution_groups'][0]['task_ids'].pop()
            elif mode=='order':q['tasks'].reverse()
            elif mode=='scope':q['scope']=parent['scope']
            elif mode=='training':q['tasks'][0]['training']['lr']=.002
            elif mode=='state':q['tasks'][-1]['state_profile']='wrong'
            elif mode=='prior':q['previous_test_evaluations']=453
            with self.assertRaises((ValueError,KeyError)):validate_plan(q)
        cache=read(p['reused_results']['path']);self.assertEqual(len(cache['cached_controls']),5)
        self.assertEqual(cache['test_evaluations_new'],0)
        self.assertFalse(set(r['task_id'] for r in cache['cached_controls'])&set(t['id'] for t in p['tasks']))

    def test_v12_dispatch_old_paths_and_AUTH_rejection(self):
        from ch4.worker import make_model
        from ch4.model import Chapter4Model
        from ch4.model_v12 import Chapter4ScaleReadModel
        from ch4.model_v11 import Chapter4PairScaleModel
        from ch4.model_v10 import Chapter4SourceLagModel
        from ch4.model_v9 import Chapter4SlotRouteModel
        from ch4.model_v8 import Chapter4CalendarReadModel
        from ch4.model_v7 import Chapter4ContextReadModel
        from ch4.model_v6 import Chapter4GlobalRouteModel
        from ch4.model_v5 import Chapter4LagReadoutModel
        from ch4.model_v4 import Chapter4ForecastConditionedModel
        from ch4.model_v3 import Chapter4MessageConditionedModel
        from ch4.model_v2 import Chapter4HistoryStateModel
        p=self.plan()
        for model in MODELS:
            t=copy.deepcopy(next(t for t in p['tasks'] if t['model']==model));t['N']=2
            self.assertIs(type(make_model(t,{})),Chapter4ScaleReadModel)
        cfg=read(p['parent_development_plan']['path'])
        for cls in (Chapter4PairScaleModel,Chapter4SourceLagModel,Chapter4SlotRouteModel,Chapter4CalendarReadModel,Chapter4ContextReadModel,Chapter4GlobalRouteModel,Chapter4LagReadoutModel,Chapter4ForecastConditionedModel,Chapter4MessageConditionedModel,Chapter4HistoryStateModel):
            t=copy.deepcopy(cfg['tasks'][0]);t['N']=2
            self.assertIs(type(make_model(t,{})),cls)
            cfg=read(cfg['parent_development_plan']['path']) if 'parent_development_plan' in cfg else cfg
        for name in ('ModernTCN-UV-v10','ch4_v10_pdformer_him_v1'):
            self.assertIs(type(make_model(dict(t,model=name),{})),Chapter4Model)
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'AUTH.fixture.json'
            write_new(path,dict(scope='m7-bd-calread-v8-with-ablations-22-v1',review_approved=True,commit='synthetic',formal_training_authorized=True))
            with self.assertRaises(PermissionError):queue.admission(E/'development-plan.json',path)

    def test_v12_full22_owned_supervisor_and_cache_no_claims(self):
        with tempfile.TemporaryDirectory(dir=E,prefix='synthetic-only-') as tmp:
            c=self.plan();c['fixture_only']=True;folder=Path(tmp)/'amd-execution-evidence/m7/fixture-package/run-v12-r1';self.execute(Path(tmp),c);self.persist(folder,'full22')
            expected=[]
            for g in c['execution_groups']:expected.extend(phase+' '+i for phase in ('train','test') for i in g['task_ids'])
            self.assertEqual((folder/'fixture-events.jsonl').read_text().splitlines(),expected)
            complete=read(folder/'complete.json');self.assertEqual((complete['training_tasks'],complete['formal_test_evaluations'],complete['cumulative_ch4_test_evaluations']),(22,22,453))
            self.assertEqual(len(list(folder.glob('train-wave-*-complete.json'))),22);self.assertEqual(len(list(folder.glob('test-wave-*-complete.json'))),22)
            from ch4.imports import sha
            pin=sha(folder/'initial-admission.json')
            for p in [folder/'owner.json',folder/'runtime.json',folder/'complete.json',folder/'manifest.json',*(folder/'receipts').glob('*.json')]:
                self.assertEqual(read(p)['initial_admission_sha256'],pin)
            self.assertTrue(all(r['initial_admission_sha256']==pin for r in read(folder/'source-ledger.json')))
            evidence=__import__('os').environ['M7_CPU_EVIDENCE']
            for p in ('owner.json','runtime.json','initial-admission.json','manifest.json','source-ledger.json'):
                (Path(evidence)/'full22'/p).write_bytes((folder/p).read_bytes())
            verify_group_seal(c,folder);self.assertEqual(len(list((folder/'claims').iterdir())),22)
            for r in read(c['reused_results']['path'])['cached_controls']:
                self.assertFalse((folder/r['task_id']).exists());self.assertFalse((folder/'claims'/(r['task_id']+'.json')).exists())
            with self.assertRaises(FileExistsError):queue.claim_test(folder,c['tasks'][0]['id'])
            with self.assertRaises(ValueError):freeze_path(c,folder,'not-a-task')
            claim=folder/'claims'/(c['tasks'][0]['id']+'.json');bad=read(claim);bad['freeze_path']='groups/g09-PEMS08/frozen-best.json'
            import json
            claim.write_text(json.dumps(bad))
            with self.assertRaisesRegex(ValueError,'group claim'):verify_group_seal(c,folder)

    def test_v12_failure_stops_after_completed_group(self):
        with tempfile.TemporaryDirectory(dir=E,prefix='synthetic-only-') as tmp:
            c=self.plan();c['fixture_only']=True;c['tasks'][12]['synthetic_fail']=True;folder=Path(tmp)/'amd-execution-evidence/m7/fixture-package/run-v12-r1'
            with self.assertRaisesRegex(RuntimeError,'technical failure'):self.execute(Path(tmp),c)
            self.persist(folder,'failure-after-Urban12')
            self.assertTrue((folder/'groups/g01-UrbanEV/complete.json').exists());self.assertEqual(len(list((folder/'claims').iterdir())),12)
            self.assertFalse((folder/c['tasks'][13]['id']).exists());self.assertFalse((folder/'complete.json').exists())
            fail=read(folder/'failure.json');self.assertTrue(fail['all_workers_exit_confirmed']);self.assertGreater(fail['supervisor_elapsed_seconds'],0)
            fr=read(folder/'failures'/(c['tasks'][12]['id']+'-train.json'));self.assertEqual(fr['completed_updates'],1);self.assertEqual(fr['returncode'],1)

    def test_v12_public_blob_arm_offline_drift_refusal(self):
        import os,subprocess
        from unittest.mock import patch
        from ch4.public_review_v10 import DOCUMENTS,initial_review,verify_local
        from ch4.imports import sha
        with tempfile.TemporaryDirectory() as tmp:
            base=Path(tmp);docs=base/'docs';docs.mkdir()
            def git(*args):
                return subprocess.check_output(['git','-C',str(docs),'-c','user.email=fixture@example.invalid',
                    '-c','user.name=fixture','-c','commit.gpgsign=false',*args],stderr=subprocess.PIPE).decode().strip()
            git('init');git('symbolic-ref','HEAD','refs/heads/thesis-docs')
            for n in DOCUMENTS:
                p=docs/n;p.parent.mkdir(exist_ok=True);p.write_text('fixture contract\n')
            git('add','--',*DOCUMENTS);git('commit','-qm','fixture')
            review=dict(commit=git('rev-parse','HEAD'),sha256={n:sha(docs/n) for n in DOCUMENTS})
            cfg=dict(scope=SCOPE,tasks=[dict(id='fixture')]);cfgpath=base/'config.json';write_new(cfgpath,cfg)
            auth=dict(commit='fixture-code',task_ids=['fixture'],public_document_review=review)
            ap=base/'AUTH.fixture.json';write_new(ap,auth)
            auth['attempt_path']=str(base);cfgpath.rename(base/'development-plan.json')
            cfgpath=base/'development-plan.json';ap.unlink();ap=base/'AUTH.json';write_new(ap,auth)
            from ch4 import public_review_v10 as review
            self.addCleanup(patch.stopall)
            patch.object(review,'PUBLIC_ROOT',docs).start()
            package=base;run=package/'run-v12-r1';run.mkdir()
            auth['attempt_path']=str(run);ap.unlink();write_new(ap,auth);write_new(run/'config.json',cfg)
            patch.object(review,'PACKAGE_V12',package).start()
            make_review=lambda:initial_review(cfg,auth,sha(cfgpath),sha(ap),dict(branch='fixture'))
            receipt=make_review()
            base=run
            anchor=base/'initial-admission.json'
            runtime=dict(commit='fixture-code',config_sha256=sha(cfgpath),auth_sha256=sha(ap),auth_path=str(ap))
            with self.assertRaises(PermissionError):verify_local(base,cfg,runtime,runtime.get('initial_admission_sha256'))
            write_new(anchor,receipt);runtime['initial_admission_sha256']=sha(anchor)
            (docs/DOCUMENTS[0]).write_text('changed scientific scope\n')
            git('add','--',DOCUMENTS[0]);git('commit','-qm','incompatible scope')
            with self.assertRaises(PermissionError):make_review()
            with patch.dict(os.environ,{'GIT_SSH_COMMAND':'false','SSH_AUTH_SOCK':'/missing'}),patch('subprocess.check_output',side_effect=AssertionError('network or Git read in continuation')):
                verify_local(base,cfg,runtime,runtime.get('initial_admission_sha256'))
                for key in ('commit','config_sha256','auth_sha256','initial_admission_sha256'):
                    with self.assertRaises(PermissionError):verify_local(base,cfg,dict(runtime,**{key:'wrong'}),sha(anchor))
                cfgpath.write_text('{}')
                with self.assertRaises(PermissionError):verify_local(base,cfg,runtime,runtime.get('initial_admission_sha256'))

    def test_v12_pre_worker_code_drift_and_old_scope(self):
        import os
        from unittest.mock import patch
        from ch4.imports import sha
        from ch4.runtime_io import proc_start
        previous=read(self.plan()['parent_development_plan']['path'])
        self.assertTrue(validate_plan(previous))
        with tempfile.TemporaryDirectory() as tmp:
            from tests.v12_admission_fixture import fixture
            from ch4 import public_review_v10 as review
            c=self.plan();c['fixture_only']=True
            with fixture(Path(tmp),c) as (cfg,auth,root,pair):
                _,admitted=queue.admission(cfg,auth,folder=root,expected=pair)
                root.mkdir();(root/'config.json').write_bytes(cfg.read_bytes())
                rec=admitted['_public_receipt'];write_new(root/'initial-admission.json',rec)
                anchor=sha(root/'initial-admission.json')
                runtime=dict(commit=rec['commit'],config_sha256=pair[0],auth_sha256=pair[1],auth_path=str(auth),initial_admission_sha256=anchor)
                write_new(root/'runtime.json',runtime)
                write_new(root/'owner.json',dict(pid=os.getppid(),start=proc_start(os.getppid()),runtime_sha256=sha(root/'runtime.json'),initial_admission_sha256=anchor))
                code=queue.ROOT
                from tests.v12_admission_fixture import git
                stored=(root/'initial-admission.json').read_bytes()
                (root/'initial-admission.json').unlink()
                with self.assertRaises(PermissionError):queue._worker(root,'fixture','test',anchor)
                (root/'initial-admission.json').write_bytes(stored+b' ')
                with self.assertRaises(PermissionError):queue._worker(root,'fixture','test',anchor)
                (root/'initial-admission.json').write_bytes(stored)
                raw=(root/'runtime.json').read_bytes();(root/'runtime.json').write_bytes(raw+b' ')
                with self.assertRaises(PermissionError):queue._worker(root,'fixture','test',anchor)
                (root/'runtime.json').write_bytes(raw)
                self.assertFalse((root/'claims').exists())
                (code/'dirty').touch()
                with self.assertRaisesRegex(PermissionError,'code identity'):queue._worker(root,'fixture','train',anchor)
                git(code,'add','dirty');git(code,'commit','-qm','fixture changed HEAD')
                with self.assertRaisesRegex(PermissionError,'code identity'):queue._worker(root,'fixture','train',anchor)

    def test_v12_rejects_swapped_inputs_before_and_during_arm(self):
        from unittest.mock import patch
        from tests.v12_admission_fixture import fixture
        for name in ('config','auth'):
            for when in ('launch','publication'):
                with self.subTest(name=name,when=when),tempfile.TemporaryDirectory() as tmp:
                    c=self.plan();c['fixture_only']=True
                    with fixture(Path(tmp),c) as (cfg,ap,folder,pair):
                        path=cfg if name=='config' else ap
                        def drift(*args):
                            path.write_bytes(path.read_bytes()+b' ');return {}
                        if when=='launch':drift()
                        with patch.object(queue,'verify_gpu_allocation',side_effect=drift),self.assertRaisesRegex(PermissionError,'input'):
                            queue.supervise(cfg,ap,folder,pair)
                        for n in ('initial-admission.json','claims','receipts','fixture-events.jsonl'):
                            self.assertFalse((folder/n).exists())

    def test_v12_queue_directory_reuse_and_online_rejection(self):
        from tests.v12_admission_fixture import fixture
        import subprocess
        with tempfile.TemporaryDirectory() as tmp:
            base=Path(tmp);c=self.plan();c['fixture_only']=True
            with fixture(base,c) as (cfg,ap,folder,pair):
                other=folder.with_name('other')
                with self.assertRaisesRegex(PermissionError,'sole attempt'):queue.supervise(cfg,ap,other,pair)
                self.assertFalse(other.exists())
                folder.mkdir()
                with self.assertRaises(FileExistsError):queue.supervise(cfg,ap,folder,pair)
                self.assertEqual(list(folder.iterdir()),[])
                folder.rmdir();(base/'origin.git').rename(base/'offline.git')
                with self.assertRaises(subprocess.CalledProcessError):queue.supervise(cfg,ap,folder,pair)
                self.assertFalse(folder.exists())

    def test_v12_final_publish_rechecks_code_sources_and_owner(self):
        from tests.v12_admission_fixture import execute
        for kind in ('source','code','owner'):
            with self.subTest(kind=kind),tempfile.TemporaryDirectory() as tmp:
                base=Path(tmp);c=self.plan();c['fixture_only']=True
                def drift(base,folder):
                    if kind=='source':(base/'source.txt').write_text('changed after last worker')
                    elif kind=='code':(base/'code'/'dirty').touch()
                    else:(folder/'owner.json').write_text('{"pid":-1}')
                with self.assertRaisesRegex(PermissionError,{'source':'bound bytes changed','code':'code identity','owner':'owner/runtime drift'}[kind]):
                    execute(base,c,drift)
                folder=base/'amd-execution-evidence/m7/fixture-package/run-v12-r1'
                self.assertTrue((folder/'failure.json').is_file());self.assertFalse((folder/'complete.json').exists())
                self.assertEqual(len(list((folder/'receipts').iterdir())),44)

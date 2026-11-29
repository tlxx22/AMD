"""Exact32 plan and real owned supervisor with tiny synthetic subprocess payloads."""
import copy,contextlib,json,os,subprocess,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
from ch4 import queue,reporting
from ch4.runtime_io import read,write_new
from ch4.imports import sha
from ch4.bd_spec_v4 import MODELS,SCOPE,REVISION,expected_tasks,groups_for
from ch4.protocol import validate_plan
from ch4.grouped_execution import checked_groups,freeze_path,verify_group_seal
ROOT=Path(__file__).resolve().parents[1]
E=ROOT.parent/'amd-execution-evidence/m7/M7-BD-forecastcond-v4-implementation-r1'


class Grouped(unittest.TestCase):
    def plan(self):return read(E/'development-plan.json')

    def test_exact_plan_science_budget_and_rejections(self):
        p=self.plan();self.assertTrue(validate_plan(p));self.assertEqual(p['tasks'],expected_tasks(read(p['parent_development_plan']['path']),read(p['parent_comparison_plan']['path'])))
        self.assertEqual([len(g['task_ids']) for g in checked_groups(p)],[20,1,1,1,1,1,1,1,5])
        for i,m in enumerate(MLS:=list(MODELS)):
            tasks=[t for t in p['tasks'] if t['model']==m]
            self.assertEqual((len(tasks),sum(t['training']['max_epochs'] for t in tasks),sum(t['max_updates'] for t in tasks)),(12,900,370400) if i==0 else (5,400,155500))
        self.assertEqual(sum(t['max_updates'] for t in p['tasks']),992400)
        self.assertEqual(p['resource_plan']['waves'],[[t['id']] for t in p['tasks']]);self.assertFalse(p['execution_authorized'])
        for mode in ('duplicate','missing','group','order','scope','training','state','prior'):
            q=copy.deepcopy(p)
            if mode=='duplicate':q['tasks'][-1]=q['tasks'][0]
            elif mode=='missing':q['tasks'].pop()
            elif mode=='group':q['execution_groups'][0]['task_ids'].pop()
            elif mode=='order':q['tasks'].reverse()
            elif mode=='scope':q['scope']='m7-bd-msgcond-v3-12-v1'
            elif mode=='training':q['tasks'][0]['training']['lr']=.002
            elif mode=='state':q['tasks'][-1]['state_profile']='PEMS'
            elif mode=='prior':q['previous_test_evaluations']=272
            with self.assertRaises((ValueError,KeyError)):validate_plan(q)
        reused=read(p['reused_results']['path']);self.assertEqual(reused['test_evaluations_new'],0);self.assertEqual(len(reused['entries']),216)

    def test_exact_dispatch_and_old_AUTH_refusal(self):
        from ch4.worker import make_model
        from ch4.model import Chapter4Model
        from ch4.model_v2 import Chapter4HistoryStateModel
        from ch4.model_v3 import Chapter4MessageConditionedModel
        from ch4.model_v4 import Chapter4ForecastConditionedModel
        from ch4.model_v1_ablations import Chapter4V1Ablation
        p=self.plan()
        for model in MODELS:
            t=copy.deepcopy(next(t for t in p['tasks'] if t['model']==model));t['N']=2
            self.assertIs(type(make_model(t,{})),Chapter4ForecastConditionedModel if model in MODELS[:3] else Chapter4V1Ablation)
        v3=read(p['parent_development_plan']['path']);v2=read(v3['parent_development_plan']['path'])
        for cfg,cls in ((v3,Chapter4MessageConditionedModel),(v2,Chapter4HistoryStateModel)):
            t=copy.deepcopy(cfg['tasks'][0]);t['N']=2;self.assertIs(type(make_model(t,{})),cls)
        for name in ('ModernTCN-UV-v10','ch4_v10_pdformer_him_v1'):
            t=dict(v2['tasks'][0],N=2,model=name);self.assertIs(type(make_model(t,{})),Chapter4Model)
        with tempfile.TemporaryDirectory() as tmp:
            f=Path(tmp)/'oldAUTH.json';write_new(f,dict(scope=v3['scope'],review_approved=True,commit='synthetic',formal_training_authorized=True))
            with self.assertRaises(PermissionError):queue.admission(E/'development-plan.json',f)

    def execute(self,base,c):
        auth=dict(commit='synthetic-only',resource_plan=dict(c['resource_plan'],global_lock=str(base/'fixture.lock')))
        write_new(base/'AUTH.fixture.json',auth);real=subprocess.Popen
        def popen(command,**kwargs):
            cmd=list(command)
            if 'ch4.queue' in cmd:cmd[cmd.index('ch4.queue')]='tests.ch4_grouped_synthetic_worker'
            return real(cmd,**kwargs)
        with patch.object(queue,'admission',return_value=(c,auth)),patch.object(queue.subprocess,'Popen',side_effect=popen),patch.object(queue,'PROCESS_POLL_SECONDS',.01),patch.object(reporting,'validate_plan',side_effect=lambda x:self.assertTrue(x['fixture_only'])):
            try:queue.supervise(base/'unused.json',base/'AUTH.fixture.json',base/'attempt-fixture')
            except BaseException:
                self.persist(base/'attempt-fixture','caught-'+base.name)
                raise

    def persist(self,folder,label):
        destination=Path(os.environ['M7_CPU_EVIDENCE'])/label;destination.mkdir()
        for category in ('failures','lifecycles'):
            for item in (folder/category).glob('*.json'):
                target=destination/category/item.name;target.parent.mkdir(exist_ok=True);target.write_bytes(item.read_bytes())
        names=['fixture-events.jsonl','complete.json','failure.json','frozen-best.json']
        for name in names:
            p=folder/name
            if p.exists():(destination/name).write_bytes(p.read_bytes())
        for p in (folder/'logs').glob('*'):
            if p.stat().st_size:(destination/p.name).write_bytes(p.read_bytes())
        write_new(destination/'fixture-boundary.json',dict(synthetic_only=True,real_test_evaluations=0,temporary_source=str(folder),receipt_count=len(list((folder/'receipts').iterdir())),claims=len(list((folder/'claims').iterdir()))))

    def test_full32_owned_supervisor_group_freeze_test_seal(self):
        with tempfile.TemporaryDirectory(dir=E,prefix='synthetic-only-') as tmp:
            c=self.plan();c['fixture_only']=True;folder=Path(tmp)/'attempt-fixture';self.execute(Path(tmp),c);self.persist(folder,'full32')
            events=(folder/'fixture-events.jsonl').read_text().splitlines();expected=[]
            for g in c['execution_groups']:expected.extend(phase+' '+i for phase in ('train','test') for i in g['task_ids'])
            self.assertEqual(events,expected);complete=read(folder/'complete.json')
            self.assertEqual((complete['training_tasks'],complete['formal_test_evaluations'],complete['cumulative_ch4_test_evaluations']),(32,32,272))
            self.assertEqual(len(list(folder.glob('train-wave-*-complete.json'))),32);self.assertEqual(len(list(folder.glob('test-wave-*-complete.json'))),32)
            verify_group_seal(c,folder)
            self.assertEqual(len(list((folder/'claims').iterdir())),32)
            with self.assertRaises(FileExistsError):queue.claim_test(folder,c['tasks'][0]['id'])
            with self.assertRaises(ValueError):freeze_path(c,folder,'not-a-task')
            # Wrong group reference cannot be accepted, even with all tasks finished.
            claim=folder/'claims'/(c['tasks'][0]['id']+'.json');bad=read(claim);bad['freeze_path']='groups/g09-PEMS08/frozen-best.json';claim.write_text(json.dumps(bad))
            with self.assertRaisesRegex(ValueError,'group claim'):verify_group_seal(c,folder)

    def test_failure_after_completed_group_stops_later_and_preserves_cost(self):
        with tempfile.TemporaryDirectory(dir=E,prefix='synthetic-only-') as tmp:
            c=self.plan();c['fixture_only']=True;c['tasks'][20]['synthetic_fail']=True;folder=Path(tmp)/'attempt-fixture'
            with self.assertRaisesRegex(RuntimeError,'technical failure'):self.execute(Path(tmp),c)
            self.persist(folder,'failure-after-Urban')
            self.assertTrue((folder/'groups/g01-UrbanEV/complete.json').exists());self.assertEqual(len(list((folder/'claims').iterdir())),20)
            self.assertFalse((folder/c['tasks'][21]['id']).exists());self.assertFalse((folder/'complete.json').exists())
            fail=read(folder/'failure.json');self.assertTrue(fail['all_workers_exit_confirmed']);self.assertGreater(fail['supervisor_elapsed_seconds'],0)
            fr=read(folder/'failures'/(c['tasks'][20]['id']+'-train.json'));self.assertEqual(fr['completed_updates'],1);self.assertEqual(fr['returncode'],1)

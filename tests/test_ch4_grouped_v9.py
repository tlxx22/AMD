"""Exact22 production supervisor with synthetic workers; historical references stay references."""
import copy,tempfile,unittest
from pathlib import Path
from ch4 import queue
from ch4.runtime_io import read,write_new
from ch4.bd_spec_v9 import MODELS,SCOPE,REVISION,expected_tasks
from ch4.protocol import validate_plan
from ch4.grouped_execution import checked_groups,freeze_path,verify_group_seal
from tests.test_ch4_grouped_v4 import Grouped
ROOT=Path(__file__).resolve().parents[1]
E=ROOT.parent/'amd-execution-evidence/m7/M7-BD-slotroute-v9-implementation-r1'


class GroupedV9(Grouped):
    def plan(self):return read(E/'development-plan.json')

    def test_v9_exact22_science_budget_and_cached_controls(self):
        p=self.plan();parent=read(p['parent_development_plan']['path'])
        self.assertTrue(validate_plan(p));self.assertEqual(p['tasks'],expected_tasks(parent))
        self.assertEqual([len(g['task_ids']) for g in checked_groups(p)],[12,1,1,1,1,1,1,1,3])
        for i,m in enumerate(MODELS):
            tasks=[t for t in p['tasks'] if t['model']==m]
            self.assertEqual((len(tasks),sum(t['training']['max_epochs'] for t in tasks),sum(t['max_updates'] for t in tasks)),(12,900,370400) if i==0 else (5,400,155500))
        old={(t['domain'],t['H']):t for t in parent['tasks'] if t['model']=='ch4_v10_bd_calread_v8'}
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
            elif mode=='prior':q['previous_test_evaluations']=387
            with self.assertRaises((ValueError,KeyError)):validate_plan(q)
        cache=read(p['reused_results']['path']);self.assertEqual(len(cache['cached_controls']),5)
        self.assertEqual(cache['test_evaluations_new'],0)
        self.assertFalse(set(r['task_id'] for r in cache['cached_controls'])&set(t['id'] for t in p['tasks']))

    def test_v9_dispatch_old_paths_and_AUTH_rejection(self):
        from ch4.worker import make_model
        from ch4.model import Chapter4Model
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
            self.assertIs(type(make_model(t,{})),Chapter4SlotRouteModel)
        cfg=read(p['parent_development_plan']['path'])
        for cls in (Chapter4CalendarReadModel,Chapter4ContextReadModel,Chapter4GlobalRouteModel,Chapter4LagReadoutModel,Chapter4ForecastConditionedModel,Chapter4MessageConditionedModel,Chapter4HistoryStateModel):
            t=copy.deepcopy(cfg['tasks'][0]);t['N']=2
            self.assertIs(type(make_model(t,{})),cls)
            cfg=read(cfg['parent_development_plan']['path']) if 'parent_development_plan' in cfg else cfg
        for name in ('ModernTCN-UV-v10','ch4_v10_pdformer_him_v1'):
            self.assertIs(type(make_model(dict(t,model=name),{})),Chapter4Model)
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'AUTH.fixture.json'
            write_new(path,dict(scope='m7-bd-calread-v8-with-ablations-22-v1',review_approved=True,commit='synthetic',formal_training_authorized=True))
            with self.assertRaises(PermissionError):queue.admission(E/'development-plan.json',path)

    def test_v9_full22_owned_supervisor_and_cache_no_claims(self):
        with tempfile.TemporaryDirectory(dir=E,prefix='synthetic-only-') as tmp:
            c=self.plan();c['fixture_only']=True;folder=Path(tmp)/'attempt-fixture';self.execute(Path(tmp),c);self.persist(folder,'full22')
            expected=[]
            for g in c['execution_groups']:expected.extend(phase+' '+i for phase in ('train','test') for i in g['task_ids'])
            self.assertEqual((folder/'fixture-events.jsonl').read_text().splitlines(),expected)
            complete=read(folder/'complete.json');self.assertEqual((complete['training_tasks'],complete['formal_test_evaluations'],complete['cumulative_ch4_test_evaluations']),(22,22,387))
            self.assertEqual(len(list(folder.glob('train-wave-*-complete.json'))),22);self.assertEqual(len(list(folder.glob('test-wave-*-complete.json'))),22)
            verify_group_seal(c,folder);self.assertEqual(len(list((folder/'claims').iterdir())),22)
            for r in read(c['reused_results']['path'])['cached_controls']:
                self.assertFalse((folder/r['task_id']).exists());self.assertFalse((folder/'claims'/(r['task_id']+'.json')).exists())
            with self.assertRaises(FileExistsError):queue.claim_test(folder,c['tasks'][0]['id'])
            with self.assertRaises(ValueError):freeze_path(c,folder,'not-a-task')
            claim=folder/'claims'/(c['tasks'][0]['id']+'.json');bad=read(claim);bad['freeze_path']='groups/g09-PEMS08/frozen-best.json'
            import json
            claim.write_text(json.dumps(bad))
            with self.assertRaisesRegex(ValueError,'group claim'):verify_group_seal(c,folder)

    def test_v9_failure_stops_after_completed_group(self):
        with tempfile.TemporaryDirectory(dir=E,prefix='synthetic-only-') as tmp:
            c=self.plan();c['fixture_only']=True;c['tasks'][12]['synthetic_fail']=True;folder=Path(tmp)/'attempt-fixture'
            with self.assertRaisesRegex(RuntimeError,'technical failure'):self.execute(Path(tmp),c)
            self.persist(folder,'failure-after-Urban12')
            self.assertTrue((folder/'groups/g01-UrbanEV/complete.json').exists());self.assertEqual(len(list((folder/'claims').iterdir())),12)
            self.assertFalse((folder/c['tasks'][13]['id']).exists());self.assertFalse((folder/'complete.json').exists())
            fail=read(folder/'failure.json');self.assertTrue(fail['all_workers_exit_confirmed']);self.assertGreater(fail['supervisor_elapsed_seconds'],0)
            fr=read(folder/'failures'/(c['tasks'][12]['id']+'-train.json'));self.assertEqual(fr['completed_updates'],1);self.assertEqual(fr['returncode'],1)

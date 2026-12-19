"""Exact22 production supervisor with synthetic workers; historical references stay references."""
import copy,tempfile,unittest
from pathlib import Path
from ch4 import queue
from ch4.runtime_io import read,write_new
from ch4.bd_spec_v17 import MODELS,SCOPE,REVISION,expected_tasks
from ch4.protocol import validate_plan
from ch4.grouped_execution import checked_groups,freeze_path,verify_group_seal
from tests.test_ch4_grouped_v4 import Grouped
ROOT=Path(__file__).resolve().parents[1]
E=ROOT.parent/'amd-execution-evidence/m7/M7-BD-innerpair-v17-implementation-r1'


class I17(unittest.TestCase):
    persist = Grouped.persist

    def execute(self,base,c):
        from tests.v17_admission_fixture import execute
        execute(base,c)

    def plan(self):return read(E/'development-plan.json')

    def test_12(self):
        self.ledger()
        self.success()

    def test_13(self):
        self.blockers()

    def ledger(self):
        p=self.plan();parent=read(p['parent_development_plan']['path'])
        self.assertTrue(validate_plan(p));self.assertEqual(p['tasks'],expected_tasks(parent))
        self.assertEqual([len(g['task_ids']) for g in checked_groups(p)],[12,1,1,1,1,1,1,1,3])
        for i,m in enumerate(MODELS):
            tasks=[t for t in p['tasks'] if t['model']==m]
            self.assertEqual((len(tasks),sum(t['training']['max_epochs'] for t in tasks),sum(t['max_updates'] for t in tasks)),(12,900,370400) if i==0 else (5,400,155500))
        old={(t['domain'],t['H']):t for t in parent['tasks'] if t['model']=='ch4_v10_bd_nullread_v16'}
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
            elif mode=='prior':q['previous_test_evaluations']=487
            with self.assertRaises((ValueError,KeyError)):validate_plan(q)
        from ch4.bd_spec_v17 import cached_rows
        rows = cached_rows(p)
        self.assertEqual(len(rows),5)
        self.assertEqual(len({x['task_id'] for x in rows} | {x['id'] for x in p['tasks']}),27)
        for x in rows:
            self.assertEqual(x['model'], x['scientific_task']['model'])
        q=copy.deepcopy(p)
        q['reused_results']['sha256']='0'*64
        with self.assertRaisesRegex(ValueError,'cache source'):validate_plan(q)
        self.assertEqual(len(set(t['id'] for t in p['tasks'])),22)

    def success(self):
        with tempfile.TemporaryDirectory(prefix='synthetic-only-') as tmp:
            c=self.plan();c['fixture_only']=True;folder=Path(tmp)/'amd-execution-evidence/m7/fixture-package/run-v17-r1';self.execute(Path(tmp),c);self.persist(folder,'full22')
            expected=[]
            for g in c['execution_groups']:expected.extend(phase+' '+i for phase in ('train','test') for i in g['task_ids'])
            self.assertEqual((folder/'fixture-events.jsonl').read_text().splitlines(),expected)
            complete=read(folder/'complete.json');self.assertEqual((complete['training_tasks'],complete['formal_test_evaluations'],complete['cumulative_ch4_test_evaluations']),(22,22,549))
            self.assertEqual(len(list(folder.glob('train-wave-*-complete.json'))),22);self.assertEqual(len(list(folder.glob('test-wave-*-complete.json'))),22)
            from ch4.imports import sha
            pin=sha(folder/'initial-admission.json')
            for p in [folder/'owner.json',folder/'runtime.json',folder/'complete.json',folder/'manifest.json',*(folder/'receipts').glob('*.json')]:
                self.assertEqual(read(p)['initial_admission_sha256'],pin)
            self.assertTrue(all(r['initial_admission_sha256']==pin for r in read(folder/'source-ledger.json')))
            evidence=__import__('os').environ['M7_CPU_EVIDENCE']
            for p in ('owner.json','runtime.json','initial-admission.json','manifest.json','source-ledger.json'):
                (Path(evidence)/'full22'/p).write_bytes((folder/p).read_bytes())
            logical=read(folder/'logical-results.json')
            self.assertEqual(logical['initial_admission_sha256'],pin)
            self.assertEqual(logical['fresh'],read(folder/'source-ledger.json'))
            self.assertEqual(len(logical['fresh']),22)
            cached={x['task_id'] for x in logical['cached_controls']}
            self.assertEqual(len(cached),5)
            self.assertFalse(any((folder/n).exists() or (folder/'claims'/(n+'.json')).exists() for n in cached))
            self.assertIn('logical-results.json',read(folder/'manifest.json')['files'])
            verify_group_seal(c,folder);self.assertEqual(len(list((folder/'claims').iterdir())),22)
            with self.assertRaises(FileExistsError):queue.claim_test(folder,c['tasks'][0]['id'])
            with self.assertRaises(ValueError):freeze_path(c,folder,'not-a-task')
            claim=folder/'claims'/(c['tasks'][0]['id']+'.json');bad=read(claim);bad['freeze_path']='groups/g09-PEMS08/frozen-best.json'
            import json
            claim.write_text(json.dumps(bad))
            with self.assertRaisesRegex(ValueError,'group claim'):verify_group_seal(c,folder)

    def blockers(self):
        with tempfile.TemporaryDirectory(prefix='synthetic-only-') as tmp:
            c=self.plan();c['fixture_only']=True;c['tasks'][12]['synthetic_fail']=True;folder=Path(tmp)/'amd-execution-evidence/m7/fixture-package/run-v17-r1'
            with self.assertRaisesRegex(RuntimeError,'technical failure'):self.execute(Path(tmp),c)
            self.persist(folder,'failure-after-Urban12')
            self.assertTrue((folder/'groups/g01-UrbanEV/complete.json').exists());self.assertEqual(len(list((folder/'claims').iterdir())),12)
            self.assertFalse((folder/c['tasks'][13]['id']).exists());self.assertFalse((folder/'complete.json').exists())
            fail=read(folder/'failure.json');self.assertTrue(fail['all_workers_exit_confirmed']);self.assertGreater(fail['supervisor_elapsed_seconds'],0)
            fr=read(folder/'failures'/(c['tasks'][12]['id']+'-train.json'));self.assertEqual(fr['completed_updates'],1);self.assertEqual(fr['returncode'],1)


        for kind in ('drift','corrupt'):
            self._drift(kind)

    def _drift(self, kind):
        with tempfile.TemporaryDirectory() as tmp:
            c = dict(self.plan(), fixture_only=True, **{'synthetic_'+kind:True})
            folder = Path(tmp)/'amd-execution-evidence/m7/fixture-package/run-v17-r1'
            with self.assertRaisesRegex(RuntimeError, 'technical failure'):
                self.execute(Path(tmp), c)
            self.persist(folder, kind)
            self.assertTrue((Path(tmp)/'offline.git').exists())
            self.assertFalse(list((folder/'claims').glob('*.json')))
            self.assertFalse((folder/'complete.json').exists())
            self.assertFalse((folder/'fixture-events.jsonl').exists())
            self.assertIn('source.txt' if kind=='drift' else 'admission', next((folder/'logs').glob('*.log')).read_text())

    def test_14(self):
        import ast, os, sys
        from ch4.imports import sha
        from unittest.mock import patch
        p=self.plan()
        static=read(E/'launcher-static-check.json')
        for n,digest in static['files'].items():
            self.assertEqual(sha(E/n),digest)
        self.assertTrue(static['bash_n'] and static['python_ast'] and not static['actual_execution'])
        self.assertEqual(static['sole_attempt'],str(E/'run-v17-r1'))
        for n in ('launch.sh','formal_start.py','OPERATIONS.md'):
            data=(E/n).read_text()
            for token in (SCOPE, REVISION, 'run-v17-r1', sys.executable):
                self.assertIn(token,data)
        operations=(E/'OPERATIONS.md').read_text()
        self.assertIn(p['resource_plan']['visible_devices'],operations)
        self.assertIn(p['tasks'][0]['id'],operations)
        formal=(E/'formal_start.py').read_text()
        for token in ('--config-sha','--auth-sha',str(ROOT),'ch4.queue'):
            self.assertIn(token,formal)
        worker=(ROOT/'ch4/worker.py').read_text()
        self.assertIn('from .model_v17 import observed_validation',worker)
        self.assertIn('return Chapter4InnerPairModel(',worker)
        tree=ast.parse((ROOT/'ch4/queue.py').read_text())
        admission=next(x for x in tree.body if getattr(x,'name',None)=='admission')
        calls={ast.unparse(n.func) for n in ast.walk(admission) if isinstance(n,ast.Call)}
        self.assertIn('verify_gpu_allocation',calls)
        self.assertFalse(calls & {'make_model','predict','evaluate','start','run'})
        with tempfile.TemporaryDirectory() as tmp:
            folder=Path(tmp)
            write_new(folder/'runtime.json',{'synthetic':True})
            owner=dict(pid=os.getpid(),start=queue.proc_start(os.getpid()),runtime_sha256=sha(folder/'runtime.json'))
            write_new(folder/'owner.json',owner)
            with patch.object(queue,'proc_start',return_value='different'):
                with self.assertRaises(PermissionError):queue.owned_stop(folder)
            self.assertFalse((folder/'STOP').exists())
            queue.owned_stop(folder)
            self.assertEqual(read(folder/'STOP')['owner'],owner)

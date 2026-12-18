"""Exact18 production supervisor with synthetic workers; historical references stay references."""
import copy,tempfile,unittest
from pathlib import Path
from ch4 import queue
from ch4.runtime_io import read,write_new
from ch4.bd_spec_v16 import MODELS,SCOPE,REVISION,expected_tasks
from ch4.protocol import validate_plan
from ch4.grouped_execution import checked_groups,freeze_path,verify_group_seal
from tests.test_ch4_grouped_v4 import Grouped
ROOT=Path(__file__).resolve().parents[1]
E=ROOT.parent/'amd-execution-evidence/m7/M7-BD-nullread-v16-implementation-r1'


class I16(unittest.TestCase):
    persist = Grouped.persist

    def execute(self,base,c):
        from tests.v16_admission_fixture import execute
        execute(base,c)

    def plan(self):return read(E/'development-plan.json')

    def test_12(self):
        self.ledger()
        self.success()
        self.blockers()

    def ledger(self):
        p=self.plan();parent=read(p['parent_development_plan']['path'])
        self.assertTrue(validate_plan(p));self.assertEqual(p['tasks'],expected_tasks(parent))
        self.assertEqual([len(g['task_ids']) for g in checked_groups(p)],[8,1,1,1,1,1,1,1,3])
        for i,m in enumerate(MODELS):
            tasks=[t for t in p['tasks'] if t['model']==m]
            self.assertEqual((len(tasks),sum(t['training']['max_epochs'] for t in tasks),sum(t['max_updates'] for t in tasks)),(12,900,370400) if i==0 else (5,400,155500) if i==1 else (1,200,133800))
        old={(t['domain'],t['H']):t for t in parent['tasks'] if t['model']=='ch4_v10_bd_messagegate_v15'}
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
        from ch4.bd_spec_v16 import cached_rows
        rows = cached_rows(p)
        self.assertEqual(len(rows),10)
        self.assertEqual(len({x['task_id'] for x in rows} | {x['id'] for x in p['tasks']}),28)
        for x in rows:
            self.assertEqual(x['model'], x['scientific_task']['model'])
        q=copy.deepcopy(p)
        q['reused_results']['sha256']='0'*64
        with self.assertRaisesRegex(ValueError,'cache source'):validate_plan(q)
        self.assertEqual(len(set(t['id'] for t in p['tasks'])),18)

    def success(self):
        with tempfile.TemporaryDirectory(prefix='synthetic-only-') as tmp:
            c=self.plan();c['fixture_only']=True;folder=Path(tmp)/'amd-execution-evidence/m7/fixture-package/run-v16-r1';self.execute(Path(tmp),c);self.persist(folder,'full18')
            expected=[]
            for g in c['execution_groups']:expected.extend(phase+' '+i for phase in ('train','test') for i in g['task_ids'])
            self.assertEqual((folder/'fixture-events.jsonl').read_text().splitlines(),expected)
            complete=read(folder/'complete.json');self.assertEqual((complete['training_tasks'],complete['formal_test_evaluations'],complete['cumulative_ch4_test_evaluations']),(18,18,527))
            self.assertEqual(len(list(folder.glob('train-wave-*-complete.json'))),18);self.assertEqual(len(list(folder.glob('test-wave-*-complete.json'))),18)
            from ch4.imports import sha
            pin=sha(folder/'initial-admission.json')
            for p in [folder/'owner.json',folder/'runtime.json',folder/'complete.json',folder/'manifest.json',*(folder/'receipts').glob('*.json')]:
                self.assertEqual(read(p)['initial_admission_sha256'],pin)
            self.assertTrue(all(r['initial_admission_sha256']==pin for r in read(folder/'source-ledger.json')))
            evidence=__import__('os').environ['M7_CPU_EVIDENCE']
            for p in ('owner.json','runtime.json','initial-admission.json','manifest.json','source-ledger.json'):
                (Path(evidence)/'full18'/p).write_bytes((folder/p).read_bytes())
            logical=read(folder/'logical-results.json')
            self.assertEqual(logical['initial_admission_sha256'],pin)
            self.assertEqual(logical['fresh'],read(folder/'source-ledger.json'))
            self.assertEqual(len(logical['fresh']),18)
            cached={x['task_id'] for x in logical['cached_controls']}
            self.assertEqual(len(cached),10)
            self.assertFalse(any((folder/n).exists() or (folder/'claims'/(n+'.json')).exists() for n in cached))
            self.assertIn('logical-results.json',read(folder/'manifest.json')['files'])
            verify_group_seal(c,folder);self.assertEqual(len(list((folder/'claims').iterdir())),18)
            with self.assertRaises(FileExistsError):queue.claim_test(folder,c['tasks'][0]['id'])
            with self.assertRaises(ValueError):freeze_path(c,folder,'not-a-task')
            claim=folder/'claims'/(c['tasks'][0]['id']+'.json');bad=read(claim);bad['freeze_path']='groups/g09-PEMS08/frozen-best.json'
            import json
            claim.write_text(json.dumps(bad))
            with self.assertRaisesRegex(ValueError,'group claim'):verify_group_seal(c,folder)

    def blockers(self):
        with tempfile.TemporaryDirectory(prefix='synthetic-only-') as tmp:
            c=self.plan();c['fixture_only']=True;c['tasks'][8]['synthetic_fail']=True;folder=Path(tmp)/'amd-execution-evidence/m7/fixture-package/run-v16-r1'
            with self.assertRaisesRegex(RuntimeError,'technical failure'):self.execute(Path(tmp),c)
            self.persist(folder,'failure-after-Urban8')
            self.assertTrue((folder/'groups/g01-UrbanEV/complete.json').exists());self.assertEqual(len(list((folder/'claims').iterdir())),8)
            self.assertFalse((folder/c['tasks'][9]['id']).exists());self.assertFalse((folder/'complete.json').exists())
            fail=read(folder/'failure.json');self.assertTrue(fail['all_workers_exit_confirmed']);self.assertGreater(fail['supervisor_elapsed_seconds'],0)
            fr=read(folder/'failures'/(c['tasks'][8]['id']+'-train.json'));self.assertEqual(fr['completed_updates'],1);self.assertEqual(fr['returncode'],1)


        for kind in ('drift','corrupt'):
            self._drift(kind)

    def _drift(self, kind):
        with tempfile.TemporaryDirectory() as tmp:
            c = dict(self.plan(), fixture_only=True, **{'synthetic_'+kind:True})
            folder = Path(tmp)/'amd-execution-evidence/m7/fixture-package/run-v16-r1'
            with self.assertRaisesRegex(RuntimeError, 'technical failure'):
                self.execute(Path(tmp), c)
            self.persist(folder, kind)
            self.assertTrue((Path(tmp)/'offline.git').exists())
            self.assertFalse(list((folder/'claims').glob('*.json')))
            self.assertFalse((folder/'complete.json').exists())
            self.assertFalse((folder/'fixture-events.jsonl').exists())
            self.assertIn('source.txt' if kind=='drift' else 'admission', next((folder/'logs').glob('*.log')).read_text())

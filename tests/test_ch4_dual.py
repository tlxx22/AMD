"""Restricted dual fixtures. No project observation files or model weights."""
import copy
import os
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path
import numpy as np
import pandas as pd
import torch
from ch4 import charged_dual as dual, queue, test_results as publish
from ch4.runtime_io import read, write_new
from ch4.imports import sha
from ch4.data import GraphWindows, fit_scaler, causal_fill
from ch4.dual_assets import compare_array, aligned
from ch4.native_graphs import charged_adjacency, save_fixed_artifacts
from ch4.worker import make_model, predict
from tests.dual_fixture import execute

E=dual.PACKAGE


def example():
    rng=np.random.default_rng(212)
    n=35
    data=rng.normal(size=(14,n,4)).astype('float32')
    times=pd.date_range('2023-04-01',periods=14,freq='h')
    y=data[...,0]
    ds=GraphWindows(data,y,np.isfinite(y),times,0,14)
    return next(iter(torch.utils.data.DataLoader(ds,batch_size=2,num_workers=0)))


class Dual(unittest.TestCase):
    def setUp(self):
        torch.set_num_threads(2)
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base=Path(self.tmp.name)
        self.c=read(E/'development-plan.json')

    def test_projection(self):
        spec=dual.mapping(['8','1','5'],['5','8'])
        self.assertEqual(spec['full_index'],[0,2])
        self.assertEqual(spec['official_index'],[1,0])
        with self.assertRaises(ValueError):dual.mapping(['1'],['1','1'])
        clock=pd.date_range('2023-04-01',periods=3,freq='h')
        frame=pd.DataFrame(dict(time=clock[::-1],**{'5':[2,1,0],'8':[4,np.nan,0]}))
        a=aligned(frame,spec['node_order'],clock)
        self.assertTrue(compare_array('raw',a,np.array([[0,0],[np.nan,1],[4,2]]))['equal'])
        self.assertEqual(compare_array('mask',a,np.nan_to_num(a))['mask_mismatch'],1)
        self.assertFalse(compare_array('values',a,a+1)['equal'])
        with self.assertRaises(ValueError):aligned(frame.iloc[[0,1,1]],spec['node_order'],clock)
        x=a[...,None];valid=np.isfinite(x)
        mean,scale=fit_scaler(x[:2],valid[:2])
        self.assertEqual(mean[0],1/3)
        self.assertEqual(causal_fill(x,valid,mean)[1,0,0],0)
        self.assertTrue(valid[0,0,0] and not valid[1,0,0])
        distance=np.array([[0,8,2],[8,0,3],[2,3,0]],float)
        sub=distance[np.ix_(spec['full_index'],spec['full_index'])]
        ids=spec['node_order']
        graph,rule=charged_adjacency(sub,ids,ids,ids)
        self.assertEqual(rule['sigma'],1)
        self.assertTrue(np.array_equal(graph,np.eye(2)))
        n=4392
        times=pd.date_range('2023-04-01',periods=n,freq='h')
        x=np.ones((n,2,4))
        for start,end,first in [(0,3513,12),(3513,3952,3513),(3952,4392,3952)]:
            ds=GraphWindows(x,x[...,0],x[...,0].astype(bool),times,start,end)
            self.assertEqual((ds.origins[0],ds.origins[-1],len(ds)),(first,end-1,end-first))

    def test_official(self):
        import zipfile
        from ch4.prepare_data import charged
        from ch4.dual_assets import compare
        city='JHB'
        archive=self.base/'synthetic.zip'
        write_new(self.base/'synthetic.zip.acquisition.json',dict(verified=True,md5='synthetic'))
        times=pd.date_range('2023-04-01',periods=4392,freq='h')
        sites=pd.DataFrame({'site_id':[8,1,5],'longitude':[1,4,2],'latitude':[2,3,4],'charger_num':[7,5,6]})
        volume=pd.DataFrame({'clock':times,'8':np.arange(len(times))%3,'1':0,'5':np.arange(len(times))%5})
        weather=pd.DataFrame(dict(clock=times,temp=3,humidity=5,pressure=2))
        dist=pd.DataFrame({'id':[8,1,5],'8':[0,3,5],'1':[3,0,2],'5':[5,2,0]})
        with zipfile.ZipFile(archive,'w') as z:
            for k,v in dict(sites=sites,volume=volume,weather=weather,distance=dist).items():
                z.writestr('JHB/'+k+'.csv',v.to_csv(index=False))
        official={'sites':sites.iloc[[2,0]].rename(columns={'site_id':'site'}),
                  'volume':volume[['clock','5','8']].iloc[::-1], 'weather':weather.iloc[::-1],
                  'distance':dist[['id','5','8']].iloc[[2,0]]}
        refs={}
        for k,v in official.items():
            p=self.base/('JHB_remove_zero-'+k+'.csv')
            v.to_csv(p,index=False,lineterminator='\r\n')
            refs[p.name]=sha(p)
        mapping=dual.mapping(['8','1','5'],['5','8'])
        path=self.base/'prefix'
        full=charged(self.base/'full',city,archive)
        sub=charged(path,city,archive,mapping=mapping)
        self.assertNotEqual(full['scaler'],sub['scaler'])
        self.assertEqual(full['node_order'],mapping['full_order'])
        self.assertTrue(compare(city,path,self.base,refs,mapping)['equal'])
        p=self.base/'JHB_remove_zero-volume.csv'
        altered=official['volume'].copy()
        altered.iloc[0,1]+=1
        altered.to_csv(p,index=False)
        refs[p.name]=sha(p)
        r=compare(city,path,self.base,refs,mapping)
        self.assertFalse(r['equal'])
        self.assertEqual(r['fields']['raw.volume']['different_finite'],1)
        self.assertTrue(r['fields']['projected.x']['equal'])
        expected=self.base/'expected'
        charged(expected,city,archive,_final=True,mapping=mapping)
        with patch('ch4.prepare_data.fit_scaler',side_effect=AssertionError('refitting scaler')), \
             patch('ch4.prepare_data.save_domain',side_effect=AssertionError('rebuilding graph')):
            dual.build_tail(self.base/'tail',path,sub)
        for name in ('x','y','valid','times','geo','sem','target_scale'):
            self.assertEqual(sha(expected/(name+'.npy')),sha(self.base/'tail'/(name+'.npy')),name)

    def test_matrix(self):
        dual.validate(self.c)
        ids=[t['id'] for t in self.c['tasks']]
        self.assertEqual(len(set(ids)),132)
        self.assertEqual(len(read(E/'serial-waves.json')),264)
        for third in (False,True):
            rows=dual.template(third)
            self.assertEqual(len(set(r['key'] for r in rows)),36 if third else 30)
            self.assertEqual((sum(x['epochs'] for x in rows),sum(x['updates'] for x in rows)),
                             (2100,556200) if third else (1800,523500))
            for mode in {r['mode'] for r in rows}-{'full'}:
                self.assertEqual([(r['domain'],r['dataset_variant']) for r in rows if r['mode']==mode],
                                 [('UrbanEV','—')]*4+[('LOA','full'),('LOA','remove_zero')])
        t=self.c['tasks'][0]
        self.assertNotEqual(dual.task_id('AMS','full',t['model']),t['id'])
        t['dataset_variant']='full'
        with self.assertRaises(ValueError):dual.validate(self.c)

    def test_five(self):
        batch=example()
        for t in self.c['tasks'][39:44]:
            with self.subTest(model=t['model']):
                self.assertEqual(t['domain'],'JHB')
                original=dual.legacy(t)
                original.pop('dataset_variant')
                torch.manual_seed(2024)
                a=make_model(original,{}).eval()
                torch.manual_seed(2024)
                b=make_model(t,{}).eval()
                self.assertIs(type(a),type(b))
                self.assertEqual(a.state_dict().keys(),b.state_dict().keys())
                for k,v in a.state_dict().items():
                    self.assertTrue(torch.equal(v,b.state_dict()[k]))
                arrays=[]
                for model in (a,b):
                    with torch.no_grad():model.spatial.output.weight.copy_(torch.eye(64)*.15)
                    x=batch['x'].clone().requires_grad_()
                    y,_=predict(model,dict(batch,x=x),t,{},'cpu',0)
                    self.assertEqual(y.shape,(2,1,35))
                    grads=torch.autograd.grad(y.square().mean(),[x,*model.parameters()],allow_unused=True)
                    self.assertTrue(all(torch.isfinite(z).all() for z in grads if z is not None))
                    arrays.append([y,*grads])
                for x,y in zip(*arrays):
                    if x is None:self.assertIsNone(y)
                    else:torch.testing.assert_close(x,y,atol=1e-6,rtol=1e-5)
                self.assertTrue(arrays[0][1].abs().sum()>0)

    def test_references(self):
        batch=example()
        n=35
        ids=list(map(str,range(n)))
        graph,_=charged_adjacency(np.abs(np.subtract.outer(np.arange(n),np.arange(n))),ids,ids,ids)
        fixtures=save_fixed_artifacts(self.base/'fixed',graph,dict(reviewed_migration='fixture',source_sha256='fixture'),non_pems=True)
        for k,v in [('pattern_keys',np.random.default_rng(2024).normal(size=(16,3,1))),('dtw_matrix',1-graph)]:
            p=self.base/(k+'.npy')
            np.save(p,v)
            fixtures[k]=dict(path=str(p),sha256=sha(p))
        for t in self.c['tasks'][22:39]:
            with self.subTest(model=t['model']):
                torch.manual_seed(2024)
                task=dict(t,native_artifacts={k:fixtures[k] for k in t['native_roles']})
                m=make_model(task,{}).eval()
                supports={k:np.arange(n,dtype=np.int64)[:,None] for k in ('geo','sem')}
                with torch.no_grad():y,_=predict(m,batch,task,supports,'cpu',0)
                self.assertEqual(tuple(y.shape),(2,1,35))
                self.assertTrue(torch.isfinite(y).all())

    def test_publication(self):
        def item(h):
            return dict(version=1,domain='UrbanEV',dataset_variant='—',H=h,P=1,mode='full',seed=2024,
                        claim_sha256='a',producer='fixture',metric=dict(sae=h*h,sse=h*h*h,count=h,mae=h,mse=h*h))
        rows=list(map(item,[3,6,9,12]))
        path=self.base/'table.md';proof=self.base/'pub.json'
        publish.merge(path,[],rows,proof,'a')
        self.assertIn('7.5 | 67.5',path.read_text())
        old=sha(path)
        publish.merge(path,[],rows,proof,'a')
        self.assertEqual(old,sha(path))
        self.assertNotIn('四H等权',publish.render(rows[:-1]).decode())
        with self.assertRaises(ValueError):publish.render(rows+[dict(rows[0],producer='other')])
        with self.assertRaises(ValueError):publish.metric(dict(rows[0]['metric'],sse=5))
        loa=dict(item(1),domain='LOA',dataset_variant='full')
        more=[loa,dict(loa,dataset_variant='remove_zero')]
        with patch.object(os,'replace',side_effect=OSError('fixture')):
            with self.assertRaises(OSError):publish.merge(path,rows,more,self.base/'new.json','b')
        self.assertEqual(old,sha(path))
        publish.merge(path,rows,more,self.base/'new.json','b')
        self.assertEqual(path.read_text().count('| LOA |'),2)
        with self.assertRaises(FileNotFoundError):publish.publish(self.base,proof,sha(proof),path)

    def mock_plan(self):
        c=self.c
        c['fixture_only']=True
        for t in c['tasks']:
            t.update(N=2,node_order=['a','b'],structure={},native_roles=[])
        for key in ['maps','official','source_binding','dependency_identity']:
            c.pop(key,None)
        return c

    def test_independent(self):
        from tests.dual_fixture import synthetic_data
        c=self.mock_plan()
        p=synthetic_data(self.base,c)
        pin=c['preparation']['sha256']
        task=c['tasks'][0]
        before={f:sha(f) for f in p.rglob('*') if f.is_file()}
        for identity in ('fixture-alpha','fixture-beta'):
            config=dict(c,production_commit=identity)
            self.assertEqual(dual.resolve(task,config,pin)['preparation_sha256'],pin)
            dual.verify_assets(config)
        self.assertEqual(before,{f:sha(f) for f in p.rglob('*') if f.is_file()})
        for mutation in (dict(node_order=['b','a']),dict(dataset_variant='full'),dict(preparation_sha256='wrong')):
            with self.assertRaises(ValueError):dual.resolve(dict(task,**mutation),c,pin)
        for file in (p/'complete.json',p/'manifest.json',p/'remove_zero/AMS/pattern.json'):
            value=file.read_bytes()
            file.unlink()
            with self.assertRaises((OSError,ValueError)):dual.verify_assets(c)
            file.write_bytes(value+b' ')
            with self.assertRaises(ValueError):dual.verify_assets(c)
            file.write_bytes(value)
        with self.assertRaises(ValueError):dual.resolve(task,c,'wrong')

    def test_supervision(self):
        c=self.mock_plan()
        run=execute(self.base,c)
        events=(run/'fixture-events.jsonl').read_text().splitlines()
        self.assertEqual(events,[p+' '+n for g in c['execution_groups'] for p in ('train','test') for n in g['task_ids']])
        self.assertEqual(len(list(run.glob('claims/*.json'))),132)
        self.assertEqual(len(list(run.glob('receipts/*.json'))),264)
        self.assertEqual(len(read(run/'results-fragment.json')),30)
        self.assertTrue((self.base/'result.md').exists())
        with self.assertRaises(FileExistsError):queue.claim_test(run,c['tasks'][0]['id'])
        self.assertEqual(read(run/'initial-admission.json')['preparation'],c['preparation'])
        self.assertEqual(len(list(run.glob('test-data/remove_zero/*/complete.json'))),6)
        self.assertTrue(all(row['preparation']==c['preparation'] for row in read(run/'source-ledger.json')))
        self.assertFalse((run/'preparation.json').exists())
        before=sha(run/'complete.json')
        publish.publish(run,run.parent/'prior.json',sha(run.parent/'prior.json'),self.base/'result.md')
        self.assertEqual(sha(run/'complete.json'),before)
        write_new(Path(os.environ['M7_CPU_EVIDENCE'])/'synthetic.json',dict(events=events,complete=read(run/'complete.json'),
                  claims=132,receipts=264,production_accesses=0))

    def test_fail_closed(self):
        for problem in ['fail_prepare','fail_assets','synthetic_corrupt','synthetic_drift','worker']:
            with self.subTest(case=problem):
                base=self.base/problem;base.mkdir()
                c=copy.deepcopy(self.mock_plan())
                if problem=='worker':c['tasks'][0]['synthetic_fail']=True
                else:c[problem]=True
                with self.assertRaises((ValueError,RuntimeError,PermissionError)):execute(base,c)
                path=base/'amd-execution-evidence/m7/fixture-package'/dual.ATTEMPT
                self.assertTrue((path/'failure.json').exists())
                self.assertFalse((path/'complete.json').exists() or (base/'result.md').exists())
                self.assertEqual(len(list(path.glob('claims/*'))),0)
                self.assertEqual(len(list(path.glob('lifecycles/*-start.json'))),0 if problem=='fail_prepare' else 1)

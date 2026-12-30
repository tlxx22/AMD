"""Only artificial receipts in a guarded per-entry temporary directory."""
from pathlib import Path
from unittest.mock import patch
from ch4 import candidate_protocol as cp, grouped_execution as group, queue, reporting
from ch4 import test_results as pub, public_review_v10 as review
from ch4.imports import sha
from ch4.runtime_io import read,write_new


def stop_tests(test,base,c):
    folder=base/'artificial'
    write_new(folder/'config.json',c)
    iterator=group.stages(c,folder,queue.freeze_best)
    phase,first=next(iterator)
    test.assertEqual((phase,len(first)),('train',8))
    with test.assertRaises(FileNotFoundError):
        next(iterator)
    test.assertFalse((folder/'claims').exists())
    test.assertFalse((folder/'complete.json').exists())
    history=base/'previous.json'
    write_new(history,[])
    with test.assertRaises(FileNotFoundError):
        pub.publish(folder,history,sha(history),base/'out.md')
    test.assertFalse((base/'out.md').exists())
    t=next(x for x in c['tasks'] if x['domain']==cp.MP)
    with test.assertRaises(FileNotFoundError):
        queue.prepare_final_domain(t,folder)
    test.assertFalse((folder/'test-data').exists())
    t=dict(t,data_path=str(base/'identity'))
    write_new(base/'identity/metadata.json',dict(node_order=t['node_order'],features=t['features'],endpoints=t['endpoints']))
    with test.assertRaises(ValueError):
        cp.verify_task(t,c,c)
    t.update(metadata_sha256=sha(base/'identity/metadata.json'))
    test.assertEqual(cp.verify_task(t,c,c),cp.binding(t))
    with test.assertRaises(ValueError):
        cp.verify_task(t,c,dict(c,new_data={}))


def walk(test,base,c,evidence):
    # All values and receipt bodies are fixtures. No real run, worker, checkpoint or data access.
    folder=base/'synthetic'
    write_new(folder/'config.json',c)
    write_new(folder/'owner.json',dict(fixture=True))
    write_new(folder/'runtime.json',dict(commit='synthetic'))
    ts={t['id']:t for t in c['tasks']}
    waves=[]
    metric=dict(count=7,sae=7.,sse=7.,mae=1.,mse=1.)
    def forbidden(*args,**kw):
        raise AssertionError('unexpected remote, preparation or evaluation')
    with patch.object(queue,'git',forbidden),patch.object(queue,'prepare_final_domain',forbidden):
        for phase,batches in group.stages(c,folder,queue.freeze_best):
            for single in batches:
                name,=single
                t=ts[name]
                waves.append((phase,name))
                path=folder/name
                if phase=='train':
                    path.mkdir()
                    for k in ('history.jsonl','train-access.jsonl','best.pt','last.pt'):
                        (path/k).write_bytes(b'fixture')
                    write_new(path/'resolved.json',t)
                    result=dict(task_id=name,training_complete=True,epochs=1,updates=t['steps_per_epoch'],
                        test_accesses=0,elapsed_seconds=1.,binding=cp.binding(t),
                        best_sha256=sha(path/'best.pt'),last_sha256=sha(path/'last.pt'))
                    write_new(path/'train-result.json',result)
                else:
                    row=queue.claim_test(folder,name)
                    if len(waves)==9:
                        with test.assertRaises(FileExistsError):
                            queue.claim_test(folder,name)
                    (path/'test-access.jsonl').write_text('fixture')
                    pred=path/'test_predictions'
                    pred.mkdir()
                    for n in ('prediction','truth','mask','origin','node_ids','target_times'):
                        (pred/(n+'.npy')).write_bytes(b'synthetic placeholder')
                    result=dict(formal_train_standardized=metric,auxiliary_physical_units=metric,
                                positions_train_standardized=[metric])
                    if t['domain']==cp.MP:
                        result['stations']={n:dict(metric,count=1,sse=1.,sae=1.) for n in t['node_order']}
                    write_new(path/'test-result.json',dict(result,task_id=name,best_sha256=row['best_sha256']))
                files={str(p.relative_to(folder)):sha(p) for p in path.rglob('*') if p.is_file()}
                write_new(folder/'receipts'/(name+'-'+phase+'.json'),dict(
                    cp.binding(t),task_id=name,phase=phase,files=files,result=result,initial_admission_sha256='cpu'))
    test.assertEqual(waves,[(r['phase'],r['task']) for r in read(evidence/'serial-waves.json')])
    group.verify_group_seal(c,folder)
    with patch.object(review,'verify_process',return_value={'synthetic':True}):
        reporting.seal(c,folder,anchor='cpu',runtime_pin='cpu',check_stop=lambda:None)
    test.assertEqual(len(read(folder/'mp-stations.json')),224)
    test.assertEqual(len(read(folder/'ablation-comparison.json')),115)
    test.assertEqual(len(read(folder/'results-fragment.json')),270)
    test.assertEqual(read(folder/'complete.json')['formal_test_evaluations'],350)
    target=base/'test-only.md'
    h=evidence/'history.json'
    target.write_bytes(pub.render(read(h)))
    prev=sha(target)
    with patch.object(pub.os,'replace',side_effect=OSError('simulated atomic failure')):
        with test.assertRaises(OSError):
            pub.publish(folder,h,sha(h),target)
    test.assertEqual(sha(target),prev)
    seal=sha(folder/'complete.json')
    pub.publish(folder,h,sha(h),target)
    after=sha(target)
    test.assertNotEqual(prev,after)
    pub.publish(folder,h,sha(h),target)
    test.assertEqual((sha(target),sha(folder/'complete.json')),(after,seal))
    test.assertEqual(target.read_text().count('ST-EVCDP-v1 四H等权'),16)
    test.assertEqual(target.read_text().count('MP-EVData A1'),16)
    item=read(folder/'results-fragment.json')[0]
    with test.assertRaises(ValueError):
        pub.render([item,dict(item,producer='ambiguous')])

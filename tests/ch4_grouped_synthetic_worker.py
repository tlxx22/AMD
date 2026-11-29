"""Owned CPU subprocess fixture; synthetic bytes only, never model/checkpoint load."""
import argparse,os
from pathlib import Path
import numpy as np
from ch4.runtime_io import read,write_new,proc_start
from ch4.imports import sha
from ch4.queue import claim_test
from ch4.grouped_execution import checked_groups,freeze_path
from ch4.lifecycle import record_exception


def main():
    p=argparse.ArgumentParser();p.add_argument('command');p.add_argument('--folder');p.add_argument('--task');p.add_argument('--phase');a=p.parse_args()
    root=Path(a.folder);c=read(root/'config.json');owner=read(root/'owner.json')
    assert c['fixture_only'] is True and a.command=='worker'
    assert os.getppid()==owner['pid'] and proc_start(owner['pid'])==owner['start']
    task=next(t for t in c['tasks'] if t['id']==a.task);folder=root/a.task
    group=next(g for g in checked_groups(c) if a.task in g['task_ids'])
    with (root/'fixture-events.jsonl').open('a') as f:f.write(a.phase+' '+a.task+'\n')
    if a.phase=='train':
        assert not freeze_path(c,root,a.task).exists();folder.mkdir()
        if task.get('synthetic_fail'):
            (folder/'train-access.jsonl').write_text('{"event":"optimizer_completed","updates":1}\n')
            (folder/'history.jsonl').write_text('{"epoch":1,"updates":1}\n')
            try:raise RuntimeError('deliberate synthetic group failure')
            except BaseException as error:record_exception(root,a.task,a.phase,error);raise
        for key in ('best.pt','last.pt'):(folder/key).write_bytes(b'synthetic bytes; no real weights; never deserialized')
        write_new(folder/'resolved.json',task)
        (folder/'history.jsonl').write_text('{"epoch":1,"updates":1}\n')
        (folder/'train-access.jsonl').write_text('{"event":"optimizer_completed","updates":1}\n')
        result=dict(task_id=a.task,training_complete=True,test_accesses=0,epochs=1,updates=1,elapsed_seconds=.01,
            binding=dict(synthetic=True,task=a.task),best_sha256=sha(folder/'best.pt'),last_sha256=sha(folder/'last.pt'))
        write_new(folder/'train-result.json',result)
    else:
        assert all((root/i/'train-result.json').exists() for i in group['task_ids'])
        binding=claim_test(root,a.task)
        arrays=folder/'test_predictions';arrays.mkdir()
        for key,val in dict(prediction=np.ones((1,task['P'],1)),truth=np.full((1,task['P'],1),.5),mask=np.ones((1,task['P'],1),bool),origin=np.array([12]),node_ids=np.array(['fixture']),target_times=np.array([['2023-01-01']]*task['P'],dtype='datetime64[D]')).items():np.save(arrays/(key+'.npy'),val,allow_pickle=False)
        (folder/'test-access.jsonl').write_text('{"event":"before_forward","phase":"test","batch":0,"origins":[12]}\n'
                                               '{"event":"after_forward","phase":"test","batch":1,"samples":1,"valid":1}\n')
        pos=dict(mse=.25,mae=.5,sse=.25,sae=.5,count=1);metric=dict(pos,sse=.25*task['P'],sae=.5*task['P'],count=task['P'])
        result=dict(formal_train_standardized=metric,auxiliary_physical_units=metric,positions_train_standardized=[pos for _ in range(task['P'])],origins=1,batches=1)
        write_new(folder/'test-result.json',dict(result,task_id=a.task,best_sha256=binding['best_sha256']))
    write_new(root/'receipts'/(a.task+'-'+a.phase+'.json'),dict(task_id=a.task,phase=a.phase,result=result,files={str(p.relative_to(root)):sha(p) for p in folder.rglob('*') if p.is_file()}))


if __name__=='__main__':main()

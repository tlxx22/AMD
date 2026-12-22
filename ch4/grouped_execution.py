"""Only the approved v4/v5/v6 nine-group schedules; reuse owned queue, claims and seal."""
from .bd_spec_v19 import SCOPE as V19_SCOPE
from .bd_spec_v18 import SCOPE as V18_SCOPE
from .bd_spec_v17 import SCOPE as V17_SCOPE
from .bd_spec_v16 import SCOPE as V16_SCOPE
from .bd_spec_v15 import SCOPE as V15_SCOPE
from .bd_spec_v14 import SCOPE as V14_SCOPE
from .bd_spec_v13 import SCOPE as V13_SCOPE
from .bd_spec_v12 import SCOPE as V12_SCOPE
from .bd_spec_v11 import SCOPE as V11_SCOPE
from pathlib import Path
from .bd_spec_v4 import SCOPE,groups_for
from .bd_spec_v5 import SCOPE as V5_SCOPE
from .bd_spec_v6 import SCOPE as V6_SCOPE
from .bd_spec_v7 import SCOPE as V7_SCOPE
from .bd_spec_v8 import SCOPE as V8_SCOPE
from .bd_spec_v9 import SCOPE as V9_SCOPE
from .bd_spec_v10 import SCOPE as V10_SCOPE
from .runtime_io import read,write_new
from .imports import sha


def checked_groups(c):
    groups=c.get('execution_groups')
    if c.get('scope') not in (SCOPE,V5_SCOPE,V6_SCOPE,V7_SCOPE,V8_SCOPE,V9_SCOPE,V10_SCOPE,V11_SCOPE,V12_SCOPE,V13_SCOPE,V14_SCOPE,V15_SCOPE,V16_SCOPE,V17_SCOPE,V18_SCOPE,V19_SCOPE) or groups!=groups_for(c['tasks']) or any(not g['task_ids'] for g in groups):raise ValueError('wrong/empty/missing execution group')
    ids=[i for g in groups for i in g['task_ids']]
    if ids!=[t['id'] for t in c['tasks']] or len(ids)!=len(set(ids)):raise ValueError('group task coverage/order')
    return groups


def freeze_path(c,folder,task_id):
    matches=[g for g in checked_groups(c) if task_id in g['task_ids']]
    if len(matches)!=1:raise ValueError('wrong group task')
    return Path(folder)/'groups'/matches[0]['id']/'frozen-best.json'


def stages(c,folder,freeze):
    """Yield phases; resumption verifies preceding group before scheduling next."""
    folder=Path(folder);all_rows=[];refs=[]
    for g in checked_groups(c):
        yield 'train',[[i] for i in g['task_ids']]
        path=freeze_path(c,folder,g['task_ids'][0]);path.parent.mkdir(parents=True,exist_ok=False)
        subset=dict(c,tasks=[t for t in c['tasks'] if t['id'] in g['task_ids']])
        rows=freeze(subset,folder,destination=path)
        all_rows.extend(rows);refs.append(dict(group_id=g['id'],path=str(path.relative_to(folder)),sha256=sha(path)))
        yield 'test',[[i] for i in g['task_ids']]
        for name in g['task_ids']:
            claim=read(folder/'claims'/(name+'.json'))
            if claim['task_id']!=name or claim['freeze_path']!=str(path.relative_to(folder)) or claim['freeze_sha256']!=sha(path):raise ValueError('group test claim mismatch')
            for phase in ('train','test'):
                r=read(folder/'receipts'/(name+'-'+phase+'.json'))
                if r['task_id']!=name or r['phase']!=phase:raise ValueError('group receipt identity')
                for rel,h in r['files'].items():
                    if not rel.startswith(name+'/') or '..' in Path(rel).parts or sha(folder/rel)!=h:raise ValueError('group receipt payload identity')
        write_new(path.parent/'complete.json',dict(group_id=g['id'],tasks=g['task_ids'],freeze_sha256=sha(path),new_test_evaluations=len(g['task_ids'])))
    write_new(folder/'frozen-best.json',dict(tasks=all_rows,config_sha256=sha(folder/'config.json'),groups=refs))


def verify_group_seal(c,folder):
    folder=Path(folder);global_freeze=read(folder/'frozen-best.json');refs=[];all_rows=[]
    for g in checked_groups(c):
        path=freeze_path(c,folder,g['task_ids'][0]);f=read(path);done=read(path.parent/'complete.json')
        if [r['task_id'] for r in f['tasks']]!=g['task_ids'] or f['config_sha256']!=sha(folder/'config.json'):raise ValueError('group frozen coverage/config')
        if done!=dict(group_id=g['id'],tasks=g['task_ids'],freeze_sha256=sha(path),new_test_evaluations=len(g['task_ids'])):raise ValueError('group completion identity')
        for name in g['task_ids']:
            claim=read(folder/'claims'/(name+'.json'))
            if claim['task_id']!=name or claim['freeze_path']!=str(path.relative_to(folder)) or claim['freeze_sha256']!=sha(path):raise ValueError('group claim identity')
        refs.append(dict(group_id=g['id'],path=str(path.relative_to(folder)),sha256=sha(path)));all_rows.extend(f['tasks'])
    if global_freeze['tasks']!=all_rows or global_freeze.get('groups')!=refs:raise ValueError('global grouped freeze aggregation')

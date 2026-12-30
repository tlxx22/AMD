"""Only the approved v4/v5/v6 nine-group schedules; reuse owned queue, claims and seal."""
from . import charged_dual as dual
from . import candidate_protocol as cand
from .bd_spec_three import SCOPE as BATCH_SCOPE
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
    from .bd_spec_three import groups_for as batch_groups
    schedule = cand.groups if c.get("scope")==cand.SCOPE else dual.groups if c.get("scope")==dual.SCOPE else batch_groups if c.get('scope')==BATCH_SCOPE else groups_for
    groups=c.get('execution_groups')
    if c.get('scope') not in (SCOPE,V5_SCOPE,V6_SCOPE,V7_SCOPE,V8_SCOPE,V9_SCOPE,V10_SCOPE,V11_SCOPE,V12_SCOPE,V13_SCOPE,V14_SCOPE,V15_SCOPE,V16_SCOPE,V17_SCOPE,V18_SCOPE,V19_SCOPE,BATCH_SCOPE,dual.SCOPE,cand.SCOPE) or groups!=schedule(c['tasks']) or any(not g['task_ids'] for g in groups):raise ValueError('wrong/empty/missing execution group')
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
    pins = {}
    for g in checked_groups(c):
        if c['scope']==BATCH_SCOPE and g['domain']=='UrbanEV':
            verify_versions(folder,pins)
            route = g['route']
            path = folder/'versions'/route/'config.json'
            from .bd_spec_three import candidate
            write_new(path, candidate(c,route))
            pins[str(path.relative_to(folder))] = sha(path)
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
        if c['scope']==BATCH_SCOPE:
            for item in (path,path.parent/'complete.json'):
                pins[str(item.relative_to(folder))] = sha(item)
            if g['domain']=='PEMS08':
                seal_version(c, folder, route, pins)
    verify_versions(folder,pins)
    write_new(folder/'frozen-best.json',dict(tasks=all_rows,config_sha256=sha(folder/'config.json'),groups=refs,
                                             **({'versions':pins} if pins else {})))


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

    if c['scope']==BATCH_SCOPE:
        pins = global_freeze['versions']
        from .bd_spec_three import ROUTES
        for route in ROUTES:
            base = 'versions/'+route+'/'
            if any(base+f not in pins for f in ('complete.json','config.json','results.json')):
                raise ValueError('version seal missing')
        verify_versions(folder,pins)


def verify_versions(folder, pins):
    for rel, digest in pins.items():
        if (Path(rel).is_absolute() or '..' in Path(rel).parts or (folder/rel).is_symlink()
                or sha(folder/rel)!=digest):
            raise ValueError('version seal changed')


def seal_version(c, folder, route, pins):
    from .reporting import checked_metric
    from .bd_spec_three import candidate
    verify_versions(folder,pins)
    root = folder/'versions'/route
    plan = candidate(c,route)
    anchor = sha(folder/'initial-admission.json')
    if read(root/'config.json')!=plan or read(folder/'config.json')!=c:
        raise ValueError('version config')
    rows = []
    for task in plan['tasks']:
        name = task['id']
        path = freeze_path(c,folder,name)
        frozen = read(path)
        best = next(t for t in frozen['tasks'] if t['task_id']==name)
        claim = folder/'claims'/(name+'.json')
        result = read(folder/name/'test-result.json')
        train = read(folder/name/'train-result.json')
        if (frozen['config_sha256']!=sha(folder/'config.json') or read(claim)['freeze_sha256']!=sha(path)
                or result['task_id']!=name or train['task_id']!=name or train['test_accesses']!=0
                or read(folder/name/'resolved.json')!=task or train['training_complete'] is not True
                or train['binding']!=best['training_binding'] or train['best_sha256']!=best['best_sha256']
                or result['best_sha256']!=best['best_sha256'] or len(result['positions_train_standardized'])!=task['P']):
            raise ValueError('version task binding')
        for metric in (result['formal_train_standardized'],result['auxiliary_physical_units'],
                       *result['positions_train_standardized']):
            checked_metric(metric)
        pins[str(claim.relative_to(folder))] = sha(claim)
        for phase in ('train','test'):
            p = folder/'receipts'/(name+'-'+phase+'.json')
            rec = read(p)
            expected = train if phase=='train' else {k:v for k,v in result.items() if k not in ('task_id','best_sha256')}
            if (rec['initial_admission_sha256']!=anchor or rec['phase']!=phase
                    or rec['task_id']!=name or rec['result']!=expected):
                raise ValueError('version receipt')
            if phase=='test' and set(rec['files'])!={str(f.relative_to(folder)) for f in (folder/name).rglob('*') if f.is_file()}:
                raise ValueError('version payload coverage')
            verify_versions(folder,rec['files'])
            pins[str(p.relative_to(folder))] = sha(p)
        rows.append(dict(task=name,producer=name,metrics=result['formal_train_standardized'],
                         epochs=train['epochs'],updates=train['updates'],best_sha256=best['best_sha256']))
    if len(rows)!=22:
        raise ValueError('version coverage')
    write_new(root/'results.json',rows)
    pins[str((root/'results.json').relative_to(folder))] = sha(root/'results.json')
    write_new(root/'complete.json',dict(route=route,run_id=plan['run_id'],candidate=c['candidate_plans'][route],
              config_sha256=sha(root/'config.json'),results_sha256=sha(root/'results.json'),
              initial_admission_sha256=anchor,train=22,test=22,scientific_review='Pending'))
    pins[str((root/'complete.json').relative_to(folder))] = sha(root/'complete.json')

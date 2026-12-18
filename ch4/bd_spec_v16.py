"""Null readout. Only MODELS are dispatched, references retain their own producers."""
import copy
from . import bd_spec_v15 as parent, bd_spec_v11 as pair, bd_spec_v14 as hidden
from .imports import sha
from .runtime_io import read

REVISION = 'ch4_v10_bd_nullread_v16'
SCOPE = 'm7-bd-nullread-v16-with-ablations-18-v1'
BASE_COMMIT = '75d61d65d3f45e7b66aa4ee9b92a6b762c141656'
PARENT_SHA = '176f6644099f87bd2dc63fc156c0d051e9df9a2f030d325d2c48e86bf357d420'
MODELS = (REVISION, REVISION+'_no_null', REVISION+'_shared_horizon')
CONTROLS = {
    'v11_reference': (REVISION+'_v11_reference', pair.REVISION, *hidden.V11),
    'v14_reference': (REVISION+'_v14_reference', hidden.REVISION, parent.BASE_COMMIT, parent.PARENT_SHA),
}
ALL_MODELS = (*MODELS, *(row[0] for row in CONTROLS.values()))
POSTRUN = dict(parent.POSTRUN,
    internal_only='complete v1-v16, no thesis version evolution',
    paired=['full vs no_null', 'PEMS08 only shared_horizon', *CONTROLS],
    limits='separate training, single seed, no factorial; validation intervention only',
    CHARGED='six cities, equal macro and signed contributions',
    PEMS04='P1-P12, near/mid/far absolute and relative gaps',
    validation='null_read per position, same forward, no test observation')


def ablation(model):
    if model not in ALL_MODELS:
        raise ValueError('v16 model')
    return None if model == REVISION else model[len(REVISION)+1:]


def transform(original, model=REVISION):
    task = copy.deepcopy(original)
    task.update(model=model, model_revision=model, ablation=ablation(model),
                id=f"{task['domain']}-H{task['H']}-{model}-s2024")
    spec = pair.spatial_spec(task['domain'], task['features'], task['P'])
    mode = ablation(model) or 'full'
    if mode == 'shared_horizon' and task['domain'] != 'PEMS08':
        raise ValueError('shared horizon scope')
    spec.update(revision=REVISION, pair_enabled=True,
                read_and_inject='v11 hidden then native head/U/full denorm then unscaled correction')
    spec['D']['contrast'].update(enabled=mode != 'v14_reference', scale='unscaled')
    spec['D']['readout'] = dict(mode=mode, private_seed=39039,
        query=[16,48], key=[16,144+spec['state_dim']], position=[task['P'],16],
        history=[12,16], bypass=mode in CONTROLS, slots='k-major, d-minor',
        scores='query @ key.T / 4', masked=True, null=mode in ('full','shared_horizon'),
        validation='null_read' if mode not in CONTROLS else None)
    task['structure']['space'] = spec
    return task


def expected_tasks(previous):
    tasks = [t for t in previous['tasks'] if t['model'] == parent.REVISION]
    return ([transform(t, m) for m in MODELS[:2] for t in tasks[:4]]
            + [transform(t) for t in tasks[4:-1]]
            + [transform(tasks[-1], m) for m in MODELS])


def validate_task(task, metadata=None):
    if task != transform(task, task['model']):
        raise ValueError('nullread task identity')
    return pair.validate_task(pair.transform(task, pair.REVISION), metadata)


def scientific(task):
    t = copy.deepcopy(task)
    for k in ('id','model','model_revision','ablation'):
        del t[k]
    del t['structure']['space']
    return t


groups_for = parent.groups_for


def cached_rows(plan):
    ref = plan['reused_results']
    if sha(ref['path']) != ref['sha256'] or plan['source_binding'].get(ref['path']) != ref['sha256']:
        raise ValueError('cache source binding')
    package = read(ref['path'])
    controls = package['cached_controls']
    if len(controls) != 10 or package['test_evaluations_new'] != 0:
        raise ValueError('cache coverage')
    tasks = [t for t in plan['tasks'] if t['model']==REVISION and t['domain'] in ('UrbanEV','PEMS08')]
    expected = [(cell,t) for cell in CONTROLS for t in tasks]
    for row,(cell,t) in zip(controls,expected,strict=True):
        key, original, commit, config = CONTROLS[cell]
        name = f"{t['domain']}-H{t['H']}-{original}-s2024"
        if (row['cell'],row['control_revision'],row['model'],row['producer_commit'],
                row['config_sha256'],row['task_id']) != (cell,key,original,commit,config,name):
            raise ValueError('cache producer or task')
        if row['scientific_task']['id'] != name or scientific(row['scientific_task']) != scientific(t):
            raise ValueError('cache science')
        if any(row['new_'+k] != 0 for k in ('train','validation','test','claim','cost')):
            raise ValueError('cache execution')
    return controls


def validate_fixed_plan(plan):
    ref = plan['parent_development_plan']
    if ref['sha256'] != PARENT_SHA or sha(ref['path']) != PARENT_SHA:
        raise ValueError('v15 parent')
    if plan['tasks'] != expected_tasks(read(ref['path'])) or len(plan['tasks']) != 18:
        raise ValueError('v16 fresh order')
    required = dict(scope=SCOPE, model_revision=REVISION, models=list(MODELS),
        postrun_analysis=POSTRUN, development_base_commit=BASE_COMMIT,
        training_jobs=18, formal_test_evaluations=18, max_run_epochs=1500,
        proposed_max_optimizer_updates=659700, previous_test_evaluations=509,
        planned_additional_test_evaluations=18, test_usage='development_feedback_not_blind',
        execution_groups=groups_for(plan['tasks']), test_schedule='per_data_group_train_freeze_test')
    if any(plan.get(k)!=v for k,v in required.items()):
        raise ValueError('v16 plan contract')
    ids = [t['id'] for t in plan['tasks']]
    if plan['resource_plan']['waves'] != [[n] for n in ids] or plan['resource_plan']['test_task_ids'] != ids:
        raise ValueError('v16 waves')
    for t in plan['tasks']:
        validate_task(t)
    cached_rows(plan)

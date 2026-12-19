"""Block-internal fusion. Only MODELS are dispatched, references retain their own producers."""
import copy
from . import bd_spec_v16 as parent, bd_spec_v11 as pair, bd_spec_v14 as hidden
from .imports import sha
from .runtime_io import read

REVISION = 'ch4_v10_bd_innerpair_v17'
SCOPE = 'm7-bd-innerpair-v17-with-ablations-22-v1'
BASE_COMMIT = '80248f109870475434b171e54d0d79d11ce2e943'
PARENT_SHA = '080ae44275d88d3e73715cee9b95c86985accc3235cc8d1c3a8db892baec1844'
MODELS = (REVISION, REVISION+'_post_filter', REVISION+'_late_injection')
CONTROLS = {
    'v14_reference': (REVISION+'_v14_reference', hidden.REVISION, *parent.CONTROLS['v14_reference'][2:]),
}
ALL_MODELS = (*MODELS, *(row[0] for row in CONTROLS.values()))
POSTRUN = dict(parent.POSTRUN,
    internal_only='complete v1-v17, no thesis version evolution',
    paired=['full vs post_filter', 'full vs late_injection; post_filter vs late_injection', *CONTROLS],
    limits='separate training, single seed, no factorial; configuration comparisons only',
    CHARGED='six cities, equal macro and signed contributions',
    PEMS04='P1-P12, near/mid/far absolute and relative gaps',
    validation='hidden_fusion by historical slot, same forward, no test observation')


INSERT = dict(full='pre_V', post_filter='post_V_pre_FFN2',
              late_injection='post_block', v14_reference='original_v14')


def ablation(model):
    if model not in ALL_MODELS:
        raise ValueError('v17 model')
    return None if model == REVISION else model[len(REVISION)+1:]


def transform(original, model=REVISION):
    task = copy.deepcopy(original)
    task.update(model=model, model_revision=model, ablation=ablation(model),
                id=f"{task['domain']}-H{task['H']}-{model}-s2024")
    spec = pair.spatial_spec(task['domain'], task['features'], task['P'])
    mode = ablation(model) or 'full'
    if mode != 'full' and task['domain'] not in ('UrbanEV', 'PEMS08'):
        raise ValueError('control scope')
    spec.update(revision=REVISION, pair_enabled=True, insertion=INSERT[mode], read_and_inject=INSERT[mode])
    spec['D']['contrast'].update(enabled=False, scale='inactive, registration only')
    spec['D']['fusion'] = dict(mode=mode, source='Henc' if mode in CONTROLS else 'h',
                               target_only=True, original_skip=True,
                               validation=None if mode in CONTROLS else 'hidden_fusion')
    task['structure']['space'] = spec
    return task


def expected_tasks(previous):
    tasks = [t for t in previous['tasks'] if t['model'] == parent.REVISION]
    return ([transform(t, m) for m in MODELS for t in tasks[:4]]
            + [transform(t) for t in tasks[4:-1]]
            + [transform(tasks[-1], m) for m in MODELS])


def validate_task(task, metadata=None):
    if task != transform(task, task['model']):
        raise ValueError('innerpair task identity')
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
    if len(controls) != 5 or package['test_evaluations_new'] != 0:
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
        raise ValueError('v16 parent')
    if plan['tasks'] != expected_tasks(read(ref['path'])) or len(plan['tasks']) != 22:
        raise ValueError('v17 fresh order')
    required = dict(scope=SCOPE, model_revision=REVISION, models=list(MODELS),
        postrun_analysis=POSTRUN, development_base_commit=BASE_COMMIT,
        training_jobs=22, formal_test_evaluations=22, max_run_epochs=1700,
        proposed_max_optimizer_updates=681400, previous_test_evaluations=527,
        planned_additional_test_evaluations=22, test_usage='development_feedback_not_blind',
        execution_groups=groups_for(plan['tasks']), test_schedule='per_data_group_train_freeze_test')
    if any(plan.get(k)!=v for k,v in required.items()):
        raise ValueError('v17 plan contract')
    ids = [t['id'] for t in plan['tasks']]
    if plan['resource_plan']['waves'] != [[n] for n in ids] or plan['resource_plan']['test_task_ids'] != ids:
        raise ValueError('v17 waves')
    for t in plan['tasks']:
        validate_task(t)
    cached_rows(plan)

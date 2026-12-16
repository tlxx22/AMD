"""Hidden pair full only. Historical controls have distinct logical and producer keys."""
import copy
from . import bd_spec_v13 as parent, bd_spec_v11 as pair, bd_spec_v8 as calendar
from .imports import sha
from .runtime_io import read

REVISION = 'ch4_v10_bd_hiddenpair_v14'
SCOPE = 'm7-bd-hiddenpair-v14-full-12-v1'
BASE_COMMIT = 'd2d8f4404a96ba33c021f8076504b950034a429c'
PARENT_SHA = 'c6d3d631f00b64d5bb5742d8668c9b1cac0b7679fed3523346bf6494d19ea677'
MODELS = (REVISION,)
V8 = ('893bbdaf108e93f00a9ac28a8ca4792e7325eacd', 'ce81500d0e6bb966cc06e1119358663576583e7ec50f3f02dfd06eaea3a8fccd')
V11 = ('510b916ace3dc0bce08f869f112e688cf44f0653', '2ccf8531e83048ecdf66224b60178b2cacd6779093b76e3b10f8284449bacb0c')
CONTROLS = {
    'E00': (REVISION+'_no_pair', calendar.REVISION, *V8),
    'E11': (REVISION+'_with_contrast', pair.REVISION, *V11),
    'E01': (REVISION+'_no_pair_with_contrast', pair.REVISION+'_no_pair', *V11),
}
ALL_MODELS = (REVISION, *(row[0] for row in CONTROLS.values()))
POSTRUN = dict(parent.POSTRUN,
    internal_only='all full versions v1-v14, no thesis version evolution',
    paired=['E00/E10','E11/E10','E01/E10'],
    effects='100*(control/full-1), null at zero; raw pair E10-E00,E11-E01; contrast E01-E00,E11-E10; J=E11-E10-E01+E00',
    limits='Urban four H and PEMS08 only, separately trained, single seed, no test selection')


def ablation(model):
    if model not in ALL_MODELS:
        raise ValueError('v14 model')
    return None if model == REVISION else model[len(REVISION)+1:]


def transform(original, model=REVISION):
    task = copy.deepcopy(original)
    task.update(model=model, model_revision=model, ablation=ablation(model),
                id=f"{task['domain']}-H{task['H']}-{model}-s2024")
    spec = pair.spatial_spec(task['domain'], task['features'], task['P'])
    spec.update(revision=REVISION, read_and_inject='target post-block, original head/U/full denorm',
                pair_enabled=model in (REVISION, ALL_MODELS[2]))
    contrast = spec['D']['contrast']
    contrast.update(scale='unscaled when enabled', enabled=model in ALL_MODELS[2:])
    task['structure']['space'] = spec
    return task


def expected_tasks(previous):
    return [transform(t) for t in previous['tasks'] if t['model']==parent.REVISION]


def validate_task(task, metadata=None):
    if task != transform(task, task['model']):
        raise ValueError('hiddenpair task identity')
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
    if len(controls) != 15 or package['test_evaluations_new'] != 0:
        raise ValueError('cache coverage')
    tasks = [t for t in plan['tasks'] if t['domain'] in ('UrbanEV','PEMS08')]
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
        raise ValueError('v13 parent')
    if plan['tasks'] != expected_tasks(read(ref['path'])) or len(plan['tasks']) != 12:
        raise ValueError('v14 fresh full only')
    required = dict(scope=SCOPE, model_revision=REVISION, models=list(MODELS),
        postrun_analysis=POSTRUN, development_base_commit=BASE_COMMIT,
        training_jobs=12, formal_test_evaluations=12, max_run_epochs=900,
        proposed_max_optimizer_updates=370400, previous_test_evaluations=475,
        planned_additional_test_evaluations=12, test_usage='development_feedback_not_blind',
        execution_groups=groups_for(plan['tasks']), test_schedule='per_data_group_train_freeze_test')
    if any(plan.get(k)!=v for k,v in required.items()):
        raise ValueError('v14 plan contract')
    ids = [t['id'] for t in plan['tasks']]
    if plan['resource_plan']['waves'] != [[n] for n in ids] or plan['resource_plan']['test_task_ids'] != ids:
        raise ValueError('v14 waves')
    for t in plan['tasks']:
        validate_task(t)
    cached_rows(plan)

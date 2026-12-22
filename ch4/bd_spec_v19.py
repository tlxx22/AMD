# One frozen parent and three fresh configurations. No cached controls.
import copy
from . import bd_spec_v18 as parent, bd_spec_v11 as pair
from .imports import sha
from .runtime_io import read

REVISION = 'ch4_v10_bd_basisview_v19'
SCOPE = 'm7-bd-basisview-v19-with-module-ablations-22-v1'
BASE_COMMIT = '288950ea30839c3270ac5455a319559241ab5321'
PARENT_SHA = '567fbf3a1335d26e54c57b65faaca65c96675cecd7e91f67e8a29c8c7952ccff'
MODELS = ALL_MODELS = (REVISION, REVISION+'_no_B', REVISION+'_no_D')
POSTRUN = dict(parent.POSTRUN,
    internal_only='complete v1-v19, no thesis version evolution',
    paired=['full vs no_B', 'full vs no_D'],
    validation='Henc, basis and view aggregates where applicable, strict-best nodes, no test observation')


def ablation(model):
    if model not in ALL_MODELS:
        raise ValueError('v19 model')
    return None if model == REVISION else model[len(REVISION)+1:]


def transform(original, model=REVISION):
    task = copy.deepcopy(original)
    task.update(model=model, model_revision=model, ablation=ablation(model),
                id=f"{task['domain']}-H{task['H']}-{model}-s2024")
    mode = ablation(model) or 'full'
    if mode != 'full' and task['domain'] not in ('UrbanEV', 'PEMS08'):
        raise ValueError('control scope')
    task['structure']['space'] = dict(
        revision=REVISION, mode=mode, K=12, width=64, source='Henc', injection='post_block_target',
        shared=dict(value='masked S,c', output='zero initial', seed=39070),
        B=None if mode=='no_B' else dict(seed=39081, rank=16, modes=5, query=16,
            calendar_widths=[8,8], qr='reduced signed columns', gain='tanh',
            support='all valid same slot including self', centering='bilateral plus common'),
        D=None if mode=='no_D' else dict(seed=39082, views=['M','Z-M','Z'],
            gate=['Z','M','safe_c','rho','historical sin cos'], hidden=32),
        connection=dict(no_B='broadcast valid same slot mean', no_D='R=M',
                        full='basis to three views')[mode], validation='basisview-v19-1')
    return task


def expected_tasks(previous):
    tasks = [t for t in previous['tasks'] if t['model'] == parent.REVISION]
    return ([transform(t, m) for m in MODELS for t in tasks[:4]]
            + [transform(t) for t in tasks[4:-1]]
            + [transform(tasks[-1], m) for m in MODELS])


def validate_task(task, metadata=None):
    if task != transform(task, task['model']):
        raise ValueError('basisview task identity')
    return pair.validate_task(pair.transform(task, pair.REVISION), metadata)


def scientific(task):
    t = copy.deepcopy(task)
    for k in ('id','model','model_revision','ablation'):
        del t[k]
    del t['structure']['space']
    return t


groups_for = parent.groups_for


def validate_fixed_plan(plan):
    ref = plan['parent_development_plan']
    if ref['sha256'] != PARENT_SHA or sha(ref['path']) != PARENT_SHA:
        raise ValueError('v18 parent')
    if plan['tasks'] != expected_tasks(read(ref['path'])) or len(plan['tasks']) != 22:
        raise ValueError('v19 fresh order')
    required = dict(scope=SCOPE, model_revision=REVISION, models=list(MODELS),
        postrun_analysis=POSTRUN, development_base_commit=BASE_COMMIT,
        training_jobs=22, formal_test_evaluations=22, max_run_epochs=1700,
        proposed_max_optimizer_updates=681400, previous_test_evaluations=571,
        planned_additional_test_evaluations=22, test_usage='development_feedback_not_blind',
        execution_groups=groups_for(plan['tasks']), test_schedule='per_data_group_train_freeze_test')
    if any(plan.get(k)!=v for k,v in required.items()):
        raise ValueError('v19 plan contract')
    ids = [t['id'] for t in plan['tasks']]
    if plan['resource_plan']['waves'] != [[n] for n in ids] or plan['resource_plan']['test_task_ids'] != ids:
        raise ValueError('v19 waves')
    for t in plan['tasks']:
        validate_task(t)
    if 'reused_results' in plan or plan['resource_plan']['startup_min_free_mib'] != 57344:
        raise ValueError('v19 resources or cache')

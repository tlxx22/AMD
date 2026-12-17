"""Exact approved messagegate-v15, exact22 fresh only."""
import copy
from . import bd_spec_v14 as previous
REVISION = 'ch4_v10_bd_messagegate_v15'
SCOPE = 'm7-bd-messagegate-v15-with-ablations-22-v1'
MODELS = (REVISION, REVISION+'_static_gate', REVISION+'_headwise')
ALL_MODELS = MODELS
PARENT_SHA = 'a6799dcf10896a8e3ef8f0df0f3e0db0c2ab78e337f44ac690c570edbeea716f'
BASE_COMMIT = '271732a39da3cde54111b37b555edb68221f2449'
GROUP_DOMAINS = previous.parent.GROUP_DOMAINS
POSTRUN = {
    'main_comparison': '17 fixed references + full; single thesis table, tied minimum ranks',
    'internal_only': 'all completed full models, v1 through v14, ModernTCN-UV-v10; no thesis version evolution',
    'UrbanEV': 'all four H for full; only equal-weight four-H means in ablation text/figures',
    'PEMS08': 'overall, all 12 positions and near/far ranges; retain opposite directions',
    'paired': ['full vs static_gate', 'full vs headwise'],
    'effects': '100*(ablation/full-1); secondary reference denominators explicit',
    'limits': 'no factorial interaction; single seed; separate EV vs PEMS and gate condition and granularity controls; no automatic target',
}


def ablation(model):
    if model not in ALL_MODELS: raise ValueError('exact v15 revision')
    return None if model == REVISION else model[len(REVISION)+1:]


def transform(original, model):
    task = previous.transform(original)
    task.update(model=model, model_revision=model, ablation=ablation(model),
                id=f"{task['domain']}-H{task['H']}-{model}-s2024")
    spec = task['structure']['space']
    spec.update(revision=REVISION, init='v14 common exact, private CPU 39038 Q Xavier, rest zero',
                initialization='B keeps v14 original construction order',
                calendar_initialization='v14 shared embeddings and B',
                D=dict(Q=[32,144+spec['state_dim']], C_D=[32,16], G=[64,32], O=[64,64],
                       biases=['Q','G'], inputs=['S','m','c','receiver'],
                       pre='Q(inputs)+C_D(g)', logits='G(GELU_exact(pre))',
                       gate={'full':'sigmoid(logits)', 'static_gate':'0.5 bypass',
                             'headwise':'sigmoid(mean logits within each head)'}[ablation(model) or 'full'],
                       delta='available ? O(gate*m) : 0', validation='message_gate history moments'))
    return task


def expected_tasks(parent):
    tasks = parent['tasks']
    return ([transform(t, mode) for mode in MODELS for t in tasks[:4]]
            + [transform(t, REVISION) for t in tasks[4:-1]]
            + [transform(tasks[-1], mode) for mode in MODELS])


groups_for = previous.groups_for


def validate_task(task, metadata=None):
    if task != transform(task, task['model']):
        raise ValueError('messagegate identity')
    return previous.validate_task(previous.transform(task), metadata)


def validate_fixed_plan(plan):
    from .runtime_io import read
    from .imports import sha
    if plan.get('scope')!=SCOPE or plan.get('model_revision')!=REVISION or plan['models']!=list(MODELS): raise ValueError('exact22 v15 scope/models')
    if plan.get('postrun_analysis')!=POSTRUN: raise ValueError('v15 postrun contract')
    parent=plan['parent_development_plan']
    if parent['sha256']!=PARENT_SHA or sha(parent['path'])!=PARENT_SHA: raise ValueError('frozen v14 parent')
    if plan['tasks']!=expected_tasks(read(parent['path'])): raise ValueError('exact22 v15 scientific transformation')
    if plan.get('execution_groups')!=groups_for(plan['tasks']) or plan.get('test_schedule')!='per_data_group_train_freeze_test': raise ValueError('exact nine groups')
    if plan.get('development_base_commit')!=BASE_COMMIT: raise ValueError('actual v15 development base')
    if (plan.get('training_jobs'),plan.get('formal_test_evaluations'),plan.get('max_run_epochs'),plan.get('proposed_max_optimizer_updates'))!=(22,22,1700,681400): raise ValueError('exact22 v15 budget')
    if (plan.get('previous_test_evaluations'),plan.get('planned_additional_test_evaluations'),plan.get('test_usage'))!=(487,22,'development_feedback_not_blind'): raise ValueError('v15 test ledger')
    if any(k in plan for k in ('reused_results', 'cached_controls')):
        raise ValueError('no v15 cached controls')
    for t in plan['tasks']: validate_task(t)

    ids = [t['id'] for t in plan['tasks']]
    if plan['resource_plan']['waves'] != [[i] for i in ids] or plan['resource_plan']['test_task_ids'] != ids:
        raise ValueError('v15 waves')

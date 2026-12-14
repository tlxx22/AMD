"""Exact approved scaleread-v12, exact22 fresh and five v11 full cached controls."""
import copy
from . import bd_spec_v11 as previous
REVISION = 'ch4_v10_bd_scaleread_v12'
SCOPE = 'm7-bd-scaleread-v12-with-ablations-22-v1'
MODELS = (REVISION, REVISION+'_unbounded', REVISION+'_constant_condition')
CONTROL_REVISION = REVISION+'_v11_reference'
ALL_MODELS = (*MODELS, CONTROL_REVISION)
PARENT_SHA = '2ccf8531e83048ecdf66224b60178b2cacd6779093b76e3b10f8284449bacb0c'
BASE_COMMIT = '510b916ace3dc0bce08f869f112e688cf44f0653'
GROUP_DOMAINS = previous.GROUP_DOMAINS
POSTRUN = {
    'main_comparison': '17 fixed references + full; single thesis table, tied minimum ranks',
    'internal_only': 'all completed full models, v8 through v11, ModernTCN-UV-v10; no thesis version evolution',
    'UrbanEV': 'all four H for full; only equal-weight four-H means in ablation text/figures',
    'PEMS08': 'overall, all 12 positions and near/far ranges; retain opposite directions',
    'paired': ['full vs unbounded', 'full vs constant_condition', 'full vs v11 full reference'],
    'effects': '100*(ablation/full-1); secondary reference denominators explicit',
    'limits': 'no factorial interaction; single seed; separate EV vs PEMS and scale effects; no automatic target',
}


def ablation(model):
    if model not in ALL_MODELS: raise ValueError('exact v12 revision')
    return None if model == REVISION else model[len(REVISION)+1:]


def spatial_spec(domain, features, pred_len):
    spec=copy.deepcopy(previous.spatial_spec(domain,features,pred_len));spec['revision']=REVISION
    spec['D']['contrast'].update(
        scale='r0 + g(sigma)*r1 after denorm; detached target RevIN sigma',
        A=[pred_len,96], A_init='zeros, independent, bias free',
        coefficients=dict(full='(sigma-1)/(sigma+1)', unbounded='sigma-1',
                          constant_condition='1', v11_reference='bypass A'))
    return spec


def transform(original, model):
    t=copy.deepcopy(original)
    t.update(model=model,model_revision=model,id=f"{t['domain']}-H{t['H']}-{model}-s2024",ablation=ablation(model))
    t['structure']['space']=spatial_spec(t['domain'],t['features'],t['P'])
    return t


def expected_tasks(parent):
    mapping = dict(zip(previous.MODELS, MODELS))
    return [transform(t, mapping[t['model']]) for t in parent['tasks']]


def groups_for(tasks): return previous.groups_for(tasks)


def validate_task(task, metadata=None):
    name=task['model']
    if name not in ALL_MODELS or task.get('model_revision')!=name or task.get('ablation')!=ablation(name): raise ValueError('v12 revision/ablation')
    if task['structure']['space']!=spatial_spec(task['domain'],task['features'],task['P']): raise ValueError('v12 exact specification')
    t=copy.deepcopy(task);t.update(model=previous.REVISION,model_revision=previous.REVISION,ablation=None)
    t['structure']['space']=previous.spatial_spec(t['domain'],t['features'],t['P'])
    previous.validate_task(t,metadata)
    return True


def validate_fixed_plan(plan):
    from .runtime_io import read
    from .imports import sha
    if plan.get('scope')!=SCOPE or plan.get('model_revision')!=REVISION or plan['models']!=list(MODELS): raise ValueError('exact22 v12 scope/models')
    if plan.get('postrun_analysis')!=POSTRUN: raise ValueError('v12 postrun contract')
    parent=plan['parent_development_plan']
    if parent['sha256']!=PARENT_SHA or sha(parent['path'])!=PARENT_SHA: raise ValueError('frozen v11 parent')
    if plan['tasks']!=expected_tasks(read(parent['path'])): raise ValueError('exact22 v12 scientific transformation')
    if plan.get('execution_groups')!=groups_for(plan['tasks']) or plan.get('test_schedule')!='per_data_group_train_freeze_test': raise ValueError('exact nine groups')
    if plan.get('development_base_commit')!=BASE_COMMIT: raise ValueError('actual v12 development base')
    if (plan.get('training_jobs'),plan.get('formal_test_evaluations'),plan.get('max_run_epochs'),plan.get('proposed_max_optimizer_updates'))!=(22,22,1700,681400): raise ValueError('exact22 v12 budget')
    if (plan.get('previous_test_evaluations'),plan.get('planned_additional_test_evaluations'),plan.get('test_usage'))!=(431,22,'development_feedback_not_blind'): raise ValueError('v12 test ledger')
    ref=plan['reused_results']
    if sha(ref['path'])!=ref['sha256']: raise ValueError('cached source bytes')
    reused=read(ref['path']);controls=reused['cached_controls']
    if [(c['domain'],c['H']) for c in controls]!=[('UrbanEV',3),('UrbanEV',6),('UrbanEV',9),('UrbanEV',12),('PEMS08',1)] or reused['test_evaluations_new']!=0: raise ValueError('five exact v11 full controls')
    for c in controls:
        original = next(t for t in read(parent['path'])['tasks'] if t['id']==c['task_id'])
        if (c['scientific_task']!=original or original['model']!=previous.REVISION or
            (original['domain'],original['H'])!=(c['domain'],c['H']) or c['config_sha256']!=PARENT_SHA):
            raise ValueError('cached task binding')
        if (c['model']!=previous.REVISION or c['control_revision']!=CONTROL_REVISION or
            c['producer_commit']!=BASE_COMMIT or c['new_train'] or c['new_test']): raise ValueError('cached v11 full producer/fresh conflict')
    for t in plan['tasks']: validate_task(t)

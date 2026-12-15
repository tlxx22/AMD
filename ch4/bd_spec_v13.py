"""Exact approved forecasttransport-v13, exact22 fresh only."""
import copy
from . import bd_spec_v12 as previous
REVISION = 'ch4_v10_bd_forecasttransport_v13'
SCOPE = 'm7-bd-forecasttransport-v13-with-ablations-22-v1'
MODELS = (REVISION, REVISION+'_history_transport', REVISION+'_linear_response')
ALL_MODELS = MODELS
PARENT_SHA = '772872d5d00344fb43f37ce5322f1f0235df423d97f28fcb9d23e8e8d47324d7'
BASE_COMMIT = '69f76820608cca7d8371e6386633053326235fa7'
GROUP_DOMAINS = previous.GROUP_DOMAINS
POSTRUN = {
    'main_comparison': '17 fixed references + full; single thesis table, tied minimum ranks',
    'internal_only': 'all completed full models, v8 through v12, ModernTCN-UV-v10; no thesis version evolution',
    'UrbanEV': 'all four H for full; only equal-weight four-H means in ablation text/figures',
    'PEMS08': 'overall, all 12 positions and near/far ranges; retain opposite directions',
    'paired': ['full vs history_transport', 'full vs linear_response'],
    'effects': '100*(ablation/full-1); secondary reference denominators explicit',
    'limits': 'no factorial interaction; single seed; separate EV vs PEMS and transport and response controls; no automatic target',
}


def ablation(model):
    if model not in ALL_MODELS: raise ValueError('exact v13 revision')
    return None if model == REVISION else model[len(REVISION)+1:]


def spatial_spec(domain, features, pred_len):
    old = previous.spatial_spec(domain, features, pred_len)
    spec = {k: old[k] for k in ('K','state','state_dim','state_profile','channels','temporal_parameters')}
    spec.update(revision=REVISION, insertion='after full native head/U/denorm, target only',
                mask='any historical target valid; source and receiver',
                init='isolated CPU 39035 reset, Xavier linear, embedding std .02, zero calendar/gate/output',
                B=dict(history=32, identity=16, historical_calendar=[288 if pred_len==12 else 24,7],
                       heads=4, routes=16, width=16, kernel='exp(8 phi(Q) phi(K)^T)',
                       packed=16*pred_len+1, source='GELU(value([xS,qT]))',
                       route='ell + query([xR,qT,u]) keybar^T / 4', gate='sigmoid(pair_gate(xR))',
                       history_transport='zero qT/u only in B'),
                D=dict(width=32, condition='[xR,qT,u]', shared='M',
                       full='wo(GELU(R+M m)-GELU(R+M own))',
                       linear_response='wo(M(m-own))'))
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
    if name not in ALL_MODELS or task.get('model_revision')!=name or task.get('ablation')!=ablation(name): raise ValueError('v13 revision/ablation')
    if task['structure']['space']!=spatial_spec(task['domain'],task['features'],task['P']): raise ValueError('v13 exact specification')
    t=copy.deepcopy(task);t.update(model=previous.REVISION,model_revision=previous.REVISION,ablation=None)
    t['structure']['space']=previous.spatial_spec(t['domain'],t['features'],t['P'])
    previous.validate_task(t,metadata)
    return True


def validate_fixed_plan(plan):
    from .runtime_io import read
    from .imports import sha
    if plan.get('scope')!=SCOPE or plan.get('model_revision')!=REVISION or plan['models']!=list(MODELS): raise ValueError('exact22 v13 scope/models')
    if plan.get('postrun_analysis')!=POSTRUN: raise ValueError('v13 postrun contract')
    parent=plan['parent_development_plan']
    if parent['sha256']!=PARENT_SHA or sha(parent['path'])!=PARENT_SHA: raise ValueError('frozen v12 parent')
    if plan['tasks']!=expected_tasks(read(parent['path'])): raise ValueError('exact22 v13 scientific transformation')
    if plan.get('execution_groups')!=groups_for(plan['tasks']) or plan.get('test_schedule')!='per_data_group_train_freeze_test': raise ValueError('exact nine groups')
    if plan.get('development_base_commit')!=BASE_COMMIT: raise ValueError('actual v13 development base')
    if (plan.get('training_jobs'),plan.get('formal_test_evaluations'),plan.get('max_run_epochs'),plan.get('proposed_max_optimizer_updates'))!=(22,22,1700,681400): raise ValueError('exact22 v13 budget')
    if (plan.get('previous_test_evaluations'),plan.get('planned_additional_test_evaluations'),plan.get('test_usage'))!=(453,22,'development_feedback_not_blind'): raise ValueError('v13 test ledger')
    if any(k in plan for k in ('reused_results', 'cached_controls')):
        raise ValueError('no v13 cached controls')
    for t in plan['tasks']: validate_task(t)

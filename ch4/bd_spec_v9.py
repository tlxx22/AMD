"""Exact approved slotroute-v9, exact22 fresh and five v8 full double-disabled cached controls."""
import copy
from . import bd_spec_v8 as v8
from .bd_spec import validate_profile, profile_for
REVISION = 'ch4_v10_bd_slotroute_v9'
SCOPE = 'm7-bd-slotroute-v9-with-ablations-22-v1'
MODELS = (REVISION, REVISION+'_no_slot_key', REVISION+'_no_route_time')
CONTROL_REVISION = REVISION+'_no_slot_key_no_route_time'
ALL_MODELS = (*MODELS, CONTROL_REVISION)
PARENT_SHA = 'ce81500d0e6bb966cc06e1119358663576583e7ec50f3f02dfd06eaea3a8fccd'
BASE_COMMIT = 'cc8ba82ba9070f75a64eae881f66373d0ac7fb13'
GROUP_DOMAINS = v8.GROUP_DOMAINS


def ablation(model):
    if model not in ALL_MODELS: raise ValueError('exact v9 revision')
    return None if model == REVISION else model[len(REVISION)+1:]


def spatial_spec(domain, features, pred_len):
    spec=copy.deepcopy(v8.spatial_spec(domain,features,pred_len));spec['revision']=REVISION
    spec['B']['slot_key'] = dict(shape=[4,16,16], score='L + Z.dot(V_k)/4', init='zeros')
    spec['B']['route_time'] = dict(matrix=[4,16,16], lag_bias=[4,16,11], init='zeros',
        score='C_k.T M_h C_t / 4 + bias[k-t]; bias[0]=0', support='live k and live t<=k',
        read='C + (time_softmax - legal_uniform) @ C; used for both matching and value')
    spec['B'].update(
        beta='masked_source_softmax(L + Z.dot(V_k)/4 if A enabled else original L)',
        alpha='softmax_routes(original_ell + dot(Wc[S;c], context_used)/4)',
        message='C=beta @ V; context_used=centered_time(C) if T enabled else C; message=alpha @ context_used',
        limitations='fixed-weight node transfer per head and ordered slot pair factors through 16 routes')
    spec['slotroute_initialization'] = 'after v8 common; register zero Z/M/relative bias without RNG draws'
    spec['read_and_inject'] = 'all read final time H with v8 calendar and late target injection'
    spec.pop('no_calendar_control')
    return spec


def transform(original, model):
    t=copy.deepcopy(original)
    t.update(model=model,model_revision=model,id=f"{t['domain']}-H{t['H']}-{model}-s2024",ablation=ablation(model))
    t['structure']['space']=spatial_spec(t['domain'],t['features'],t['P'])
    return t


def expected_tasks(parent):
    full={(t['domain'],t['H']):t for t in parent['tasks'] if t['model']==v8.REVISION}
    return [transform(full[d,h],m) for d in GROUP_DOMAINS
            for m in (MODELS if d in ('UrbanEV','PEMS08') else MODELS[:1])
            for h in ((3,6,9,12) if d=='UrbanEV' else (1,))]


def groups_for(tasks): return v8.groups_for(tasks)


def validate_task(task, metadata=None):
    name=task['model']
    if name not in ALL_MODELS or task.get('model_revision')!=name or task.get('ablation')!=ablation(name): raise ValueError('v9 revision/ablation')
    if task['structure']['space']!=spatial_spec(task['domain'],task['features'],task['P']): raise ValueError('v9 exact specification')
    t=copy.deepcopy(task);t.update(model=v8.REVISION,model_revision=v8.REVISION,ablation=None)
    t['structure']['space']=v8.spatial_spec(t['domain'],t['features'],t['P'])
    v8.validate_task(t,metadata)
    return True


def validate_fixed_plan(plan):
    from .runtime_io import read
    from .imports import sha
    if plan.get('scope')!=SCOPE or plan.get('model_revision')!=REVISION or plan['models']!=list(MODELS): raise ValueError('exact22 v9 scope/models')
    parent=plan['parent_development_plan']
    if parent['sha256']!=PARENT_SHA or sha(parent['path'])!=PARENT_SHA: raise ValueError('frozen v8 parent')
    if plan['tasks']!=expected_tasks(read(parent['path'])): raise ValueError('exact22 v9 scientific transformation')
    if plan.get('execution_groups')!=groups_for(plan['tasks']) or plan.get('test_schedule')!='per_data_group_train_freeze_test': raise ValueError('exact nine groups')
    if plan.get('development_base_commit')!=BASE_COMMIT: raise ValueError('actual v9 development base')
    if (plan.get('training_jobs'),plan.get('formal_test_evaluations'),plan.get('max_run_epochs'),plan.get('proposed_max_optimizer_updates'))!=(22,22,1700,681400): raise ValueError('exact22 v9 budget')
    if (plan.get('previous_test_evaluations'),plan.get('planned_additional_test_evaluations'),plan.get('test_usage'))!=(365,22,'development_feedback_not_blind'): raise ValueError('v9 test ledger')
    ref=plan['reused_results']
    if sha(ref['path'])!=ref['sha256']: raise ValueError('cached source bytes')
    reused=read(ref['path']);controls=reused['cached_controls']
    if [(c['domain'],c['H']) for c in controls]!=[('UrbanEV',3),('UrbanEV',6),('UrbanEV',9),('UrbanEV',12),('PEMS08',1)] or reused['test_evaluations_new']!=0: raise ValueError('five exact double-off controls')
    for c in controls:
        if (c['model']!=v8.REVISION or c['control_revision']!=CONTROL_REVISION or
            c['producer_commit']!='893bbdaf108e93f00a9ac28a8ca4792e7325eacd' or c['new_train'] or c['new_test']): raise ValueError('cached v8 full producer/fresh conflict')
    for t in plan['tasks']: validate_task(t)

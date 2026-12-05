"""Exact approved contextread-v7, exact22 fresh and five v6 no-context cached controls."""
import copy
from . import bd_spec_v6 as v6
from .bd_spec import validate_profile, profile_for
REVISION = 'ch4_v10_bd_contextread_v7'
SCOPE = 'm7-bd-contextread-v7-with-ablations-22-v1'
MODELS = (REVISION, REVISION+'_static_response', REVISION+'_late_injection')
CONTROL_REVISION = REVISION+'_no_context'
ALL_MODELS = (*MODELS, CONTROL_REVISION)
PARENT_SHA = '77beb62a2ff7fb0abc57d8eaf68a6a29fadcca5007f6f0964ce33edd41fbb30c'
BASE_COMMIT = '8d76ace6fb9ac6176b69667e6919b6f59c013732'
GROUP_DOMAINS = v6.GROUP_DOMAINS


def ablation(model):
    if model not in ALL_MODELS: raise ValueError('exact v7 revision')
    return None if model == REVISION else model[len(REVISION)+1:]


def spatial_spec(domain, features, pred_len):
    spec=copy.deepcopy(v6.spatial_spec(domain,features,pred_len));spec['revision']=REVISION
    ds=spec['state_dim']
    spec['B'].update(context_query=[64,64+ds],context_query_bias=False,context_query_init='zero_after_v6_common;isolated_CPU39029',
        alpha='softmax_routes(original_ell + dot(Wc[S;c], C)/4)',
        message='C=beta*V;alpha_new*C;C_differentiable_in_score;no_N_squared_no_P',
        limitations='fixed-input relation rank_per_head_at_most16;not_dense_softmax_QK_exact;no_graph_or_window_external_information')
    spec['no_context_control']='explicit_v6_aggregate;registered_Wc_unused_grad_None'
    return spec


def transform(original, model):
    t=copy.deepcopy(original)
    t.update(model=model,model_revision=model,id=f"{t['domain']}-H{t['H']}-{model}-s2024",ablation=ablation(model))
    t['structure']['space']=spatial_spec(t['domain'],t['features'],t['P'])
    return t


def expected_tasks(parent):
    full={(t['domain'],t['H']):t for t in parent['tasks'] if t['model']==v6.REVISION}
    return [transform(full[d,h],m) for d in GROUP_DOMAINS
            for m in (MODELS if d in ('UrbanEV','PEMS08') else MODELS[:1])
            for h in ((3,6,9,12) if d=='UrbanEV' else (1,))]


def groups_for(tasks): return v6.groups_for(tasks)


def validate_task(task, metadata=None):
    name=task['model']
    if name not in ALL_MODELS or task.get('model_revision')!=name or task.get('ablation')!=ablation(name): raise ValueError('v7 revision/ablation')
    if task['structure']['space']!=spatial_spec(task['domain'],task['features'],task['P']): raise ValueError('v7 exact specification')
    t=copy.deepcopy(task);t.update(model=v6.REVISION,model_revision=v6.REVISION,ablation=None)
    t['structure']['space']=v6.spatial_spec(t['domain'],t['features'],t['P'])
    v6.validate_task(t,metadata)
    return True


def validate_fixed_plan(plan):
    from .runtime_io import read
    from .imports import sha
    if plan.get('scope')!=SCOPE or plan.get('model_revision')!=REVISION or plan['models']!=list(MODELS): raise ValueError('exact22 v7 scope/models')
    parent=plan['parent_development_plan']
    if parent['sha256']!=PARENT_SHA or sha(parent['path'])!=PARENT_SHA: raise ValueError('frozen v6 parent')
    if plan['tasks']!=expected_tasks(read(parent['path'])): raise ValueError('exact22 v7 scientific transformation')
    if plan.get('execution_groups')!=groups_for(plan['tasks']) or plan.get('test_schedule')!='per_data_group_train_freeze_test': raise ValueError('exact nine groups')
    if plan.get('development_base_commit')!=BASE_COMMIT: raise ValueError('actual v7 development base')
    if (plan.get('training_jobs'),plan.get('formal_test_evaluations'),plan.get('max_run_epochs'),plan.get('proposed_max_optimizer_updates'))!=(22,22,1700,681400): raise ValueError('exact22 v7 budget')
    if (plan.get('previous_test_evaluations'),plan.get('planned_additional_test_evaluations'),plan.get('test_usage'))!=(321,22,'development_feedback_not_blind'): raise ValueError('v7 test ledger')
    ref=plan['reused_results']
    if sha(ref['path'])!=ref['sha256']: raise ValueError('cached source bytes')
    reused=read(ref['path']);controls=reused['cached_controls']
    if [(c['domain'],c['H']) for c in controls]!=[('UrbanEV',3),('UrbanEV',6),('UrbanEV',9),('UrbanEV',12),('PEMS08',1)] or reused['test_evaluations_new']!=0: raise ValueError('five exact no-context controls')
    for c in controls:
        if (c['model']!=v6.REVISION or c['control_revision']!=CONTROL_REVISION or
            c['producer_commit']!='6f6780b3ca4b4500584873ccb06d0332af954ea8' or c['new_train'] or c['new_test']): raise ValueError('cached v6 producer/fresh conflict')
    for t in plan['tasks']: validate_task(t)

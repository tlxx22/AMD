"""Exact approved globalroute-v6, 27 fresh tasks, no cached fresh controls."""
import copy
from . import bd_spec_v5 as v5
from .bd_spec import validate_profile, profile_for
REVISION = 'ch4_v10_bd_globalroute_v6'
SCOPE = 'm7-bd-globalroute-v6-with-ablations-27-v1'
MODELS = (REVISION, REVISION+'_self_only', REVISION+'_static_response', REVISION+'_late_injection')
PARENT_SHA = '9803e3a0d9765c3c15672ff3bbbfe12c8fe1aeb98e02ca10fe288e348616312d'
BASE_COMMIT = 'ffddbba8e6d1755ca1552699a9cdacfc6bf6a338'
GROUP_DOMAINS = v5.GROUP_DOMAINS


def ablation(model):
    if model not in MODELS: raise ValueError('exact v6 revision')
    return None if model == REVISION else model[len(REVISION)+1:]


def spatial_spec(domain, features, pred_len):
    profile = profile_for(domain)
    ds = validate_profile(domain, profile, features, 0)
    return dict(revision=REVISION, state_profile=profile, state_dim=ds,
        state='reuse_history_state_pre_RevIN_processed_input', K=12, channels=64,
        insertion='target_stem_before_original_temporal_block',
        B=dict(support='all_nodes_including_self_no_geo_sem_support', heads=4, routes_per_head=16, value_dim=16,
            history=[32,12*(65+ds)], history_bias=True, embeddings=['receiver_Nx16','source_Nx16'],
            query=[64,48],key=[64,48],value=[64,64+ds],projection_bias=False,
            alpha='softmax_routes_of_query',beta='safe_source_softmax_key_at_each_k_mask_target_available',
            message='alpha_collect_distribute_beta_value_no_N_squared_no_P',
            limitations='rank_per_head_at_most16;QK_shared_across_k;not_dense_softmax_QK_exact'),
        D=dict(condition=[144+ds,32,8],condition_bias=True,activation='GELU_then_tanh',rank=8,
            W0=[64,64],L=[8,64],R=[64,8],Wo=[64,64],linear_bias=False,
            formula='Wo(W0*m+R((L*m)*gamma))',target_only=True),
        init='original_temporal_first;isolated_CPU39028;Xavier_linears;bias0;embedding_Normal_0_.02;W0_identity;Wo_only_zero',
        mask='finite_guard_before_source_softmax;receiver_injection_zero_if_unavailable',
        q_u_theta_omega=False, norm_head_u_denorm='original_once', temporal_parameters='fresh_joint_training')


def transform(original, model):
    t=copy.deepcopy(original)
    t.update(model=model,model_revision=model,id=f"{t['domain']}-H{t['H']}-{model}-s2024",ablation=ablation(model))
    t['structure']['space']=spatial_spec(t['domain'],t['features'],t['P'])
    return t


def expected_tasks(parent):
    full={(t['domain'],t['H']):t for t in parent['tasks'] if t['model']==v5.REVISION}
    return [transform(full[d,h],m) for d in GROUP_DOMAINS
            for m in (MODELS if d in ('UrbanEV','PEMS08') else MODELS[:1])
            for h in ((3,6,9,12) if d=='UrbanEV' else (1,))]


def groups_for(tasks): return v5.groups_for(tasks)


def validate_task(task, metadata=None):
    name=task['model']
    if name not in MODELS or task.get('model_revision')!=name or task.get('ablation')!=ablation(name): raise ValueError('v6 revision/ablation')
    if task['structure']['space']!=spatial_spec(task['domain'],task['features'],task['P']): raise ValueError('v6 exact specification')
    t=copy.deepcopy(task);t.update(model=v5.REVISION,model_revision=v5.REVISION,ablation=None)
    t['structure']['space']=v5.spatial_spec(t['domain'],t['features'],t['P'])
    v5.validate_task(t,metadata)
    return True


def validate_fixed_plan(plan):
    from .runtime_io import read
    from .imports import sha
    if plan.get('scope')!=SCOPE or plan.get('model_revision')!=REVISION or plan['models']!=list(MODELS): raise ValueError('exact27 scope/models')
    parent=plan['parent_development_plan']
    if parent['sha256']!=PARENT_SHA or sha(parent['path'])!=PARENT_SHA: raise ValueError('frozen v5 parent')
    if plan['tasks']!=expected_tasks(read(parent['path'])): raise ValueError('exact27 scientific transformation')
    if plan.get('execution_groups')!=groups_for(plan['tasks']) or plan.get('test_schedule')!='per_data_group_train_freeze_test': raise ValueError('exact nine groups')
    if plan.get('development_base_commit')!=BASE_COMMIT: raise ValueError('actual v6 development base')
    if (plan.get('training_jobs'),plan.get('formal_test_evaluations'),plan.get('max_run_epochs'),plan.get('proposed_max_optimizer_updates'))!=(27,27,2100,836900): raise ValueError('exact27 budget')
    if (plan.get('previous_test_evaluations'),plan.get('planned_additional_test_evaluations'),plan.get('test_usage'))!=(294,27,'development_feedback_not_blind'): raise ValueError('v6 test ledger')
    ref=plan['reused_results']
    if sha(ref['path'])!=ref['sha256']: raise ValueError('historical reference bytes')
    reused=read(ref['path'])
    if reused['cached_controls'] or reused['test_evaluations_new']!=0: raise ValueError('no v6 cached interventions or new reference evaluations')
    for t in plan['tasks']: validate_task(t)

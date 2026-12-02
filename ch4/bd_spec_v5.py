"""Fixed lagreadout-v5, two ablations, exact22 fresh + five reused v4 controls."""
import copy
from . import bd_spec_v4 as v4
REVISION='ch4_v10_bd_lagreadout_v5'
SCOPE='m7-bd-lagreadout-v5-with-ablations-22-v1'
MODELS=(REVISION,REVISION+'_no_lag_correction',REVISION+'_shared_readout')
PARENT_SHA='e440f52b2765e1da82ef9adaaa05ecb02961c390348c216299b3200756364cdd'
BASE_COMMIT='9ba2543e09cfa669f781582fa9b0158547f2a312'
GROUP_DOMAINS=v4.GROUP_DOMAINS


def ablation(model):
    if model not in MODELS:raise ValueError('exact v5 revision')
    return 'no_lag_correction' if model==MODELS[1] else 'shared_readout' if model==MODELS[2] else None


def spatial_spec(domain,features,pred_len):
    s=v4.spatial_spec(domain,features,pred_len);s['revision']=REVISION
    ds={'UrbanEV':20,'PEMS04':9,'PEMS08':9}.get(domain,11)
    s['lag_correction']=dict(Uz=[32,64+ds],Um=[32,64],bias=[32],wq=[32,1],wp=[32,1] if pred_len>1 else None,E=[4,32],
        init='local_CPU_RNG39027_after_v4_common;Xavier_Uz_Um_wq_wp;zero_bias_E',
        receiver='z_and_state_no_embedding',activation='GELU_after_receiver_mu_q_u_before_E',
        formula='m0_original_joint_order + sum_o((softmax(logZ+e)-softmax(logZ))*mu)',
        source_gather='once_per_branch;no_P_source_gather',empty_lag='finite_guard_before_logsumexp_and_softmax')
    s['readout_correction']=dict(omega=[2,pred_len,12,64],init='zero',
        formula='original_w_contraction_plus_separate_Omega_contraction',explicit_T=False,
        shared_w_theta_retained=True,parameter_redundancy='constant_Omega_component_redundant_with_w')
    return s


def transform(original,model):
    t=copy.deepcopy(original);t.update(model=model,model_revision=model,id=f"{t['domain']}-H{t['H']}-{model}-s2024",ablation=ablation(model))
    t['structure']['space']=spatial_spec(t['domain'],t['features'],t['P']);return t


def expected_tasks(parent):
    full={(t['domain'],t['H']):t for t in parent['tasks'] if t['model']==v4.REVISION}
    return [transform(full[d,h],m) for d in GROUP_DOMAINS for m in (MODELS if d in ('UrbanEV','PEMS08') else MODELS[:1]) for h in ((3,6,9,12) if d=='UrbanEV' else (1,))]


def groups_for(tasks):return v4.groups_for(tasks)


def validate_task(task,metadata=None):
    name=task['model']
    if name not in MODELS or task.get('model_revision')!=name or task.get('ablation')!=ablation(name):raise ValueError('v5 revision/ablation')
    if task['structure']['space']!=spatial_spec(task['domain'],task['features'],task['P']):raise ValueError('v5 fixed specification')
    t=copy.deepcopy(task);t.update(model=v4.REVISION,model_revision=v4.REVISION,ablation=None)
    t['structure']['space']=v4.spatial_spec(t['domain'],t['features'],t['P']);v4.validate_task(t,metadata)
    return True


def validate_fixed_plan(plan):
    from .runtime_io import read
    from .imports import sha
    if plan.get('scope')!=SCOPE or plan.get('model_revision')!=REVISION or plan['models']!=list(MODELS):raise ValueError('exact22 scope/models')
    parent=plan['parent_development_plan']
    if parent['sha256']!=PARENT_SHA or sha(parent['path'])!=PARENT_SHA:raise ValueError('frozen v4 plan')
    if plan['tasks']!=expected_tasks(read(parent['path'])):raise ValueError('exact22 parent science transformation')
    if plan.get('execution_groups')!=groups_for(plan['tasks']) or plan.get('test_schedule')!='per_data_group_train_freeze_test':raise ValueError('exact nine groups')
    if plan.get('development_base_commit')!=BASE_COMMIT:raise ValueError('v5 actual development base')
    if (plan.get('training_jobs'),plan.get('formal_test_evaluations'),plan.get('max_run_epochs'),plan.get('proposed_max_optimizer_updates'))!=(22,22,1700,681400):raise ValueError('exact22 budget')
    if (plan.get('previous_test_evaluations'),plan.get('planned_additional_test_evaluations'),plan.get('test_usage'))!=(272,22,'development_feedback_not_blind'):raise ValueError('v5 test ledger')
    ref=plan['reused_results']
    if sha(ref['path'])!=ref['sha256']:raise ValueError('reused source bytes')
    reused=read(ref['path']);controls=reused['cached_controls']
    required=[(d,h) for d,h in [('UrbanEV',3),('UrbanEV',6),('UrbanEV',9),('UrbanEV',12),('PEMS08',1)]]
    if [(c['domain'],c['H']) for c in controls]!=required or reused['test_evaluations_new']!=0:raise ValueError('five reused controls')
    for c in controls:
        if c['model']!=v4.REVISION or c['producer_commit']!='7702237d043781f535f946cfe642331ba1dde1ca' or c['new_train'] or c['new_test']:raise ValueError('cached control producer/fresh conflict')
    for t in plan['tasks']:validate_task(t)

"""Fixed forecastcond-v4 and one-time v1 ablations: exact32, no arbitrary scope."""
import copy
from pathlib import Path
from . import bd_spec_v3 as v3
from .bd_spec import ORDER,PROFILES,validate_profile,profile_for
REVISION='ch4_v10_bd_forecastcond_v4'
SCOPE='m7-bd-forecastcond-v4-with-v1-ablations-32-v1'
V1='ch4_v10_pdformer_him_v1'
MODELS=(REVISION,REVISION+'_uniform_relation_ablation',REVISION+'_no_forecast_condition_ablation',V1+'_uniform_relation_ablation',V1+'_static_response_ablation')
PARENT_SHA='1ba756f36158b17848874af8958d89f609628006a9e64462ff66ca2e353a8a9a'
V1_PLAN_SHA='f27aabb571e8324bb3ae1f8f24b7ef40f13e5ca3d7d79bd049c3e373d54b4abf'
BASE_COMMIT='0e3ea7c646a588f8cb8a043f4d7ec1ffe2d3b112'
GROUP_DOMAINS=['UrbanEV','AMS','JHB','LOA','MEL','SPO','SZH','PEMS04','PEMS08']


def ablation(model):
    if model not in MODELS:raise ValueError('v4/one-time v1 model identity')
    return ('uniform_relation' if model.endswith('_uniform_relation_ablation') else
            'no_forecast_condition' if model.endswith('_no_forecast_condition_ablation') else
            'static_response' if model.endswith('_static_response_ablation') else None)


def spatial_spec(domain,features,pred_len):
    s=v3.spatial_spec(domain,features)
    for key in ('Wo_bias','Wo_init'):s.pop(key)
    s.update(revision=REVISION,insertion='standardized_target_forecast_after_native_head_and_U_before_denorm',
        forecast_response=dict(P=pred_len,K=12,theta=[pred_len,12],theta_init='zeros_shared_branch_node_sample',
        wq=[32,1],wq_init='zeros',wp=[32,1] if pred_len>1 else None,wp_init='Xavier_uniform_local_seed39026' if pred_len>1 else None,
        output=[1,128],output_bias=False,output_init='zeros',old_Wo_registered=False,
        contraction='scalar_W0_plus_low_rank_R_transpose_w_no_BPKN64',q_detach=False,
        temporal_mask='branch_valid_safe_softmax_K_all_invalid_zero',norm_denorm='native_once',H_write=False))
    return s


def transform(original,model):
    t=copy.deepcopy(original)
    t.update(model=model,model_revision=model,id=f"{t['domain']}-H{t['H']}-{model}-s2024",ablation=ablation(model))
    if model in MODELS[:3]:t['structure']['space']=spatial_spec(t['domain'],t['features'],t['P'])
    return t


def expected_tasks(parent,v1_plan):
    vs={(t['domain'],t['H']):t for t in parent['tasks']}
    old={(t['domain'],t['H']):t for t in v1_plan['tasks'] if t['model']==V1}
    tasks=[]
    for domain in GROUP_DOMAINS:
        models=MODELS if domain in ('UrbanEV','PEMS08') else MODELS[:1]
        for model in models:
            for h in ((3,6,9,12) if domain=='UrbanEV' else (1,)):
                tasks.append(transform((vs if model in MODELS[:3] else old)[domain,h],model))
    return tasks


def groups_for(tasks):
    return [dict(id=f'g{i:02d}-{d}',domain=d,task_ids=[t['id'] for t in tasks if t['domain']==d]) for i,d in enumerate(GROUP_DOMAINS,1)]


def validate_task(task,metadata=None):
    name=task['model']
    if name not in MODELS or task.get('model_revision')!=name or task.get('ablation')!=ablation(name):raise ValueError('v4 ablation/revision identity')
    if name in MODELS[:3]:
        if task['structure']['space']!=spatial_spec(task['domain'],task['features'],task['P']):raise ValueError('v4 fixed response specification')
        t=copy.deepcopy(task);t.update(model=v3.REVISION,model_revision=v3.REVISION)
        t['structure']['space']=v3.spatial_spec(t['domain'],t['features']);v3.validate_task(t,metadata)
    else:
        if task['L']!=12 or task['P']!=(12 if task['domain'].startswith('PEMS') else 1):raise ValueError('v1 shape')
        # These are v1, not v2 state or message conditions.
        if 'state_profile' in task or 'message_conditioning' in task['structure']['space']:raise ValueError('v1 state contamination')
        if metadata is not None and any(task[k]!=metadata[mk] for k,mk in [('features','features'),('N','nodes'),('node_order','node_order'),('endpoints','endpoints')]):raise ValueError('v1 metadata identity')
    return True


def validate_fixed_plan(plan):
    from .runtime_io import read
    from .imports import sha
    if plan['scope']!=SCOPE or plan.get('model_revision')!=REVISION or plan['models']!=list(MODELS):raise ValueError('exact32 scope/models')
    p=plan['parent_development_plan'];o=plan['parent_comparison_plan']
    if p['sha256']!=PARENT_SHA or sha(p['path'])!=PARENT_SHA or o['sha256']!=V1_PLAN_SHA or sha(o['path'])!=V1_PLAN_SHA:raise ValueError('frozen parents')
    if plan['tasks']!=expected_tasks(read(p['path']),read(o['path'])):raise ValueError('exact32 parent scientific transformation')
    if plan.get('execution_groups')!=groups_for(plan['tasks']) or plan.get('test_schedule')!='per_data_group_train_freeze_test':raise ValueError('exact nine group order')
    if plan.get('development_base_commit')!=BASE_COMMIT:raise ValueError('actual development closure base')
    if (plan.get('training_jobs'),plan.get('formal_test_evaluations'),plan.get('max_run_epochs'),plan.get('proposed_max_optimizer_updates'))!=(32,32,2500,992400):raise ValueError('exact32 budget')
    if (plan.get('previous_test_evaluations'),plan.get('planned_additional_test_evaluations'),plan.get('test_usage'))!=(240,32,'development_feedback_not_blind'):raise ValueError('development test accounting')
    for t in plan['tasks']:validate_task(t)

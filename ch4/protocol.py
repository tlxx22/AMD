"""Approved dataset-level protocol, including the latest 20/40 patience amendment."""
from . import charged_dual as dual
from . import candidate_protocol as cand
from .bd_spec_three import SCOPE as BATCH_SCOPE
from .bd_spec_v19 import SCOPE as V19_SCOPE
from .bd_spec_v18 import SCOPE as V18_SCOPE
from .bd_spec_v17 import SCOPE as V17_SCOPE
from .bd_spec_v16 import SCOPE as V16_SCOPE
from .bd_spec_v15 import SCOPE as V15_SCOPE
from .bd_spec_v14 import SCOPE as V14_SCOPE
from .bd_spec_v13 import SCOPE as V13_SCOPE
from .bd_spec_v12 import SCOPE as V12_SCOPE
from .bd_spec_v11 import SCOPE as V11_SCOPE
MODELS=('AMD','DLinear','ModernTCN','PatchTST','TimeMixer','TimeXer','iTransformer',
        'PDFormer','HimNet','TESTAM','D2STGNN','MegaCRN','STDN','STAEformer','GraphWaveNet','AGCRN',
        'ModernTCN-UV-v10','ch4_v10_pdformer_him_v1')
CITIES=('AMS','JHB','LOA','MEL','SPO','SZH')


def resource_admission_policy():
    """Resource measurements select concurrency; no serial/concurrent equivalence gate."""
    return dict(
        schema='m7-resources-only-concurrency-v1',
        selection_basis='measured_resources_and_throughput',
        selection_metrics=['gpu_memory','safety_headroom','oom_risk','step_time',
                           'end_to_end_throughput','gpu_busy','resource_contention'],
        warmup_updates=5,measured_updates=20,max_unstable_timing_repeats=1,
        resource_selection='user_approved_q1_T2_after_completed_thread24_probe',
        additional_probes=False,formal_wall_clock_cap=None,
        concurrency_numerical_equivalence=dict(
            status='not_executed_by_user_policy',
            statement='本轮按用户批准不执行；基于任务独立执行机制、既有证据及差异风险评估接受'),
        serial_concurrent_tensor_comparisons=False,
        persistent_step_state_dumps=False,
        renamed_equivalence_probes=False,
        retained_protections=['finite','oom','process_ownership','checkpoint_resume_identity',
                              'data_identity','test_access_boundary','artifact_integrity'],
        freeze=['batch','concurrency','device','threads','task_order'],
        formal_oom='stop_all_preserve_evidence_diagnose_review_no_automatic_batch_or_q_change')


def validate_resource_admission(plan):
    policy=resource_admission_policy()
    if plan.get('resource_admission_policy')!=policy:
        raise ValueError('approved resources-only concurrency policy required')
    if plan.get('resource_frozen'):
        resource=plan.get('resource_plan')
        if not isinstance(resource,dict):raise ValueError('frozen resource plan missing')
        from .resources import validate_resources
        validate_resources(plan)
        for key in ('selection_basis','concurrency_numerical_equivalence','persistent_step_state_dumps'):
            if resource.get(key)!=policy[key]:raise ValueError('resource admission policy mismatch: '+key)


def dataset_protocol(domain):
    if domain not in ('UrbanEV','PEMS04','PEMS08',cand.ST,cand.MP,*CITIES):raise ValueError('unregistered domain')
    pems=domain.startswith('PEMS')
    batch=16 if pems else {'AMS':4,'SZH':8}.get(domain,32)
    return dict(batch=batch,eval_batch=batch,batch_candidates=[batch//(2**i) for i in range(batch.bit_length())],
                max_epochs=200 if pems else 50,patience=40 if pems else 20,
                optimizer='Adam',lr=.001,betas=[.9,.999],eps=1e-8,weight_decay=1e-4 if pems else 1e-5,
                amsgrad=False,foreach=False,clip_norm=5.,min_delta=0.,
                scheduler=dict(name='OneCycleLR',max_lr=.001,pct_start=.10,anneal_strategy='cos',
                               div_factor=25.,final_div_factor=10000.,three_phase=False,
                               cycle_momentum=True,base_momentum=.85,max_momentum=.95),
                scheduler_unit='successful_optimizer_update',main_loss='train_standardized_masked_mse',
                best='strict_less_train_standardized_validation_mse',formal_metrics=['mse','mae'],
                amp=False,dtype='float32',accumulation=1,seed=2024,train_shuffle=True,drop_last=False,
                eval_shuffle=False,validation_frequency='each_completed_epoch',
                horizon_curriculum=False,future_target_feedback=False,workers=0,
                tf32_matmul=False,tf32_cudnn=False,cudnn_benchmark=False,cudnn_deterministic=True,
                deterministic_algorithms=False,threads=2)


def resolved_optimization(name,domain):
    from .bd_spec_v4 import MODELS as V4_MODELS
    from .bd_spec_v5 import MODELS as V5_MODELS
    from .bd_spec_v7 import ALL_MODELS as V7_MODELS
    from .bd_spec_v8 import ALL_MODELS as V8_MODELS
    from .bd_spec_v9 import ALL_MODELS as V9_MODELS
    from .bd_spec_three import ALL_MODELS as BATCH_MODELS
    from .bd_spec_v19 import ALL_MODELS as V19_MODELS
    from .bd_spec_v18 import ALL_MODELS as V18_MODELS
    from .bd_spec_v17 import ALL_MODELS as V17_MODELS
    from .bd_spec_v16 import ALL_MODELS as V16_MODELS
    from .bd_spec_v15 import ALL_MODELS as V15_MODELS
    from .bd_spec_v14 import ALL_MODELS as V14_MODELS
    from .bd_spec_v13 import ALL_MODELS as V13_MODELS
    from .bd_spec_v12 import ALL_MODELS as V12_MODELS
    from .bd_spec_v11 import ALL_MODELS as V11_MODELS
    from .bd_spec_v10 import ALL_MODELS as V10_MODELS
    from .bd_spec_v6 import MODELS as V6_MODELS
    if name not in (*MODELS,'ch4_v10_bd_histstate_v2','ch4_v10_bd_msgcond_v3',*V4_MODELS,*V5_MODELS,*V6_MODELS,*V7_MODELS,*V8_MODELS,*V9_MODELS,*V10_MODELS,*V11_MODELS,*V12_MODELS,*V13_MODELS,*V14_MODELS,*V15_MODELS,*V16_MODELS,*V17_MODELS,*V18_MODELS,*V19_MODELS,*BATCH_MODELS):raise ValueError('model excluded from current scope')
    cfg=dataset_protocol(domain);cfg['cap']=cfg['max_epochs']
    cfg['auxiliary']=({'native_moe':1.} if name=='AMD' else
                      {'worst_avoidance':.5,'best_choice':.5,'is_quantile':False,
                       'warmup_epoch':0,'use_uncertainty':False} if name=='TESTAM' else
                      {'memory_triplet':.01,'memory_compact':.01,'triplet_margin':1.} if name=='MegaCRN' else {})
    return cfg


def validate_plan(plan):
    if plan.get('scope')==cand.SCOPE:
        return cand.validate(plan)
    if plan.get("scope")==dual.SCOPE:
        return dual.validate(plan)
    import math
    expected={(d,h,m) for d,h in [('UrbanEV',h) for h in (3,6,9,12)]+[(d,1) for d in (*CITIES,'PEMS04','PEMS08')] for m in MODELS}
    tasks=plan['tasks']
    from .bd_spec import REVISION, SCOPE, ORDER, validate_task, validate_parent_tasks
    previous_tests=216
    if plan.get('scope')=='m7-bd-msgcond-v3-12-v1':
        from .bd_spec_v3 import REVISION, SCOPE, ORDER, validate_task, validate_parent_tasks
        previous_tests=228
    development=plan.get('scope')==SCOPE
    from .bd_spec_v4 import SCOPE as V4_SCOPE, validate_fixed_plan
    from .bd_spec_v5 import SCOPE as V5_SCOPE, validate_fixed_plan as validate_v5_plan
    from .bd_spec_v6 import SCOPE as V6_SCOPE, validate_fixed_plan as validate_v6_plan
    from .bd_spec_v7 import SCOPE as V7_SCOPE, validate_fixed_plan as validate_v7_plan
    from .bd_spec_v8 import SCOPE as V8_SCOPE, validate_fixed_plan as validate_v8_plan
    from .bd_spec_v9 import SCOPE as V9_SCOPE, validate_fixed_plan as validate_v9_plan
    from .bd_spec_v10 import SCOPE as V10_SCOPE, validate_fixed_plan as validate_v10_plan
    v10=plan.get('scope')==V10_SCOPE
    v19=plan.get('scope')==V19_SCOPE
    v18=plan.get('scope')==V18_SCOPE
    v17=plan.get('scope')==V17_SCOPE
    v16=plan.get('scope')==V16_SCOPE
    v15=plan.get('scope')==V15_SCOPE
    v14=plan.get('scope')==V14_SCOPE
    v13=plan.get('scope')==V13_SCOPE
    v12=plan.get('scope')==V12_SCOPE
    v11=plan.get('scope')==V11_SCOPE
    v9=plan.get('scope')==V9_SCOPE
    v8=plan.get('scope')==V8_SCOPE
    v7=plan.get('scope')==V7_SCOPE
    v6=plan.get('scope')==V6_SCOPE
    v5=plan.get('scope')==V5_SCOPE
    grouped=plan.get('scope') in (V4_SCOPE,V5_SCOPE,V6_SCOPE,V7_SCOPE,V8_SCOPE,V9_SCOPE,V10_SCOPE,V11_SCOPE,V12_SCOPE,V13_SCOPE,V14_SCOPE,V15_SCOPE,V16_SCOPE,V17_SCOPE,V18_SCOPE,V19_SCOPE,BATCH_SCOPE)
    batch=plan.get('scope')==BATCH_SCOPE
    if batch:
        from .bd_spec_three import validate_fixed_plan as validate_batch
        validate_batch(plan)
    elif v19:
        from .bd_spec_v19 import validate_fixed_plan as validate_v19_plan
        validate_v19_plan(plan)
    elif v18:
        from .bd_spec_v18 import validate_fixed_plan as validate_v18_plan
        validate_v18_plan(plan)
    elif v17:
        from .bd_spec_v17 import validate_fixed_plan as validate_v17_plan
        validate_v17_plan(plan)
    elif v16:
        from .bd_spec_v16 import validate_fixed_plan as validate_v16_plan
        validate_v16_plan(plan)
    elif v15:
        from .bd_spec_v15 import validate_fixed_plan as validate_v15_plan
        validate_v15_plan(plan)
    elif v14:
        from .bd_spec_v14 import validate_fixed_plan as validate_v14_plan
        validate_v14_plan(plan)
    elif v13:
        from .bd_spec_v13 import validate_fixed_plan as validate_v13_plan
        validate_v13_plan(plan)
    elif v12:
        from .bd_spec_v12 import validate_fixed_plan as validate_v12_plan
        validate_v12_plan(plan)
    elif v11:
        from .bd_spec_v11 import validate_fixed_plan as validate_v11_plan
        validate_v11_plan(plan)
    elif v10:
        validate_v10_plan(plan)
    elif v9:
        validate_v9_plan(plan)
    elif v8:
        validate_v8_plan(plan)
    elif v7:
        validate_v7_plan(plan)
    elif v6:
        validate_v6_plan(plan)
    elif v5:
        validate_v5_plan(plan)
    elif grouped:
        validate_fixed_plan(plan)
    elif development:
        if len(tasks)!=12 or plan['models']!=[REVISION] or [(t['domain'],t['H']) for t in tasks]!=ORDER:
            raise ValueError('exact12 v2 ordered task coverage')
        if [t['id'] for t in tasks]!=[f'{d}-H{h}-{REVISION}-s2024' for d,h in ORDER]:
            raise ValueError('v2 unique task identities')
        if plan.get('test_usage')!='development_feedback_not_blind' or plan.get('model_revision')!=REVISION:
            raise ValueError('v2 development feedback identity')
        if (plan.get('training_jobs'),plan.get('max_run_epochs'),plan.get('proposed_max_optimizer_updates'),plan.get('formal_test_evaluations'))!=(12,900,370400,12):
            raise ValueError('v2 declared execution budget')
        if (plan.get('previous_test_evaluations'),plan.get('planned_additional_test_evaluations'))!=(previous_tests,12):
            raise ValueError('v2 development test ledger')
        for task in tasks: validate_task(task)
        validate_parent_tasks(plan)
    else:
        if plan.get('scope','m7-v10-spatial-216-v1')!='m7-v10-spatial-216-v1':raise ValueError('unregistered execution scope')
        if len(tasks)!=216 or {(t['domain'],t['H'],t['model']) for t in tasks}!=expected:raise ValueError('exact216 task coverage')
    domain_batches={}
    for task in tasks:
        domain=task['domain'];actual=task['training'];expected_cfg=resolved_optimization(task['model'],domain)
        if actual['batch'] not in expected_cfg['batch_candidates'] or actual['eval_batch']!=actual['batch']:raise ValueError('approved domain batch sequence')
        if domain in domain_batches and domain_batches[domain]!=actual['batch']:raise ValueError('different batches inside one domain')
        domain_batches[domain]=actual['batch']
        expected_cfg.update(batch=actual['batch'],eval_batch=actual['batch'])
        if not isinstance(actual['threads'],int) or actual['threads']<1 or actual!=expected_cfg:raise ValueError('uniform approved training protocol')
        windows=task['endpoints'][0]-12-task['H']-task['P']+2
        steps=math.ceil(windows/actual['batch'])
        if (task['train_origins'],task['steps_per_epoch'],task['max_updates'])!=(windows,steps,steps*actual['max_epochs']):raise ValueError('window/update budget')
    if sum(t['training']['max_epochs'] for t in tasks)!=(5100 if batch else 1500 if v16 else 900 if v14 else 1700 if v19 or v18 or v17 or v15 or v13 or v12 or v11 or v10 or v9 or v8 or v7 else 2100 if v6 else 1700 if v5 else 2500 if grouped else 900 if development else 16200):raise ValueError('epoch budget')
    if development and sum(t['max_updates'] for t in tasks)!=370400:raise ValueError('v2 update budget')
    if grouped and sum(t['max_updates'] for t in tasks)!=(2044200 if batch else 659700 if v16 else 370400 if v14 else 681400 if v19 or v18 or v17 or v15 or v13 or v12 or v11 or v10 or v9 or v8 or v7 else 836900 if v6 else 681400 if v5 else 992400):raise ValueError('fixed grouped update budget')
    validate_resource_admission(plan)
    return True

"""Exact approved calread-v8, exact22 fresh and five v7 late double-disabled cached controls."""
import copy
from . import bd_spec_v7 as v7
from .bd_spec import validate_profile, profile_for
REVISION = 'ch4_v10_bd_calread_v8'
SCOPE = 'm7-bd-calread-v8-with-ablations-22-v1'
MODELS = (REVISION, REVISION+'_no_calendar', REVISION+'_stem_read')
CONTROL_REVISION = REVISION+'_no_calendar_stem_read'
ALL_MODELS = (*MODELS, CONTROL_REVISION)
PARENT_SHA = 'ef76b2d450affcbd5a5fd6b159e6acbe0afdbdcfd591753f30532bafadd8c0d3'
BASE_COMMIT = '4dfd6c4f9e9f575af53c079ecedc91eba934d5bb'
GROUP_DOMAINS = v7.GROUP_DOMAINS


def ablation(model):
    if model not in ALL_MODELS: raise ValueError('exact v8 revision')
    return None if model == REVISION else model[len(REVISION)+1:]


def spatial_spec(domain, features, pred_len):
    spec=copy.deepcopy(v7.spatial_spec(domain,features,pred_len));spec['revision']=REVISION
    spec['B']['calendar'] = dict(slots=288 if domain.startswith('PEMS') else 24, tod_dim=8, dow_dim=8,
        history_only=True, index='round(TOD*M);finite,range,integer_DOW,tolerance1e-4;no_clip',
        summary='GELU(history_linear(masked_s,c,a)+A_B(g_last))', projection=[32,16], bias=False)
    spec['D']['calendar'] = dict(preactivation='condition[0]([s;m;c;ER])+A_D(g_k)', projection=[32,16], bias=False)
    spec['insertion'] = 'target_final_time_hidden_after_original_temporal_block'
    spec['read_and_inject'] = 'full/no_calendar read final time H; stem_read reads original stem before block; all inject target after block'
    spec['calendar_initialization'] = 'after v7 common;fork_rng CPU39031;embeddings Normal(0,.02),A_B/A_D zero'
    spec['no_calendar_control'] = 'explicit skip;calendar grad None;double disabled calls original v7 late path'
    spec.pop('no_context_control',None)
    return spec


def transform(original, model):
    t=copy.deepcopy(original)
    t.update(model=model,model_revision=model,id=f"{t['domain']}-H{t['H']}-{model}-s2024",ablation=ablation(model))
    t['structure']['space']=spatial_spec(t['domain'],t['features'],t['P'])
    return t


def expected_tasks(parent):
    full={(t['domain'],t['H']):t for t in parent['tasks'] if t['model']==v7.REVISION}
    return [transform(full[d,h],m) for d in GROUP_DOMAINS
            for m in (MODELS if d in ('UrbanEV','PEMS08') else MODELS[:1])
            for h in ((3,6,9,12) if d=='UrbanEV' else (1,))]


def groups_for(tasks): return v7.groups_for(tasks)


def validate_task(task, metadata=None):
    name=task['model']
    if name not in ALL_MODELS or task.get('model_revision')!=name or task.get('ablation')!=ablation(name): raise ValueError('v8 revision/ablation')
    if task['structure']['space']!=spatial_spec(task['domain'],task['features'],task['P']): raise ValueError('v8 exact specification')
    t=copy.deepcopy(task);t.update(model=v7.REVISION,model_revision=v7.REVISION,ablation=None)
    t['structure']['space']=v7.spatial_spec(t['domain'],t['features'],t['P'])
    v7.validate_task(t,metadata)
    return True


def validate_fixed_plan(plan):
    from .runtime_io import read
    from .imports import sha
    if plan.get('scope')!=SCOPE or plan.get('model_revision')!=REVISION or plan['models']!=list(MODELS): raise ValueError('exact22 v8 scope/models')
    parent=plan['parent_development_plan']
    if parent['sha256']!=PARENT_SHA or sha(parent['path'])!=PARENT_SHA: raise ValueError('frozen v7 parent')
    if plan['tasks']!=expected_tasks(read(parent['path'])): raise ValueError('exact22 v8 scientific transformation')
    if plan.get('execution_groups')!=groups_for(plan['tasks']) or plan.get('test_schedule')!='per_data_group_train_freeze_test': raise ValueError('exact nine groups')
    if plan.get('development_base_commit')!=BASE_COMMIT: raise ValueError('actual v8 development base')
    if (plan.get('training_jobs'),plan.get('formal_test_evaluations'),plan.get('max_run_epochs'),plan.get('proposed_max_optimizer_updates'))!=(22,22,1700,681400): raise ValueError('exact22 v8 budget')
    if (plan.get('previous_test_evaluations'),plan.get('planned_additional_test_evaluations'),plan.get('test_usage'))!=(343,22,'development_feedback_not_blind'): raise ValueError('v8 test ledger')
    ref=plan['reused_results']
    if sha(ref['path'])!=ref['sha256']: raise ValueError('cached source bytes')
    reused=read(ref['path']);controls=reused['cached_controls']
    if [(c['domain'],c['H']) for c in controls]!=[('UrbanEV',3),('UrbanEV',6),('UrbanEV',9),('UrbanEV',12),('PEMS08',1)] or reused['test_evaluations_new']!=0: raise ValueError('five exact no-context controls')
    for c in controls:
        if (c['model']!=v7.REVISION+'_late_injection' or c['control_revision']!=CONTROL_REVISION or
            c['producer_commit']!='7f0df1c4cfda686fd98ed846c7f6ca14a36df7f2' or c['new_train'] or c['new_test']): raise ValueError('cached v7 late producer/fresh conflict')
    for t in plan['tasks']: validate_task(t)

"""Exact approved pairscale-v11, exact22 fresh and five v8 full double-disabled cached controls."""
import copy
from . import bd_spec_v8 as v8, bd_spec_v10 as v10
REVISION = 'ch4_v10_bd_pairscale_v11'
SCOPE = 'm7-bd-pairscale-v11-with-ablations-22-v1'
MODELS = (REVISION, REVISION+'_no_pair', REVISION+'_receiver_scaled')
CONTROL_REVISION = REVISION+'_v8_reference'
ALL_MODELS = (*MODELS, CONTROL_REVISION)
PARENT_SHA = '8a4ef5abc212044db137172dd7469c616ff0fa58de28eb50d0a67d8872360e2e'
BASE_COMMIT = 'a821a48d5988b136a72f0e504fe1606f32953863'
GROUP_DOMAINS = v8.GROUP_DOMAINS
POSTRUN = {
    'main_comparison': '17 fixed references + full; single thesis table, tied minimum ranks',
    'internal_only': 'all completed full models, v8, v10, ModernTCN-UV-v10; no thesis version evolution',
    'UrbanEV': 'all four H for full; only equal-weight four-H means in ablation text/figures',
    'PEMS08': 'overall, all 12 positions and near/far ranges; retain opposite directions',
    'paired': ['full vs no_pair with contrast', 'full vs receiver_scaled with pair',
               'no_pair vs v8 reference', 'full vs v8 reference'],
    'effects': '100*(ablation/full-1); secondary reference denominators explicit',
    'limits': 'no factorial interaction; single seed; separate EV vs PEMS and scale effects; no automatic target',
}


def ablation(model):
    if model not in ALL_MODELS: raise ValueError('exact v11 revision')
    return None if model == REVISION else model[len(REVISION)+1:]


def spatial_spec(domain, features, pred_len):
    spec=copy.deepcopy(v8.spatial_spec(domain,features,pred_len));spec['revision']=REVISION
    spec['B'].update(pair=dict(query=[64,48], key=[64,48], gate=[4,64+spec['state_dim']],
                               kernel='exp(8 phi(Q) phi(K)^T); phi(x)=x/sqrt(1+||x||^2)',
                               packed='one [B,4,N,N] @ [B,4,N,204]; safe masked denominator'),
                     message='(1-sigmoid(gate))*G + sigmoid(gate)*direct; receiver masked',
                     limitations='shared window pair kernel; original route component rank <=16 per head')
    spec['D']['contrast'] = dict(weight=[pred_len,96], bias=False,
        inputs='masked (1+gamma)*left(m-Vself), slot-major', scale='1 or detached RevIN stdev for receiver_scaled')
    spec['initialization'] = 'after v8 common, isolated CPU39034, Xavier q/k, zero gate and readout'
    spec['read_and_inject'] = 'H read, target post-block injection and target correction after original denorm'
    spec.pop('no_calendar_control')
    return spec


def transform(original, model):
    t=copy.deepcopy(original)
    t.update(model=model,model_revision=model,id=f"{t['domain']}-H{t['H']}-{model}-s2024",ablation=ablation(model))
    t['structure']['space']=spatial_spec(t['domain'],t['features'],t['P'])
    return t


def expected_tasks(parent):
    mapping = dict(zip(v10.MODELS, MODELS))
    return [transform(t, mapping[t['model']]) for t in parent['tasks']]


def groups_for(tasks): return v8.groups_for(tasks)


def validate_task(task, metadata=None):
    name=task['model']
    if name not in ALL_MODELS or task.get('model_revision')!=name or task.get('ablation')!=ablation(name): raise ValueError('v11 revision/ablation')
    if task['structure']['space']!=spatial_spec(task['domain'],task['features'],task['P']): raise ValueError('v11 exact specification')
    t=copy.deepcopy(task);t.update(model=v8.REVISION,model_revision=v8.REVISION,ablation=None)
    t['structure']['space']=v8.spatial_spec(t['domain'],t['features'],t['P'])
    v8.validate_task(t,metadata)
    return True


def validate_fixed_plan(plan):
    from .runtime_io import read
    from .imports import sha
    if plan.get('scope')!=SCOPE or plan.get('model_revision')!=REVISION or plan['models']!=list(MODELS): raise ValueError('exact22 v11 scope/models')
    if plan.get('postrun_analysis')!=POSTRUN: raise ValueError('v11 postrun contract')
    parent=plan['parent_development_plan']
    if parent['sha256']!=PARENT_SHA or sha(parent['path'])!=PARENT_SHA: raise ValueError('frozen v10 parent')
    if plan['tasks']!=expected_tasks(read(parent['path'])): raise ValueError('exact22 v11 scientific transformation')
    if plan.get('execution_groups')!=groups_for(plan['tasks']) or plan.get('test_schedule')!='per_data_group_train_freeze_test': raise ValueError('exact nine groups')
    if plan.get('development_base_commit')!=BASE_COMMIT: raise ValueError('actual v11 development base')
    if (plan.get('training_jobs'),plan.get('formal_test_evaluations'),plan.get('max_run_epochs'),plan.get('proposed_max_optimizer_updates'))!=(22,22,1700,681400): raise ValueError('exact22 v11 budget')
    if (plan.get('previous_test_evaluations'),plan.get('planned_additional_test_evaluations'),plan.get('test_usage'))!=(409,22,'development_feedback_not_blind'): raise ValueError('v11 test ledger')
    ref=plan['reused_results']
    if sha(ref['path'])!=ref['sha256']: raise ValueError('cached source bytes')
    reused=read(ref['path']);controls=reused['cached_controls']
    if [(c['domain'],c['H']) for c in controls]!=[('UrbanEV',3),('UrbanEV',6),('UrbanEV',9),('UrbanEV',12),('PEMS08',1)] or reused['test_evaluations_new']!=0: raise ValueError('five exact double-off controls')
    for c in controls:
        if (c['model']!=v8.REVISION or c['control_revision']!=CONTROL_REVISION or
            c['producer_commit']!='893bbdaf108e93f00a9ac28a8ca4792e7325eacd' or c['new_train'] or c['new_test']): raise ValueError('cached v8 full producer/fresh conflict')
    for t in plan['tasks']: validate_task(t)

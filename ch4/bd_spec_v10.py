"""Exact approved sourcelag-v10, exact22 fresh and five v8 full double-disabled cached controls."""
import copy
from . import bd_spec_v8 as v8, bd_spec_v9 as v9
from .bd_spec import validate_profile, profile_for
REVISION = 'ch4_v10_bd_sourcelag_v10'
SCOPE = 'm7-bd-sourcelag-v10-with-ablations-22-v1'
MODELS = (REVISION, REVISION+'_no_source_value', REVISION+'_no_receiver_lag')
CONTROL_REVISION = REVISION+'_no_source_value_no_receiver_lag'
ALL_MODELS = (*MODELS, CONTROL_REVISION)
PARENT_SHA = 'ccd2668578898407b60a49fcec5d7ad265fe1899a55dc83a079a9fa4f8458df1'
BASE_COMMIT = '400dd1ffd8c66f68ca69305d107c4274536ab84f'
GROUP_DOMAINS = v8.GROUP_DOMAINS
POSTRUN = {
    'main_comparison': '17 fixed references + full; single thesis table, tied minimum ranks',
    'internal_only': 'all completed full models, v8, v9, ModernTCN-UV-v10; no thesis version evolution',
    'UrbanEV': 'all four H for full; only equal-weight four-H means in ablation text/figures',
    'PEMS08': 'overall, all 12 positions and near/far ranges; retain opposite directions',
    'corners': ['00=v8 full cached', '10=no_receiver_lag', '01=no_source_value', '11=full'],
    'effects': ['E10-E00', 'E11-E01', 'E01-E00', 'E11-E10', 'E11-E10-E01+E00',
                '100*(Eab/E11-1)', 'E11-E00', '100*(E11/E00-1)'],
    'limits': 'single seed; historical v9 T-only is descriptive; no four corners on CHARGED or PEMS04; no automatic performance threshold',
}


def ablation(model):
    if model not in ALL_MODELS: raise ValueError('exact v10 revision')
    return None if model == REVISION else model[len(REVISION)+1:]


def spatial_spec(domain, features, pred_len):
    spec=copy.deepcopy(v8.spatial_spec(domain,features,pred_len));spec['revision']=REVISION
    spec['B']['source_affine'] = dict(scale=[64,16], shift=[64,16], identity='ES',
        payload='VI=(1+tanh(F_s ES))*V0+F_b ES; CI=beta@VI')
    spec['B']['receiver_history'] = dict(query=list(spec['B']['context_query']), lag_vectors=[4,11,16],
        control='C0=beta@V0; alpha=original v8 content/read scores on C0',
        scores='(W_R[S;c] dot C0_t + ER dot L_R[k-t])/4; lag zero fixed zero',
        message='alpha@CI + sum_rt alpha*(p-legal_uniform)*CI_t; live t<=k; receiver masked')
    spec['B']['alpha'] = 'softmax_routes(ell+Wc[S;c] dot C0/4); C0=beta@V0'
    spec['B']['message'] = 'alpha@CI plus receiver-specific centered history read of CI; disabled I uses C0'
    spec['B']['limitations'] = 'each head and ordered historical slot pair uses 16 routes; input-dependent, signed correction; no explicit edge delays'
    spec['initialization'] = 'after common v8: F_s,F_b,W_R,L_R are zero without RNG draws'
    spec['read_and_inject'] = 'all read final H, historical calendar, target-only post-block injection'
    spec.pop('no_calendar_control')
    return spec


def transform(original, model):
    t=copy.deepcopy(original)
    t.update(model=model,model_revision=model,id=f"{t['domain']}-H{t['H']}-{model}-s2024",ablation=ablation(model))
    t['structure']['space']=spatial_spec(t['domain'],t['features'],t['P'])
    return t


def expected_tasks(parent):
    mapping = dict(zip(v9.MODELS, MODELS))
    return [transform(t, mapping[t['model']]) for t in parent['tasks']]


def groups_for(tasks): return v8.groups_for(tasks)


def validate_task(task, metadata=None):
    name=task['model']
    if name not in ALL_MODELS or task.get('model_revision')!=name or task.get('ablation')!=ablation(name): raise ValueError('v10 revision/ablation')
    if task['structure']['space']!=spatial_spec(task['domain'],task['features'],task['P']): raise ValueError('v10 exact specification')
    t=copy.deepcopy(task);t.update(model=v8.REVISION,model_revision=v8.REVISION,ablation=None)
    t['structure']['space']=v8.spatial_spec(t['domain'],t['features'],t['P'])
    v8.validate_task(t,metadata)
    return True


def validate_fixed_plan(plan):
    from .runtime_io import read
    from .imports import sha
    if plan.get('scope')!=SCOPE or plan.get('model_revision')!=REVISION or plan['models']!=list(MODELS): raise ValueError('exact22 v10 scope/models')
    if plan.get('postrun_analysis')!=POSTRUN: raise ValueError('v10 postrun contract')
    parent=plan['parent_development_plan']
    if parent['sha256']!=PARENT_SHA or sha(parent['path'])!=PARENT_SHA: raise ValueError('frozen v9 parent')
    if plan['tasks']!=expected_tasks(read(parent['path'])): raise ValueError('exact22 v10 scientific transformation')
    if plan.get('execution_groups')!=groups_for(plan['tasks']) or plan.get('test_schedule')!='per_data_group_train_freeze_test': raise ValueError('exact nine groups')
    if plan.get('development_base_commit')!=BASE_COMMIT: raise ValueError('actual v10 development base')
    if (plan.get('training_jobs'),plan.get('formal_test_evaluations'),plan.get('max_run_epochs'),plan.get('proposed_max_optimizer_updates'))!=(22,22,1700,681400): raise ValueError('exact22 v10 budget')
    if (plan.get('previous_test_evaluations'),plan.get('planned_additional_test_evaluations'),plan.get('test_usage'))!=(387,22,'development_feedback_not_blind'): raise ValueError('v10 test ledger')
    ref=plan['reused_results']
    if sha(ref['path'])!=ref['sha256']: raise ValueError('cached source bytes')
    reused=read(ref['path']);controls=reused['cached_controls']
    if [(c['domain'],c['H']) for c in controls]!=[('UrbanEV',3),('UrbanEV',6),('UrbanEV',9),('UrbanEV',12),('PEMS08',1)] or reused['test_evaluations_new']!=0: raise ValueError('five exact double-off controls')
    for c in controls:
        if (c['model']!=v8.REVISION or c['control_revision']!=CONTROL_REVISION or
            c['producer_commit']!='893bbdaf108e93f00a9ac28a8ca4792e7325eacd' or c['new_train'] or c['new_test']): raise ValueError('cached v8 full producer/fresh conflict')
    for t in plan['tasks']: validate_task(t)

"""Fixed histstate-v2 identity. No data arrays, model imports or implicit domain inference."""
REVISION = 'ch4_v10_bd_histstate_v2'
SCOPE = 'm7-bd-histstate-v2-12-v1'
PROFILES = {
    'ST-EVCDP-v1': (['volume', 'charging_price', 'Ta', 'P', 'h'],
                    ['hour_sin', 'hour_cos', 'weekday_sin', 'weekday_cos', 'is_weekend']),
    'MP-EVData': (['power'], ['hour_sin', 'hour_cos', 'weekday_sin', 'weekday_cos', 'is_weekend']),
    'UrbanEV': (['volume', 'e_price', 's_price', 'Ta', 'P', 'h'],
                ['hour_sin', 'hour_cos', 'weekday_sin', 'weekday_cos', 'is_weekend']),
    'CHARGED': (['volume', 'temp', 'humidity', 'pressure'], []),
    'PEMS': (['flow', 'occupancy', 'speed'], []),
}
CITIES = ('AMS', 'JHB', 'LOA', 'MEL', 'SPO', 'SZH')
ORDER = [('UrbanEV', h) for h in (3, 6, 9, 12)] + [(d, 1) for d in (*CITIES, 'PEMS04', 'PEMS08')]


def profile_for(domain):
    if domain in ('UrbanEV', 'ST-EVCDP-v1', 'MP-EVData'): return domain
    if domain in CITIES: return 'CHARGED'
    if domain in ('PEMS04', 'PEMS08'): return 'PEMS'
    raise ValueError('unknown state domain')


def validate_profile(domain, profile, features, target_idx=0):
    if profile != profile_for(domain): raise ValueError('state_profile/domain mismatch')
    f, g = PROFILES[profile]
    if list(features) != f + g or target_idx != 0:
        raise ValueError('state feature order/target mismatch')
    return 2 + 2 * len(f) + len(g) + 1


def spatial_spec(domain, features):
    p = profile_for(domain); ds = validate_profile(domain, p, features)
    return dict(revision=REVISION, state_profile=p, state_features=list(features), state_dim=ds,
                state_order=['target_mean', 'target_log1p_var', 'x_current_F', 'delta_x_F', 'x_current_G', 'boundary'],
                input='pre_RevIN_processed_history_x', delta_boundary='zero_at_k0_no_external_history',
                d=64, heads_per_branch=4, head_dim=16, layers=1, r=8, node_embedding_dim=16,
                qk_input=64+ds, mlp=[80+ds,32,8], hidden='GELU', output='tanh',
                geo_offsets=[0,1,2,4], sem_offsets=[0,1], offset_bias_parameters=16,
                offset_zero='fixed_zero_not_parameter', attention_dropout=0., output_dropout=0.,
                Wp_bias=False, QKV_bias=False, W0LR_bias=False, Wo_bias=False, MLP_bias=True,
                Wo_init='zero', W0_init='identity', other_linear_init='Xavier uniform',
                node_embedding_init_std=.02, spatial_rng_seed=39025)


def validate_task(task, metadata=None):
    if task['model'] != REVISION or task.get('model_revision') != REVISION:
        raise ValueError('v2 revision identity')
    domain=task['domain']; p=profile_for(domain)
    if task.get('state_profile') != p: raise ValueError('task state_profile')
    validate_profile(domain, p, task['features'], task['target_idx'])
    if task['C'] != len(task['features']) or task['L'] != 12 or task['P'] != (12 if p=='PEMS' else 1):
        raise ValueError('v2 shape identity')
    if task['structure']['space'] != spatial_spec(domain, task['features']):
        raise ValueError('v2 fixed spatial specification')
    if metadata is not None:
        if (metadata['features'], metadata['nodes'], metadata['node_order'], metadata['endpoints']) != (task['features'], task['N'], task['node_order'], task['endpoints']):
            raise ValueError('v2 metadata/features identity')
    return True


def revision_task(original):
    import copy
    task=copy.deepcopy(original)
    if task['model']!='ch4_v10_pdformer_him_v1': raise ValueError('v1 parent task required')
    task['id']=f"{task['domain']}-H{task['H']}-{REVISION}-s2024"
    task.update(model=REVISION,model_revision=REVISION,state_profile=profile_for(task['domain']))
    task['structure']['space']=spatial_spec(task['domain'],task['features'])
    return task


def validate_parent_tasks(plan):
    from .imports import sha
    from .runtime_io import read
    ref=plan['parent_comparison_plan']
    if ref['sha256']!='f27aabb571e8324bb3ae1f8f24b7ef40f13e5ca3d7d79bd049c3e373d54b4abf' or sha(ref['path'])!=ref['sha256']:
        raise ValueError('reviewed production plan identity')
    parent=read(ref['path'])
    expected=[revision_task(t) for t in parent['tasks'] if t['model']=='ch4_v10_pdformer_him_v1']
    if plan['tasks']!=expected: raise ValueError('v2 task science/order differs from approved parent transformation')
    if plan.get('production_commit')!='791ab775e808f3ed0c9a93136d26b37774f99fb3':raise ValueError('v1 producer commit')

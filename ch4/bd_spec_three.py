"""Three independent development identities under one closed schedule."""
import copy
from . import bd_spec_v19 as parent
from .imports import sha
from .runtime_io import read

BASE_COMMIT = '9f786ad4e90439e93f3f402a7ae0333ed0cb769a'
PARENT_SHA = '9f2f6edcd0c0d87ae02707ea68833691d49ddc530b2438c307f9007305affe9b'
REVISION = 'ch4_v10_bd_threepaths_v20_v22'
SCOPE = 'm7-bd-threepaths-v20-v22-66-v1'
ROUTES = ('peerstat_v20', 'bandpoly_v21', 'peerinteract_v22')
MODES = ('full', 'no_B', 'no_D')


def key(route, mode):
    return 'ch4_v10_bd_'+route+('' if mode=='full' else '_'+mode)


IDENTITY = {key(r,m):(r,m) for r in ROUTES for m in MODES}
MODELS = ALL_MODELS = tuple(IDENTITY)
POSTRUN = dict(parent.POSTRUN, internal_only='v1-v22 history for diagnosis',
                validation='route-specific aggregates on same forward, strict-best nodes')


def transform(original, model):
    route, mode = IDENTITY[model]
    t = copy.deepcopy(original)
    t.update(model=model, model_revision=model, ablation=None if mode=='full' else mode,
             id=f"{t['domain']}-H{t['H']}-{model}-s2024")
    if mode!='full' and t['domain'] not in ('UrbanEV','PEMS08'):
        raise ValueError('deletion scope')
    if route == ROUTES[0]:
        b = dict(seed=42020, segments=[4,4,4], embedding=8, score=16, top=32, block=64)
        d = dict(seed=42021, gate=16, bias=-2, stats=256, variance_eps=1e-6)
        bridge = ('uniform others','selected mean')
        controls = dict(block=8 if mode=='no_B' else 32, psi='historical TOD,DOW sin cos')
    elif route == ROUTES[1]:
        b = dict(seed=42120, embedding=16, top=16, union=True, degree=3, edge_block=4096)
        d = dict(seed=42121, width=32, pairs=6)
        bridge = ('local quarters and Z','learned filter')
        controls = dict()
    else:
        b = dict(seed=42220, groups=4, hidden=32, logit_bound=2)
        d = dict(seed=42221, rank=4, width=32)
        bridge = ('uniform others','group peers')
        controls = dict(sum='exclusive prefix and suffix')
    t['structure']['space'] = dict(
        revision=key(route,'full'), route=route, mode=mode, K=12, width=64,
        source='Henc', injection='post_block_target', validation=route+'-1',
        shared=dict(value='masked S,c', output='zero initial', seed=39070),
        B=None if mode=='no_B' else b, D=None if mode=='no_D' else d,
        connection=('B to D', *bridge)[MODES.index(mode)], **controls)
    return t


def expected_tasks(previous):
    return [transform(t, key(r,t['ablation'] or 'full')) for r in ROUTES for t in previous['tasks']]


def validate_task(task, metadata=None):
    if task != transform(task, task['model']):
        raise ValueError('route identity')
    legacy = parent.transform(task, parent.REVISION)
    return parent.validate_task(legacy, metadata)


def groups_for(tasks):
    return [dict(g,id=r+'-'+g['id'],route=r) for i,r in enumerate(ROUTES)
            for g in parent.groups_for(tasks[i*22:i*22+22])]


def candidate(plan, route):
    refs = {x['path'] for x in plan.get('candidate_plans',{}).values()}
    return dict(route=route, run_id=route+'-r1', scope=SCOPE, execution_authorized=False,
                tasks=[t for t in plan['tasks'] if IDENTITY[t['model']][0]==route],
                groups=[g for g in plan['execution_groups'] if g['route']==route],
                source_binding={k:h for k,h in plan['source_binding'].items() if k not in refs},
                epochs=1700, updates=681400, fresh=22, cached=0)


def validate_fixed_plan(plan):
    ref = plan['parent_development_plan']
    if ref['sha256']!=PARENT_SHA or sha(ref['path'])!=PARENT_SHA:
        raise ValueError('v19 parent')
    tasks = plan['tasks']
    if tasks!=expected_tasks(read(ref['path'])) or len(tasks)!=66:
        raise ValueError('three route order')
    required = dict(scope=SCOPE, model_revision=REVISION, models=list(MODELS),
        postrun_analysis=POSTRUN, development_base_commit=BASE_COMMIT,
        training_jobs=66, formal_test_evaluations=66, max_run_epochs=5100,
        proposed_max_optimizer_updates=2044200, previous_test_evaluations=593,
        planned_additional_test_evaluations=66, test_usage='development_feedback_not_blind',
        execution_groups=groups_for(tasks), test_schedule='per_data_group_train_freeze_test')
    if any(plan.get(k)!=v for k,v in required.items()):
        raise ValueError('batch contract')
    ids = [t['id'] for t in tasks]
    rp = plan['resource_plan']
    if rp['waves']!=[[n] for n in ids] or rp['test_task_ids']!=ids:
        raise ValueError('serial waves')
    for t in tasks:
        validate_task(t)
    if 'reused_results' in plan or rp['startup_min_free_mib']!=57344:
        raise ValueError('resources or cache')
    if set(plan['candidate_plans'])!=set(ROUTES):
        raise ValueError('required candidates')
    for route, item in plan['candidate_plans'].items():
        path = item['path']
        if (sha(path)!=item['sha256'] or plan['source_binding'].get(path)!=item['sha256']
                or read(path)!=candidate(plan,route)):
            raise ValueError('candidate config drift')

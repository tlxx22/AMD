"""Frozen candidate set. No model construction, download or fitting on admission."""
from pathlib import Path
from . import charged_dual as dual
from .charged_dual import CITIES, require, digest
from .imports import sha
from .runtime_io import read
from .bd_spec import PROFILES, profile_for, validate_profile

SCOPE = 'm7-candidate-set-350-r1'
REVISION = 'm7_five_history_two_domains'
PACKAGE = dual.PACKAGE.parent/'M7-candidate-set-three-tasks-implementation-r1'
ATTEMPT = 'run-candidate-set-r1'
ST, MP = 'ST-EVCDP-v1', 'MP-EVData'
VERSIONS = (4,5,7,15,17)
REF = dual.MODELS[:17]
TIME = REF[-1]
HORIZONS = (3,6,9,12)
INJECT = {4:'prediction_before_denorm',5:'prediction_before_denorm',
          7:'target_stem',15:'post_block_target',17:'FFN1_before_V'}
ADAPTER = {'full':'none', 'no_B':'same_slot_mean', 'no_D':'direct_message'}


def adapter(version, mode):
    if version in (4,5):
        return {'full':'none','no_B':'uniform_z_source_offset','no_D':'linear_readout'}[mode]
    return ADAPTER[mode]


def candidate_name(version, mode):
    suffix = '_linear' if adapter(version,mode)=='linear_readout' else ''
    return f'candidate_v{version}_{mode}{suffix}'


def cells():
    for v in VERSIONS:
        g = f'v{v}-UrbanEV'
        for mode in ('no_B','no_D'):
            for h in HORIZONS:
                yield g,'UrbanEV','—',h,v,mode,candidate_name(v,mode)
        for var in ('full','remove_zero'):
            for city in CITIES:
                for mode in (('full',) if var=='remove_zero' else ())+('no_B','no_D'):
                    yield f'v{v}-{var}-{city}',city,var,1,v,mode,candidate_name(v,mode)
    for d in (ST,MP):
        for h in (HORIZONS if d==ST else (3,)):
            g=f'{d}-H{h}'
            for model in REF:
                yield g,d,'—',h,(0 if model==TIME else None),'full',model
            for v in VERSIONS:
                for mode in ('full','no_B','no_D'):
                    yield g,d,'—',h,v,mode,candidate_name(v,mode)


def spec(cell):
    g,d,var,h,v,mode,name=cell
    return dict(id=f"{d}-{var if d in CITIES else 'original'}-H{h}-{name}-s2024",
                group=g,domain=d,dataset_variant=var,H=h,P=1,chapter_version=v,
                mode=mode,ablation=None if mode=='full' else mode,model=name,seed=2024,
                adapter=adapter(v,mode),injection=INJECT.get(v),target_idx=0,L=12)


def groups(tasks):
    result=[]
    for t in tasks:
        if not result or result[-1]['id']!=t['group']:
            result.append(dict(id=t['group'],domain=t['domain'],task_ids=[]))
        result[-1]['task_ids'].append(t['id'])
    return result


def sizes(domain,h,endpoints):
    a,b,c=endpoints
    trim=11+h
    x=trim if domain=='UrbanEV' else 0
    return a-trim,b-a-x,c-b-x


def validate(c):
    from .protocol import resolved_optimization
    from .resources import validate_resources
    ts=c['tasks']
    require(c['scope']==SCOPE and c['model_revision']==REVISION and not c['execution_authorized']
            and c['production_commit'] is None and c['publish_results'] is True and
            c['test_usage']=='development_feedback_not_blind' and c['test_schedule']=='per_data_group_train_freeze_test','scope')
    require(len(ts)==c['training_jobs']==c['formal_test_evaluations']==350 and
            len({t['id'] for t in ts})==350 and c['execution_groups']==groups(ts) and
            len(c['execution_groups'])==70 and c['previous_test_evaluations']==791,'matrix')
    require(c['preparation']['sha256']=='6a2615a9f9f94260b1aa0974c1d6170ba14280af586b06275388229175a926cd'
            and c['preparation']['mapping']==digest(c['maps']) and c['preparation']['policy']=='verify_only'
            and set(c['new_data'])=={ST,MP} and len(c['reuse']['records'])==66,'reuse')
    for t, cell in zip(ts,cells(),strict=True):
        require(spec(cell).items()<=t.items(),'cell identity')
        d,h,v=t['domain'],t['H'],t['chapter_version']
        f=profile_for(d)
        ds=validate_profile(d,f,t['features'],t['target_idx'])
        require(len(t['node_order'])==len(set(t['node_order']))==t['N'] and
                t['C']==len(t['features']) and (not v or (ds==t['state_dim'] and t['state_profile']==f)),
                'profile mismatch')
        key=t['dataset_variant']
        if d in (ST,MP):
            require((t['endpoints'],t['N'])==(([432,576,720],247) if d==ST else ([7008,7896,8784],7))
                    and t['preparation_sha256']==c['new_data'][d]['sha256'],'new dataset')
        elif key=='remove_zero':
            require(t['node_order']==c['maps'][d]['node_order'] and t['preparation_sha256']==c['preparation']['sha256'],'projection')
        else:
            require(t['preparation_sha256']==t['metadata_sha256'],'prefix')
        counts=sizes(d,h,t['endpoints'])
        cfg=resolved_optimization(TIME if v else t['model'],d)
        require(t['training']==cfg and not t['readiness_blockers'] and
                counts==tuple(t[k+'_origins'] for k in ('train','validation','test')) and
                (counts[0]+cfg['batch']-1)//cfg['batch']==t['steps_per_epoch'] and
                t['max_updates']==50*t['steps_per_epoch'] and
                set(t['native_artifacts'])==set(dual.ROLES.get(t['model'],[])), 'training contract '+t['id'])
    require([sum(t['max_updates'] for t in ts[i:j]) for i,j in ((0,190),(190,318),(318,350))]==[2409500,84800,350400]
            and c['proposed_max_optimizer_updates']==2844700 and c['max_run_epochs']==17500 and
            c['resource_plan']['startup_min_free_mib']==65536 and c['resource_plan']['expected_gpu_uuid']=='GPU-3d365efd-300b-f527-e8fe-703fb0cfb738','budget')
    validate_resources(c)


def binding(t):
    return {k:t[k] for k in ('dataset_variant','mode','adapter','preparation_sha256')}


def verify_assets(c):
    dual.verify_assets(c)
    for d,ref in c['new_data'].items():
        p=Path(ref['path'])
        require(p.resolve()==p==PACKAGE/'data'/d/'complete.json' and sha(p)==ref['sha256'],'new data identity')
        done=read(p)
        manifest=p.parent/'manifest.json'
        require(done['domain']==d and done['manifest']==dict(path=str(manifest),sha256=sha(manifest)), 'new source manifest')
        files=read(manifest)['files']
        for n,h in files.items():
            item=p.parent/n
            require(item.resolve()==item and item.is_relative_to(p.parent) and sha(item)==h,'asset drift '+n)
        for t in c['tasks']:
            if t['domain']==d:
                require(t['data_path']==str(p.parent/'prefix') and
                        done['metadata']['sha256']==t['metadata_sha256'] and
                        t['native_artifacts']=={k:done['artifacts'][k] for k in dual.ROLES.get(t['model'],[])},'artifact roles')
    used=set()
    for r in c['reuse']['records']:
        root=Path(r['producer'])
        key=(r['version'],r['domain'],r['variant'],r['H'])
        require(key not in used and sha(root/r['task']/'test-result.json')==r['result'] and
                sha(root/'claims'/(r['task']+'.json'))==r['claim'] and
                sha(root/r['task']/'resolved.json')==r['resolved'] and read(root/'runtime.json')['commit']==r['commit'],
                'ambiguous or stale historical row')
        used.add(key)


def verify_task(t,config,credential):
    require(config['new_data']==credential['new_data'] and config['preparation']==credential['preparation'],'admission data')
    p=Path(t['data_path'])/'metadata.json'
    require(sha(p)==t['metadata_sha256'],'prefix identity')
    meta=read(p)
    require(all(t[k]==meta[k] for k in ['features','node_order','endpoints']),'data profile')
    if t['dataset_variant']=='remove_zero':
        require(meta['projection']==config['maps'][t['domain']] and t['preparation_sha256']==config['preparation']['sha256'],
                'projection mismatch')
    return binding(t)


def summaries(config,folder,standard):
    """One comparison per logical setting. Historical counts never enter fresh access."""
    import math
    from .runtime_io import write_new
    from .test_results import metric
    index={}
    stations=[]
    def add(v,d,var,h,mode,task,producer,metrics):
        key=v,d,var,h,mode
        require(key not in index,'ambiguous comparison producer')
        a,b=metric(metrics)
        index[key]=dict(task=task,producer=producer,mae=a,mse=b)
    for r in config['reuse']['records']:
        v=0 if r['version']=='base' else int(r['version'][1:])
        add(v,r['domain'],r['variant'] if r['domain'] in CITIES else '—',r['H'],'full',
            r['task'],r['producer'],r)
    for t,s in zip(config['tasks'],standard,strict=True):
        require(t['id']==s['task'],'result order')
        result=read(folder/t['id']/'test-result.json')
        m=result['formal_train_standardized']
        if t['domain']==MP:
            subs=result['stations']
            require(set(subs)==set(t['node_order']),'station coverage')
            for k in ('sae','sse','count'):
                require(math.isclose(math.fsum(q[k] for q in subs.values()),m[k],rel_tol=1e-11,abs_tol=1e-12),
                        'station sum '+k)
            for station,q in subs.items():
                metric(q)
                stations.append(dict(task=t['id'],station=station,**q))
        if t['chapter_version'] is not None:
            add(t['chapter_version'],t['domain'],t['dataset_variant'],t['H'],t['mode'],t['id'],str(folder),m)
    write_new(folder/'mp-stations.json',stations)
    paired=[]
    for v in VERSIONS:
        for d,var in [('UrbanEV','—'),*((k,x) for x in ('full','remove_zero') for k in CITIES),(ST,'—'),(MP,'—')]:
            group=[]
            for h in (HORIZONS if d in ('UrbanEV',ST) else (3,) if d==MP else (1,)):
                group.append(dict(version=v,domain=d,variant=var,H=h,
                                  time=index[0,d,var,h,'full'],**{k:index[v,d,var,h,k] for k in ADAPTER}))
            paired.extend(group)
            if len(group)==4:
                averages={k:{m:math.fsum(r[k][m] for r in group)/4 for m in ('mae','mse')}
                          for k in ('time',*ADAPTER)}
                paired.append(dict(version=v,domain=d,variant=var,H='equal-4',**averages))
    require(len(paired)==115 and len(index)==336,'paired coverage')
    write_new(folder/'ablation-comparison.json',paired)

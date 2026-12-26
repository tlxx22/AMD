"""One approved CHARGED subset replay, separate from future development templates."""
import hashlib
import json
from pathlib import Path
from .imports import sha
from .runtime_io import read
from .test_results import CITIES, DOMAINS, ROOT, require

SCOPE = 'm7-charged-remove-zero-132-r1'
REVISION = 'charged_dual_protocol_r1'
PACKAGE = ROOT/'M7-CHARGED-dual-protocol-v18-v22-implementation-r2'
ATTEMPT = 'run-remove-zero-r1'
RUN = PACKAGE/ATTEMPT
SOURCE = 'ff13cefe0c9e15073d02ad1e57efb4054dd70c5a'
VARIANT = 'remove_zero'
NS = dict(zip(CITIES,[1388,35,224,62,41,1379]))
STEPS = dict(zip(CITIES,[876,110,110,110,110,438]))
MODELS = 'AMD DLinear ModernTCN PatchTST TimeMixer TimeXer iTransformer PDFormer HimNet TESTAM D2STGNN MegaCRN STDN STAEformer GraphWaveNet AGCRN ModernTCN-UV-v10 ch4_v10_bd_routedcenter_v18 ch4_v10_bd_basisview_v19 ch4_v10_bd_peerstat_v20 ch4_v10_bd_bandpoly_v21 ch4_v10_bd_peerinteract_v22'.split()
ROLES = {'PDFormer':['adj_mx','dtw_matrix','laplacian8','pattern_keys','sh_mx'],
         'D2STGNN':['d2_supports'],'GraphWaveNet':['gwn_supports'],'STDN':['laplacian32']}


def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def mapping(nodes, official):
    selected = set(official)
    require(len(selected)==len(official)>0 and len(nodes)==len(set(nodes)) and selected<=set(nodes),'station identity')
    order = [i for i,n in enumerate(nodes) if n in selected]
    kept = [nodes[i] for i in order]
    return dict(full_order=nodes,node_order=kept,full_index=order,official_index=[official.index(n) for n in kept],
                order_sha256=digest(kept),set_sha256=digest(sorted(selected)),official_order_sha256=digest(official))


def task_id(city,variant,model):
    return f'{city}-{variant}-H1-{model}-s2024'


def legacy(t):
    if t.get('dataset_variant') is None:
        return t
    require(t['id']==task_id(t['domain'],t['dataset_variant'],t['model']),'variant id')
    return dict(t,id=f"{t['domain']}-H1-{t['model']}-s2024")


def groups(tasks):
    return [dict(domain=d,id=f'g{i+1:02}-{d}-remove_zero',task_ids=[t['id'] for t in tasks if t['domain']==d]) for i,d in enumerate(CITIES)]


def validate(c):
    from .resources import validate_resources
    require(c['scope']==SCOPE and c['model_revision']==REVISION and c['models']==MODELS and
            c['execution_authorized'] is False and c['test_usage']=='development_feedback_not_blind' and
            c['test_schedule']=='per_data_group_train_freeze_test','dual scope')
    tasks=c['tasks']
    require(len(tasks)==c['training_jobs']==c['formal_test_evaluations']==132 and
            c['execution_groups']==groups(tasks),'dual coverage')
    for t,(d,model) in zip(tasks,((d,k) for d in CITIES for k in MODELS)):
        p=t['training']
        require(t['domain']==d and t['model']==model and t['dataset_variant']==VARIANT and
                t['id']==task_id(d,VARIANT,model) and not t.get('ablation') and t['mode']=='full' and
                t['chapter_version']==(MODELS.index(model)+1 if model in MODELS[17:] else None),'dual order')
        require(t['N']==NS[d]==len(t['node_order']) and t['node_order']==c['maps'][d]['node_order'] and
                t['data_path']==str(Path(c['preparation']['path'])/VARIANT/d/'prefix') and
                t['preparation_sha256']==c['preparation']['sha256'] and t['native_roles']==ROLES.get(model,[]) and
                t['features']==['volume','temp','humidity','pressure'] and t['endpoints']==[3513,3952,4392] and
                (t['L'],t['H'],t['P'],t['C'],t['target_idx'])==(12,1,1,4,0),'dual data')
        require(t['seed']==p['seed']==2024 and p['batch']==p['eval_batch']=={'AMS':4,'SZH':8}.get(d,32)
                and p['max_epochs']==p['cap']==50 and p['patience']==20 and p['dtype']=='float32'
                and p['optimizer']=='Adam' and p['scheduler']['name']=='OneCycleLR' and p['clip_norm']==5
                and p['best']=='strict_less_train_standardized_validation_mse'
                and t['steps_per_epoch']==(3513-12+p['batch']-1)//p['batch']==STEPS[d]
                and t['max_updates']==50*STEPS[d],'training budget')
    require(sum(t['max_updates'] for t in tasks)==c['proposed_max_optimizer_updates']==1929400 and
            c['max_run_epochs']==6600 and c['previous_test_evaluations']==659,'total')
    require(c['resource_plan']['startup_min_free_mib']==65536 and c['publish_results'] is True,'dual headroom/publish')
    require(c['preparation']['policy']=='verify_only' and c['preparation']['official_commit']==SOURCE and
            c['preparation']['mapping']==digest(c['maps']) and c['preparation']['git_blob_manifest']==digest(c['official'])
            and c['source_binding'][c['archive']]==c['preparation']['archive_sha256'],'dual source identity')
    validate_resources(c)


def template(third=False):
    rows=[]
    for d in DOMAINS:
        modes=['full']
        if d in ('UrbanEV','LOA'):
            modes+=['no_B','no_D']+(['no_third'] if third else [])
        for v in (['full','remove_zero'] if d in CITIES else ['—']):
            for mode in modes:
                for h in ([3,6,9,12] if d=='UrbanEV' else [1]):
                    cap = 200 if d.startswith('PEMS') else 50
                    steps = dict(STEPS,UrbanEV=109 if h<=6 else 108,PEMS04=636,PEMS08=669)[d]
                    rows.append(dict(domain=d,dataset_variant=v,H=h,P=12 if cap==200 else 1,mode=mode,
                                     key=f'{d}-{v}-H{h}-{mode}',epochs=cap,updates=steps*cap))
    return rows


def verify_assets(config, domain=None):
    """Verify only immutable data identities. Independent of training credentials."""
    binding=config['preparation']
    directory=Path(binding['path'])
    require(directory.is_absolute() and directory.resolve()==directory,'unexpected data directory')
    def control(name, expected):
        path=directory/name
        require(path.is_file() and path.resolve()==path and sha(path)==expected,'missing/drifted '+name)
        return path
    done=read(control('complete.json',binding['sha256']))
    require(done['schema']=='charged-reusable-data-v1' and done['variant']==VARIANT and
            done['status']=='accepted' and done['derived_gates'] is True and done['raw_exact'] is False and
            done['accepted_differences']==60389,'unaccepted preparation')
    require(binding['manifest_sha256']==done['manifest_sha256'] and
            binding['preparation_sha256']==done['preparation_sha256'],'data control mismatch')
    files=read(control('manifest.json',done['manifest_sha256']))['files']
    control('checksums.sha256',done['checksums_sha256'])
    proof=read(control('preparation.json',done['preparation_sha256']))
    require(len(files)==done['payload'] and proof['variant']==VARIANT and
            set(proof['cities'])==set(CITIES) and proof['model_test_processed'] is False,'asset scope')
    if domain is None:
        actual={str(p.relative_to(directory)) for p in directory.rglob('*') if p.is_file()}
        require(actual==set(files)|set(done['controls']),'data package set mismatch')
    for rel,r in files.items():
        if domain is not None and not rel.startswith('remove_zero/'+domain+'/'):
            continue
        path=directory/rel
        require(not Path(rel).is_absolute() and path.resolve()==path and path.is_relative_to(directory)
                and path.stat().st_size==r['bytes'] and sha(path)==r['sha256'],'asset drift '+rel)
    def bound(ref, parent):
        path=Path(ref['path'])
        require(path.is_relative_to(parent) and files[str(path.relative_to(directory))]['sha256']==ref['sha256'],
                'unbound data reference')
        return path
    projection=read(bound(proof['projection'],directory))
    require(projection['archive']['path']==config['archive'] and
            projection['archive']['sha256']==config['source_binding'][config['archive']],'source archive mismatch')
    results={}
    for d in ([domain] if domain else CITIES):
        base=directory/VARIANT/d
        r=read(bound(proof['cities'][d],base))
        prefix=base/'prefix'
        meta=read(control(str((prefix/'metadata.json').relative_to(directory)),r['metadata_sha256']))
        nodes=config['maps'][d]['node_order']
        require(projection['maps'][d]==meta['projection']==config['maps'][d] and meta['nodes']==len(nodes) and
                r['domain']==meta['city']==d and meta['dataset_variant']==r['dataset_variant']==VARIANT and
                r['derived_exact'] is True and r['comparison']=='bound_precision_exception' and
                meta['node_order']==nodes and r['order_sha256']==digest(nodes) and
                r['scaler_sha256']==digest(meta['scaler']) and meta['endpoints']==[3513,3952,4392] and
                meta['test_observations_loaded'] is False,'data variant, scaler or order drift')
        for name,h in meta['files'].items():
            bound(dict(path=str(prefix/name),sha256=h),prefix)
        for k in ('pattern','fixed'):
            bound(r[k],base)
        for k in set().union(*ROLES.values()):
            bound(r['artifacts'][k],base)
        results[d]=r
    return results


def resolve(t, config, pin):
    d=t['domain']
    require(pin==config['preparation']['sha256'] and t['dataset_variant']==VARIANT and
            t['node_order']==config['maps'][d]['node_order'] and
            t['data_path']==str(Path(config['preparation']['path'])/VARIANT/d/'prefix'),'unbound prepared task')
    identity=verify_assets(config,d)[d]
    require(t['metadata_sha256']==identity['metadata_sha256'] and t['preparation_sha256']==pin,'prefix identity')
    return dict(t,preparation=config['preparation'],native_identities=identity,native_artifacts={k:identity['artifacts'][k] for k in t['native_roles']})



def evaluation_data(task, folder):
    """Only after this city's complete freeze and this task's exclusive test claim."""
    from .runtime_io import write_new
    from .grouped_execution import freeze_path
    c=read(folder/'config.json')
    name=task['id']
    path=freeze_path(c,folder,name)
    claim=read(folder/'claims'/(name+'.json'))
    group=next(g for g in c['execution_groups'] if name in g['task_ids'])
    frozen=read(path)
    pin=c['preparation']['sha256']
    require(claim['task_id']==name and claim['freeze_sha256']==sha(path) and
            claim['freeze_path']==str(path.relative_to(folder)) and claim['dataset_variant']==VARIANT and
            task['preparation_sha256']==claim['preparation_sha256']==pin and
            all(row['training_binding']['preparation_sha256']==pin for row in frozen['tasks']) and
            frozen['config_sha256']==sha(folder/'config.json') and
            [r['task_id'] for r in frozen['tasks']]==group['task_ids'],'test admission')
    dest=folder/'test-data'/VARIANT/task['domain']
    before=Path(task['data_path'])
    require(sha(before/'metadata.json')==task['metadata_sha256'],'prefix metadata drift')
    meta=read(before/'metadata.json')
    require(meta['projection']==c['maps'][task['domain']] and meta['node_order']==task['node_order']
            and meta['endpoints']==task['endpoints'] and meta['features']==task['features']
            and meta['dataset_variant']==VARIANT and meta['source_archive']['path']==c['archive']
            and meta['source_archive']['sha256']==c['source_binding'][c['archive']],'evaluation source drift')
    if not dest.exists():
        build_tail(dest,before,meta)
        write_new(dest/'complete.json',dict(preparation_sha256=pin,metadata_sha256=sha(dest/'metadata.json')))
    proof=read(dest/'complete.json')
    require(proof['preparation_sha256']==pin and sha(dest/'metadata.json')==proof['metadata_sha256'],'test input identity')
    actual=read(dest/'metadata.json')
    for k in ('node_order','features','endpoints','scaler','dataset_variant','projection','source_archive','graph','target_idx'):
        require(meta[k]==actual[k],'test prefix mismatch '+k)
    for n in ('geo.npy','sem.npy','target_scale.npy'):
        require(actual['files'][n]==meta['files'][n],'test support drift')
    for n,h in actual['files'].items():
        require(sha(dest/n)==h,'test input drift')
    return dest


def build_tail(dest, prefix, meta):
    """Create evaluation arrays from frozen prefix plus the newly admitted test tail."""
    import io
    import shutil
    import zipfile
    import numpy as np
    import pandas as pd
    from .prepare_data import prefix as table
    from .data import causal_fill
    from .runtime_io import write_new
    _,cut,end=meta['endpoints']
    nodes=meta['node_order']
    archive=meta['source_archive']
    require(sha(archive['path'])==archive['sha256'],'test archive mismatch')
    with zipfile.ZipFile(archive['path']) as z:
        def load(n):
            with z.open(meta['member_base']+'/'+n+'.csv') as raw,io.TextIOWrapper(raw,encoding='utf-8-sig') as s:
                return table(s,end)
        volume=load('volume')
        weather=load('weather')
    clock=pd.date_range('2023-04-01',periods=end,freq='h').to_numpy()
    for frame in (volume,weather):
        require(np.array_equal(pd.to_datetime(frame.iloc[:,0]).to_numpy(),clock),'test clock drift')
    require(list(volume.columns[1:])==meta['projection']['full_order'],'test volume order')
    mean=np.asarray(meta['scaler']['mean'])
    scale=np.asarray(meta['scaler']['scale'])
    v=volume[nodes].apply(pd.to_numeric,errors='raise').to_numpy(float)
    w=weather[['temp','humidity','pressure']].apply(pd.to_numeric,errors='raise').to_numpy(float)
    raw=np.concatenate((v[...,None],np.broadcast_to(w[:,None],(end,len(nodes),3))),axis=-1)
    # Raw history is needed only for the boundary carry; do not refit any statistic.
    valid=np.isfinite(raw)
    x=((causal_fill(raw,valid,mean)[cut:]-mean)/scale).astype(np.float32)
    y=((v[cut:]-mean[0])/scale[0]).astype(np.float32)
    dest.mkdir(parents=True,exist_ok=False)
    for k,a in dict(x=x,y=y,valid=valid[cut:,:,0],times=clock[cut:]).items():
        p=prefix/(k+'.npy')
        require(sha(p)==meta['files'][p.name],'changed prefix '+k)
        prev=np.load(p,mmap_mode='r',allow_pickle=False)
        require(len(prev)==cut and (k!='times' or np.array_equal(prev,clock[:cut])),'changed prefix axis')
        np.save(dest/p.name,np.concatenate((prev,a)),allow_pickle=False)
    for n in ('geo.npy','sem.npy','target_scale.npy'):
        shutil.copyfile(prefix/n,dest/n)
    write_new(dest/'metadata.json',dict(meta,files={p.name:sha(p) for p in dest.glob('*.npy')},
             target_missing=int((~valid[...,0]).sum()),input_missing_by_variable=(~valid).sum((0,1)).tolist(),
             last_read=str(clock[-1]),test_observations_loaded=True,training_prefix_sha256=sha(prefix/'metadata.json')))

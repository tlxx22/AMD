"""Isolated bare origin, supervisor and worker inputs for dual admission tests."""
from contextlib import ExitStack, contextmanager
import os
import subprocess
import sys
import types
from pathlib import Path
from unittest.mock import patch
from ch4 import queue, reporting, public_review_v10 as review
from ch4.imports import sha
from ch4.runtime_io import read, write_new


def git(root, *args):
    return subprocess.check_output(['git','-C',str(root),'-c','user.email=fixture@example.invalid',
        '-c','user.name=fixture','-c','commit.gpgsign=false',*args],stderr=subprocess.PIPE).decode().strip()


def make_repo(path, branch, files):
    path.mkdir()
    git(path,'init','-q')
    git(path,'symbolic-ref','HEAD','refs/heads/'+branch)
    for name in files:
        p=path/name;p.parent.mkdir(exist_ok=True);p.write_text('{}\n')
    git(path,'add','--',*files);git(path,'commit','-qm','fixture')
    return git(path,'rev-parse','HEAD')


@contextmanager
def fixture(base,c):
    code=base/'code';public=base/'docs'
    head=make_repo(code,'M7-charged-dual-protocol',['ch4/temporal_sources.json','seed.py'])
    # Keep the dependency a real, parseable Python file ({} is a valid expression).
    remote=base/'origin.git';remote.mkdir();git(remote,'init','--bare','-q')
    git(code,'remote','add','origin',str(remote));git(code,'push','-qu','origin','HEAD')
    doc_head=make_repo(public,'thesis-docs',review.DOCUMENTS)
    package=base/'amd-execution-evidence/m7/fixture-package';package.mkdir(parents=True)
    run=package/'run-remove-zero-r1';cfg=package/'development-plan.json';ap=package/'AUTH.json'
    synthetic_data(base,c)
    source=base/'source.txt';source.write_text('bound fixture')
    c['source_binding']={str(p):sha(p) for p in (code/'seed.py',source)}
    c['source_binding'][c['archive']]=sha(c['archive'])
    c['dependency_identity']={'source_snapshots':{}}
    env=base/'environment.json';write_new(env,dict(python=sys.executable,version=sys.version,libraries={},core_files={}))
    c['environment']=dict(path=str(env),sha256=sha(env));c['resource_plan']['global_lock']=str(base/'fixture.lock')
    write_new(package/'prior.json',[])
    c['history']=dict(path=str(package/'prior.json'),sha256=sha(package/'prior.json'))
    write_new(cfg,c)
    auth=dict(preparation=c['preparation'],closure_reference=dict(path=str(source),sha256=sha(source)),scope=c['scope'],model_revision=c['model_revision'],commit=head,attempt_path=str(run),
        review_approved=True,formal_training_authorized=True,test_usage=c['test_usage'],config_sha256=sha(cfg),
        resource_plan=c['resource_plan'],resource_evidence={},task_ids=[t['id'] for t in c['tasks']],
        public_document_review=dict(commit=doc_head,sha256={p:sha(public/p) for p in review.DOCUMENTS}))
    write_new(ap,auth)
    def fixture_schema(plan):
        if plan.get('fixture_only') is not True:raise AssertionError('expected synthetic schema')
    with ExitStack() as st:
        for obj,key,value in [(queue,'ROOT',code),(review,'PUBLIC_ROOT',public),(queue.dual,'PACKAGE',package),
            (queue,'validate_plan',fixture_schema),(reporting,'validate_plan',fixture_schema),
            (queue,'execution_seeds',lambda *args:[(code/'seed.py',code)]),
            (queue,'execution_assets',lambda *args:{}),(queue,'verify_gpu_allocation',lambda *_:{'synthetic':True})]:
            st.enter_context(patch.object(obj,key,value))
        st.enter_context(patch.dict(os.environ,CUDA_VISIBLE_DEVICES=c['resource_plan']['visible_devices']))
        from ch4 import dual_assets, test_results
        publish=test_results.publish
        from ch4 import prepare_data, native_graphs
        for module,names in [(dual_assets,['download','prepare','compare']),
                             (prepare_data,['charged','fit_scaler','save_domain']),
                             (native_graphs,['train_dtw','fit_patterns','save_fixed_artifacts'])]:
            for name in names:
                st.enter_context(patch.object(module,name,side_effect=AssertionError('forbidden '+name)))
        original=review.write_credential
        def credential(path,receipt):
            result=original(path,receipt)
            if c.get('fail_prepare'):
                (base/'prepared'/'complete.json').write_text('{}')
            return result
        st.enter_context(patch.object(review,'write_credential',side_effect=credential))
        st.enter_context(patch.object(test_results,'publish',side_effect=lambda *args:publish(*args,target=base/'result.md')))
        yield cfg,ap,run,(sha(cfg),sha(ap))


def synthetic_run(task,out,phase,stop,binding,**kwargs):
    name=task['id'];root=out.parent;stop()
    assert read(root/'config.json')['fixture_only']
    with (root/'fixture-events.jsonl').open('a') as f:f.write(phase+' '+name+'\n')
    if phase=='train':
        (out/'train-access.jsonl').write_text('{"event":"optimizer_completed","updates":1}\n')
        (out/'history.jsonl').write_text('{"epoch":1,"updates":1}\n')
        if task.get('synthetic_fail'):raise RuntimeError('deliberate synthetic group failure')
        for n in ('best.pt','last.pt'):(out/n).write_bytes(b'synthetic')
        write_new(out/'resolved.json',task)
        result=dict(task_id=name,training_complete=True,test_accesses=0,epochs=1,updates=1,elapsed_seconds=.01,
                    binding=binding,best_sha256=sha(out/'best.pt'),last_sha256=sha(out/'last.pt'))
        write_new(out/'train-result.json',result)
    else:
        stub=out/'test_predictions';stub.mkdir()
        for n in ('prediction','truth','mask','origin','node_ids','target_times'):(stub/(n+'.npy')).write_bytes(b'synthetic')
        (out/'test-access.jsonl').write_text('{"event":"before_forward","phase":"test","batch":0,"origins":[12]}\n{"event":"after_forward","phase":"test","batch":1,"samples":1,"valid":1}\n')
        pos=dict(mse=.25,mae=.5,sse=.25,sae=.5,count=1)
        metric=dict(pos,sse=.25*task['P'],sae=.5*task['P'],count=task['P'])
        result=dict(dataset_variant="remove_zero",mode="full",formal_train_standardized=metric,auxiliary_physical_units=metric,
                    positions_train_standardized=[pos]*task['P'],origins=1,batches=1)
        write_new(out/'test-result.json',dict(result,task_id=name,best_sha256=binding['best_sha256']))
    return result


def child():
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument('command')
    for n in ('folder','phase','task','anchor'):parser.add_argument('--'+n,required=True)
    a=parser.parse_args();folder=Path(a.folder);package=folder.parent
    queue.ROOT=package.parents[2]/'code';queue.dual.PACKAGE=package
    fake=types.ModuleType('ch4.worker');fake.run=synthetic_run
    def tail(dest,prefix,meta):
        write_new(dest/'metadata.json',dict(meta,test_observations_loaded=True))
        for n in meta['files']:
            (dest/n).write_bytes((prefix/n).read_bytes())
    def forbidden(*args,**kwargs):raise AssertionError('worker entered data preparation')
    mods={'ch4.worker':fake}
    for module in ('dual_assets','prepare_data','prepare_native_patterns','native_graphs','pattern_retry'):
        sentinel=types.ModuleType('ch4.'+module)
        for key in ('download','prepare','compare','charged','fit_scaler','save_domain','train_dtw',
                    'fit_patterns','fit_bounded','save_fixed_artifacts'):
            setattr(sentinel,key,forbidden)
        mods[sentinel.__name__]=sentinel
    with patch.dict(sys.modules,mods),patch.object(queue,'configure_threads',return_value={}),patch.object(queue.dual,'build_tail',side_effect=tail):
        queue.worker(folder,a.task,a.phase,a.anchor)


def execute(base,c, mutate=None):
    real=subprocess.Popen
    work=Path(__file__).resolve().parents[1]
    with fixture(base,c) as (cfg,ap,run,pair):
        def popen(cmd,**kw):
            if 'ch4.queue' in cmd:
                ix=cmd.index('-m')
                cmd=cmd[:ix]+['-c','from tests.dual_fixture import child;child()']+cmd[ix+2:]
                kw['env']=dict(kw['env'],CUDA_VISIBLE_DEVICES='',PYTHONPATH=str(work),GIT_SSH_COMMAND='false',SSH_AUTH_SOCK='/missing')
                if not (base/'offline').exists():
                    (base/'offline').touch()
                    if c.get('fail_assets'):
                        (base/'prepared'/'manifest.json').write_text('corrupt')
                    if c.get('synthetic_corrupt'):
                        (run/'initial-admission.json').write_text('{}')
                    if c.get('synthetic_drift'):
                        (base/'source.txt').write_text('fixture drift')
                    # The actual remote disappears; local git and working-tree checks stay active.
                    (base/'origin.git').rename(base/'offline.git')
                    (base/'docs'/review.DOCUMENTS[0]).write_text('public document edited after arm')
            return real(cmd,**kw)
        with patch.object(subprocess,'Popen',side_effect=popen),patch.object(queue,'PROCESS_POLL_SECONDS',.01):
            if mutate:
                orig=reporting.verify_payload
                control_checks=0
                def payload(folder,files,*,with_controls):
                    nonlocal control_checks
                    orig(folder,files,with_controls=with_controls)
                    control_checks += int(with_controls)
                    if control_checks==2 and not (base/'injected').exists():
                        (base/'injected').touch();mutate(base,run)
                with patch.object(reporting,'verify_payload',side_effect=payload):
                    queue.supervise(cfg,ap,run,expected=pair)
            else:
                try:queue.supervise(cfg,ap,run,expected=pair)
                except Exception:
                    for log in (run/'logs').glob('*.log'):
                        if log.stat().st_size:print(log.name,log.read_text()[-2000:],file=sys.stderr)
                    raise
    return run


def synthetic_data(base,c):
    dual=queue.dual
    p=base/'prepared'
    archive=base/'archive.txt'
    archive.write_text('synthetic')
    c['archive']=str(archive)
    c['source_binding']={str(archive):sha(archive)}
    c['maps']={d:dual.mapping(['a','b'],['b','a']) for d in dual.CITIES}
    def item(path,obj):
        write_new(path,obj)
        return dict(path=str(path),sha256=sha(path))
    project=item(p/'projection.json',dict(archive=dict(path=str(archive),sha256=sha(archive)),maps=c['maps']))
    cities={}
    for d,m in c['maps'].items():
        b=p/dual.VARIANT/d
        prefix=b/'prefix'
        files={k+'.npy':item(prefix/(k+'.npy'),{})['sha256'] for k in ['geo','sem','target_scale']}
        meta=dict(nodes=2,node_order=m['node_order'],city=d,dataset_variant=dual.VARIANT,
                  features=['volume','temp','humidity','pressure'],test_observations_loaded=False,
                  endpoints=[3513,3952,4392],projection=m,scaler={},graph={},target_idx=0,
                  source_archive=dict(path=str(archive),sha256=sha(archive)),files=files)
        metadata=item(prefix/'metadata.json',meta)
        cities[d]=item(b/'identity.json',dict(domain=d,derived_exact=True,dataset_variant=dual.VARIANT,
             order_sha256=dual.digest(m['node_order']),scaler_sha256=dual.digest({}),
             metadata_sha256=metadata['sha256'],fixed=item(b/'fixed.json',{}),pattern=item(b/'pattern.json',{}),
             comparison='bound_precision_exception',artifacts={k:item(b/(k+'.json'),{}) for k in sum(dual.ROLES.values(),[])}))
    proof=item(p/'preparation.json',dict(variant=dual.VARIANT,cities=cities,projection=project,model_test_processed=False))
    files={str(x.relative_to(p)):dict(bytes=x.stat().st_size,sha256=sha(x)) for x in p.rglob('*') if x.is_file()}
    manifest=item(p/'manifest.json',dict(files=files))
    checks=item(p/'checksums.sha256',files)
    done=item(p/'complete.json',dict(schema='charged-reusable-data-v1',variant=dual.VARIANT,status='accepted',
         raw_exact=False,derived_gates=True,accepted_differences=60389,payload=len(files),
         controls=['complete.json','manifest.json','checksums.sha256'],manifest_sha256=manifest['sha256'],
         checksums_sha256=checks['sha256'],preparation_sha256=proof['sha256']))
    c['preparation']=dict(path=str(p),sha256=done['sha256'],manifest_sha256=manifest['sha256'],preparation_sha256=proof['sha256'])
    for t in c['tasks']:
        prefix=p/dual.VARIANT/t['domain']/'prefix'
        t.update(data_path=str(prefix),metadata_sha256=sha(prefix/'metadata.json'),preparation_sha256=done['sha256'])
    return p

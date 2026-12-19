"""Isolated bare origin, supervisor and worker inputs for v17 admission tests."""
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
    head=make_repo(code,'M7-v10-BD-v17',['ch4/temporal_sources.json','seed.py'])
    # Keep the dependency a real, parseable Python file ({} is a valid expression).
    remote=base/'origin.git';remote.mkdir();git(remote,'init','--bare','-q')
    git(code,'remote','add','origin',str(remote));git(code,'push','-qu','origin','HEAD')
    doc_head=make_repo(public,'thesis-docs',review.DOCUMENTS)
    package=base/'amd-execution-evidence/m7/fixture-package';package.mkdir(parents=True)
    run=package/'run-v17-r1';cfg=package/'development-plan.json';ap=package/'AUTH.json'
    for t in c['tasks']:
        meta=base/t['domain']/'metadata.json'
        if not meta.exists():
            write_new(meta,dict(nodes=t['N'],features=t['features'],node_order=t['node_order'],endpoints=t['endpoints']))
        t['data_path']=str(meta.parent);t['metadata_sha256']=sha(meta)
    source=base/'source.txt';source.write_text('bound fixture')
    c['source_binding']={str(p):sha(p) for p in (code/'seed.py',source)}
    from ch4.bd_spec_v17 import CONTROLS
    rows = []
    for cell,(logical,model,commit,digest) in CONTROLS.items():
        for task in c['tasks']:
            if task['model']!=c['models'][0] or task['domain'] not in ('UrbanEV','PEMS08'):
                continue
            name = f"{task['domain']}-H{task['H']}-{model}-s2024"
            rows.append(dict(cell=cell,control_revision=logical,model=model,producer_commit=commit,
                config_sha256=digest,task_id=name,scientific_task=dict(task,id=name,model=model,model_revision=model),
                new_train=0,new_validation=0,new_test=0,new_claim=0,new_cost=0))
    cache = package/'reused-results.json'
    write_new(cache,dict(cached_controls=rows,test_evaluations_new=0))
    c['reused_results']=dict(path=str(cache),sha256=sha(cache))
    c['source_binding'][str(cache)]=sha(cache)
    c['dependency_identity']={'source_snapshots':{}}
    env=base/'environment.json';write_new(env,dict(python=sys.executable,version=sys.version,libraries={},core_files={}))
    c['environment']=dict(path=str(env),sha256=sha(env));c['resource_plan']['global_lock']=str(base/'fixture.lock')
    write_new(cfg,c)
    auth=dict(scope=c['scope'],model_revision=c['model_revision'],commit=head,attempt_path=str(run),
        review_approved=True,formal_training_authorized=True,test_usage=c['test_usage'],config_sha256=sha(cfg),
        resource_plan=c['resource_plan'],resource_evidence={},task_ids=[t['id'] for t in c['tasks']],
        public_document_review=dict(commit=doc_head,sha256={p:sha(public/p) for p in review.DOCUMENTS}))
    write_new(ap,auth)
    def fixture_schema(plan):
        if plan.get('fixture_only') is not True:raise AssertionError('expected synthetic schema')
    with ExitStack() as st:
        for obj,key,value in [(queue,'ROOT',code),(review,'PUBLIC_ROOT',public),(review,'PACKAGE_V17',package),
            (queue,'validate_plan',fixture_schema),(reporting,'validate_plan',fixture_schema),
            (queue,'execution_seeds',lambda *args:[(code/'seed.py',code)]),
            (queue,'execution_assets',lambda *args:{}),(queue,'verify_gpu_allocation',lambda *_:{'synthetic':True})]:
            st.enter_context(patch.object(obj,key,value))
        st.enter_context(patch.dict(os.environ,CUDA_VISIBLE_DEVICES=c['resource_plan']['visible_devices']))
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
        result=dict(formal_train_standardized=metric,auxiliary_physical_units=metric,
                    positions_train_standardized=[pos]*task['P'],origins=1,batches=1)
        write_new(out/'test-result.json',dict(result,task_id=name,best_sha256=binding['best_sha256']))
    return result


def child():
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument('command')
    for n in ('folder','phase','task','anchor'):parser.add_argument('--'+n,required=True)
    a=parser.parse_args();folder=Path(a.folder);package=folder.parent
    queue.ROOT=package.parents[2]/'code';review.PACKAGE_V17=package
    fake=types.ModuleType('ch4.worker');fake.run=synthetic_run
    with patch.dict(sys.modules,{'ch4.worker':fake}),patch.object(queue,'configure_threads',return_value={}),patch.object(queue,'prepare_final_domain',return_value=folder):
        queue.worker(folder,a.task,a.phase,a.anchor)


def execute(base,c, mutate=None):
    real=subprocess.Popen
    work=Path(__file__).resolve().parents[1]
    with fixture(base,c) as (cfg,ap,run,pair):
        def popen(cmd,**kw):
            if 'ch4.queue' in cmd:
                ix=cmd.index('-m')
                cmd=cmd[:ix]+['-c','from tests.v17_admission_fixture import child;child()']+cmd[ix+2:]
                kw['env']=dict(kw['env'],CUDA_VISIBLE_DEVICES='',PYTHONPATH=str(work),GIT_SSH_COMMAND='false',SSH_AUTH_SOCK='/missing')
                if not (base/'offline').exists():
                    (base/'offline').touch()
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
            else:queue.supervise(cfg,ap,run,expected=pair)
    return run

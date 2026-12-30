"""Fixed train-all -> freeze-all -> test-once -> seal queue. No AUTH creation."""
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
import argparse
import importlib.metadata
import fcntl
import json
import os
import signal
from pathlib import Path
import subprocess
import sys
import time
import traceback
from .imports import sha
from .protocol import MODELS,validate_plan
from .dependencies import verify_closure,execution_seeds,execution_assets
from .runtime_io import read,write_new
from .runtime_io import proc_start,bounded_shutdown,PROCESS_POLL_SECONDS
from . import lifecycle
from .resources import (AUTH_BOUND_BLOCKERS,V2_AUTH_BOUND_BLOCKERS,V3_AUTH_BOUND_BLOCKERS,V4_AUTH_BOUND_BLOCKERS,V5_AUTH_BOUND_BLOCKERS,V6_AUTH_BOUND_BLOCKERS,V7_AUTH_BOUND_BLOCKERS,V8_AUTH_BOUND_BLOCKERS,V9_AUTH_BOUND_BLOCKERS,V10_AUTH_BOUND_BLOCKERS,V11_AUTH_BOUND_BLOCKERS,V12_AUTH_BOUND_BLOCKERS,V13_AUTH_BOUND_BLOCKERS,V14_AUTH_BOUND_BLOCKERS,V15_AUTH_BOUND_BLOCKERS,V16_AUTH_BOUND_BLOCKERS,V17_AUTH_BOUND_BLOCKERS,V18_AUTH_BOUND_BLOCKERS,V19_AUTH_BOUND_BLOCKERS,BATCH_AUTH_BOUND_BLOCKERS,worker_environment,configure_threads,verify_gpu_allocation)

ROOT=Path(__file__).resolve().parents[1]
SCOPE='m7-v10-spatial-216-v1'


def git(*args):return subprocess.check_output(['git','-C',str(ROOT),*args],text=True,timeout=30).strip()


def verify_files(binding):
    for path,expected in binding.items():
        if sha(path)!=expected:raise PermissionError('bound bytes changed: '+path)


def verify_environment(reference):
    if sha(reference['path'])!=reference['sha256']:raise PermissionError('environment identity changed')
    environment=read(reference['path'])
    # Do not resolve symlinks: the isolated venv interpreter shares a base binary.
    if os.path.abspath(sys.executable)!=environment['python'] or sys.version!=environment['version']:
        raise PermissionError('bound M7 interpreter required')
    for package,version in environment['libraries'].items():
        if importlib.metadata.version(package)!=version:raise PermissionError('environment package changed: '+package)
    verify_files(environment['core_files'])


def admission(config,auth_path,online=True,*,folder=None,expected=None):
    from .public_review_v10 import snapshot, check_paths, PACKAGE, PACKAGE_V11, PACKAGE_V12, PACKAGE_V13, PACKAGE_V14, PACKAGE_V15, PACKAGE_V16, PACKAGE_V17, PACKAGE_V18, PACKAGE_V19, PACKAGE_BATCH
    c, config_sha, config_bytes = snapshot(config)
    a, auth_sha, _ = snapshot(auth_path)
    if expected is not None and expected != (config_sha, auth_sha):
        raise PermissionError('launch input identity changed')
    from .bd_spec import SCOPE as DEVELOPMENT_SCOPE
    from .bd_spec_v3 import SCOPE as V3_SCOPE
    from .bd_spec_v4 import SCOPE as V4_SCOPE
    from .bd_spec_v5 import SCOPE as V5_SCOPE
    from .bd_spec_v6 import SCOPE as V6_SCOPE
    from .bd_spec_v7 import SCOPE as V7_SCOPE
    from .bd_spec_v8 import SCOPE as V8_SCOPE
    from .bd_spec_v9 import SCOPE as V9_SCOPE
    from .bd_spec_v10 import SCOPE as V10_SCOPE
    if c.get('scope') not in (SCOPE,DEVELOPMENT_SCOPE,V3_SCOPE,V4_SCOPE,V5_SCOPE,V6_SCOPE,V7_SCOPE,V8_SCOPE,V9_SCOPE,V10_SCOPE,V11_SCOPE,V12_SCOPE,V13_SCOPE,V14_SCOPE,V15_SCOPE,V16_SCOPE,V17_SCOPE,V18_SCOPE,V19_SCOPE,BATCH_SCOPE,dual.SCOPE,cand.SCOPE) or a.get('scope')!=c['scope'] or a.get('review_approved') is not True or not a.get('commit'):raise PermissionError('post-review actual AUTH required')
    if c['scope'] in (DEVELOPMENT_SCOPE,V3_SCOPE,V4_SCOPE,V5_SCOPE,V6_SCOPE,V7_SCOPE,V8_SCOPE,V9_SCOPE,V10_SCOPE,V11_SCOPE,V12_SCOPE,V13_SCOPE,V14_SCOPE,V15_SCOPE,V16_SCOPE,V17_SCOPE,V18_SCOPE,V19_SCOPE,BATCH_SCOPE,dual.SCOPE,cand.SCOPE) and (a.get('formal_training_authorized') is not True or a.get('model_revision')!=c.get('model_revision') or a.get('test_usage')!='development_feedback_not_blind'):
        raise PermissionError('exact development authorization required')
    if c['scope'] in (V10_SCOPE,V11_SCOPE,V12_SCOPE,V13_SCOPE,V14_SCOPE,V15_SCOPE,V16_SCOPE,V17_SCOPE,V18_SCOPE,V19_SCOPE,BATCH_SCOPE,dual.SCOPE,cand.SCOPE):
        check_paths(config,auth_path,folder or '',a)
        if folder and Path(folder).exists():
            raise FileExistsError('existing v10 attempt')
    elif expected is not None or (folder is not None and Path(folder).resolve() in (PACKAGE/'run-v10-r1', PACKAGE_V11/'run-v11-r1', PACKAGE_V12/'run-v12-r1', PACKAGE_V13/'run-v13-r1', PACKAGE_V14/'run-v14-r1', PACKAGE_V15/'run-v15-r1', PACKAGE_V16/'run-v16-r1', PACKAGE_V17/'run-v17-r1', PACKAGE_V18/'run-v18-r1', PACKAGE_V19/'run-v19-r1', PACKAGE_BATCH/'run-v20-v22-r1')):
        raise PermissionError('launch scope changed')
    allowed_blockers=(["review and exact closure pending"] if c["scope"] in (dual.SCOPE,cand.SCOPE) else BATCH_AUTH_BOUND_BLOCKERS if c['scope']==BATCH_SCOPE else V19_AUTH_BOUND_BLOCKERS if c['scope']==V19_SCOPE else V18_AUTH_BOUND_BLOCKERS if c['scope']==V18_SCOPE else V17_AUTH_BOUND_BLOCKERS if c['scope']==V17_SCOPE else V16_AUTH_BOUND_BLOCKERS if c['scope']==V16_SCOPE else V15_AUTH_BOUND_BLOCKERS if c['scope']==V15_SCOPE else V14_AUTH_BOUND_BLOCKERS if c['scope']==V14_SCOPE else V13_AUTH_BOUND_BLOCKERS if c['scope']==V13_SCOPE else V12_AUTH_BOUND_BLOCKERS if c['scope']==V12_SCOPE else V11_AUTH_BOUND_BLOCKERS if c["scope"] == V11_SCOPE else V10_AUTH_BOUND_BLOCKERS if c['scope'] in (V10_SCOPE,V11_SCOPE,V12_SCOPE,V13_SCOPE,V14_SCOPE,V15_SCOPE,V16_SCOPE,V17_SCOPE,V18_SCOPE,V19_SCOPE,BATCH_SCOPE,dual.SCOPE,cand.SCOPE) else V9_AUTH_BOUND_BLOCKERS if c['scope']==V9_SCOPE else V8_AUTH_BOUND_BLOCKERS if c['scope']==V8_SCOPE else V7_AUTH_BOUND_BLOCKERS if c['scope']==V7_SCOPE else V6_AUTH_BOUND_BLOCKERS if c['scope']==V6_SCOPE else V5_AUTH_BOUND_BLOCKERS if c['scope']==V5_SCOPE else V4_AUTH_BOUND_BLOCKERS if c['scope']==V4_SCOPE else V3_AUTH_BOUND_BLOCKERS if c['scope']==V3_SCOPE else
                      V2_AUTH_BOUND_BLOCKERS if c['scope']==DEVELOPMENT_SCOPE else AUTH_BOUND_BLOCKERS)
    if set(c['preparation_blockers'])-set(allowed_blockers) or not c.get('resource_frozen'):raise PermissionError('unclosed engineering/resource admission')
    # The exact post-review AUTH and clean actual commit below discharge these
    # governance blockers without editing committed config to refill a commit.
    if c['scope']==SCOPE and (len(c['tasks'])!=216 or {t['model'] for t in c['tasks']}!=set(MODELS)):raise ValueError('exact scope')
    validate_plan(c)
    if c['scope']==cand.SCOPE and a.get('new_data')!=c['new_data']:
        raise PermissionError('new data authorization mismatch')
    if c['scope'] in (dual.SCOPE,cand.SCOPE):
        if a.get('preparation')!=c['preparation'] or not a.get('closure_reference'):
            raise PermissionError('dual authorization boundary')
        if sha(a['closure_reference']['path'])!=a['closure_reference']['sha256']:
            raise PermissionError('closure drift')
        (cand if c['scope']==cand.SCOPE else dual).verify_assets(c)
    for task in c['tasks']:
        meta_path=Path(task['data_path'])/'metadata.json';meta=read(meta_path)
        if sha(meta_path)!=task['metadata_sha256']:raise PermissionError('task metadata binding')
        if (task['N'],task['C'],task['node_order'],task['features'],task['endpoints'])!=(meta['nodes'],len(meta['features']),meta['node_order'],meta['features'],meta['endpoints']):raise ValueError('task data schema')
    approved_config_sha=config_sha if c['scope'] in (V10_SCOPE,V11_SCOPE,V12_SCOPE,V13_SCOPE,V14_SCOPE,V15_SCOPE,V16_SCOPE,V17_SCOPE,V18_SCOPE,V19_SCOPE,BATCH_SCOPE,dual.SCOPE,cand.SCOPE) else sha(config)
    if a['config_sha256']!=approved_config_sha or a['task_ids']!=[t['id'] for t in c['tasks']]:raise PermissionError('config/tasks binding')
    head=git('rev-parse','HEAD')
    if head!=a['commit'] or git('status','--porcelain'):raise PermissionError('clean reviewed worktree required')
    if online:
        tracking=git('rev-parse','@{u}')
        branch=git('branch','--show-current')
        remote=git('ls-remote','origin','refs/heads/'+branch).split()[0]
        if tracking!=a['commit'] or remote!=a['commit']:raise PermissionError('tracking/actual remote mismatch')
    source_root=ROOT.parent/'amd-execution-evidence/m7/M7-v10-spatial-implementation-r1/sources'
    verify_closure(c['source_binding'],execution_seeds(ROOT,source_root,read(ROOT/'ch4/temporal_sources.json')))
    for path,expected in execution_assets(ROOT,source_root,read(ROOT/'ch4/temporal_sources.json')).items():
        if c['source_binding'].get(path)!=expected:raise PermissionError('unbound/changed runtime asset: '+path)
    verify_files(c['source_binding']);verify_files(c['dependency_identity']['source_snapshots'])
    verify_environment(c['environment']);verify_files(a['resource_evidence'])
    if any(task['readiness_blockers'] for task in c['tasks']):raise PermissionError('task-level readiness remains blocked')
    if a['resource_plan']!=c['resource_plan']:raise PermissionError('reviewed waves/device/threads binding')
    if os.environ.get('CUDA_VISIBLE_DEVICES')!=a['resource_plan']['visible_devices']:raise PermissionError('legal GPU binding')
    ordered=[i for wave in a['resource_plan']['waves'] for i in wave]
    if ordered!=a['task_ids']:raise PermissionError('predeclared order/coverage')
    if c['scope'] in (V10_SCOPE,V11_SCOPE,V12_SCOPE,V13_SCOPE,V14_SCOPE,V15_SCOPE,V16_SCOPE,V17_SCOPE,V18_SCOPE,V19_SCOPE,BATCH_SCOPE,dual.SCOPE,cand.SCOPE):
        from .public_review_v10 import initial_review
        if not online:raise PermissionError('v10 initial admission requires online Git')
        tracking_ref=git('rev-parse','--symbolic-full-name','@{u}')
        required_branch = 'M7-candidate-set' if c['scope']==cand.SCOPE else 'M7-charged-dual-protocol' if c['scope']==dual.SCOPE else 'M7-v10-BD-v20-v22' if c['scope']==BATCH_SCOPE else 'M7-v10-BD-v19' if c['scope'] == V19_SCOPE else 'M7-v10-BD-v18' if c['scope'] == V18_SCOPE else 'M7-v10-BD-v17' if c['scope'] == V17_SCOPE else 'M7-v10-BD-v16' if c['scope'] == V16_SCOPE else 'M7-v10-BD-v15' if c['scope'] == V15_SCOPE else 'M7-v10-BD-v14' if c['scope'] == V14_SCOPE else 'M7-v10-BD-v13' if c['scope'] == V13_SCOPE else 'M7-v10-BD-v12' if c['scope'] == V12_SCOPE else 'M7-v10-BD-v11' if c['scope'] == V11_SCOPE else 'M7-v10-BD-v10'
        if branch!=required_branch or tracking_ref!='refs/remotes/origin/'+branch:
            raise PermissionError('v10 code branch or upstream mismatch')
        code=dict(branch=branch,head=head,tracking_ref=tracking_ref,tracking=tracking,origin=remote)
        a=dict(a,_public_receipt=initial_review(c,a,config_sha,auth_sha,code),_config_bytes=config_bytes)
    a=dict(a);a['_device_admission']=verify_gpu_allocation(c['resource_plan'])
    return c,a


def freeze_best(c,folder,destination=None):
    folder=Path(folder);rows=[]
    for task in c['tasks']:
        result=read(folder/task['id']/'train-result.json')
        path=folder/task['id']/'best.pt'
        if result['task_id']!=task['id'] or not result['training_complete'] or result['test_accesses']!=0:raise ValueError('all training must complete before test')
        if sha(path)!=result['best_sha256']:raise ValueError('best checksum')
        rows.append(dict(task_id=task['id'],best_sha256=result['best_sha256'],training_binding=result['binding']))
    write_new(destination or folder/'frozen-best.json',dict(tasks=rows,config_sha256=sha(folder/'config.json')))
    return rows


def claim_test(folder,task_id):
    folder=Path(folder);c=read(folder/'config.json')
    from .bd_spec_v4 import SCOPE as V4_SCOPE
    from .bd_spec_v5 import SCOPE as V5_SCOPE
    from .bd_spec_v6 import SCOPE as V6_SCOPE
    from .bd_spec_v7 import SCOPE as V7_SCOPE
    from .bd_spec_v8 import SCOPE as V8_SCOPE
    from .bd_spec_v9 import SCOPE as V9_SCOPE
    from .bd_spec_v10 import SCOPE as V10_SCOPE
    path=folder/'frozen-best.json';extra={}
    if c.get('scope') in (V4_SCOPE,V5_SCOPE,V6_SCOPE,V7_SCOPE,V8_SCOPE,V9_SCOPE,V10_SCOPE,V11_SCOPE,V12_SCOPE,V13_SCOPE,V14_SCOPE,V15_SCOPE,V16_SCOPE,V17_SCOPE,V18_SCOPE,V19_SCOPE,BATCH_SCOPE,dual.SCOPE,cand.SCOPE):
        from .grouped_execution import freeze_path
        path=freeze_path(c,folder,task_id);extra['freeze_path']=str(path.relative_to(folder))
    if c.get('scope')==dual.SCOPE:
        extra.update(dataset_variant=dual.VARIANT,mode='full',preparation_sha256=c['preparation']['sha256'])
    if c.get('scope')==cand.SCOPE:
        extra.update(cand.binding(next(t for t in c['tasks'] if t['id']==task_id)))
    frozen=read(path)
    if c.get('scope')==cand.SCOPE:
        g=next(g for g in c['execution_groups'] if task_id in g['task_ids'])
        if [r['task_id'] for r in frozen['tasks']]!=g['task_ids']:
            raise PermissionError('incomplete group freeze')
    if frozen['config_sha256']!=sha(folder/'config.json'):raise PermissionError('frozen config changed')
    row=next(r for r in frozen['tasks'] if r['task_id']==task_id)
    # Existing claim is ambiguous/in progress/completed: never evaluate again.
    write_new(folder/'claims'/(task_id+'.json'),dict(task_id=task_id,freeze_sha256=sha(path),created=time.time(),**extra))
    return row


def prepare_final_domain(task,folder):
    destination=Path(folder)/'test-data'/task['domain']
    if task['domain'] in (cand.ST,cand.MP):
        from .candidate_data import tail
        return tail(task,Path(folder),destination)
    if task.get('dataset_variant')==dual.VARIANT:
        return dual.evaluation_data(task,Path(folder))
    from .prepare_data import urban,charged,pems,EVIDENCE
    if destination.exists():
        if not (destination/'complete.json').exists():raise RuntimeError('incomplete test data preparation; preserve and review')
        verify_files(read(destination/'complete.json')['files']);return destination
    if task['domain']=='UrbanEV':meta=urban(destination,_final=True)
    elif task['domain'].startswith('PEMS'):meta=pems(destination,task['domain'],_final=True)
    else:meta=charged(destination,task['domain'],EVIDENCE/'data/CHARGED-Hourly-r2.zip',_final=True)
    before=read(Path(task['data_path'])/'metadata.json')
    for key in ['node_order','features','endpoints']:
        if meta[key]!=before[key]:raise ValueError('test data identity differs from frozen training')
    for name in ('geo.npy','sem.npy','target_scale.npy'):
        if sha(destination/name)!=before['files'][name]:raise ValueError('train-fitted graph/scaler changed')
    write_new(destination/'complete.json',dict(files={str(p):sha(p) for p in destination.iterdir() if p.is_file()}))
    return destination


def worker(folder,name,phase,anchor=None):
    try:return _worker(folder,name,phase,anchor)
    except BaseException as error:
        try:lifecycle.record_exception(folder,name,phase,error)
        except BaseException as accounting_error:
            print('worker exception recording failed: '+repr(accounting_error),file=sys.stderr,flush=True)
        raise


def _worker(folder,name,phase,anchor=None):
    folder=Path(folder);runtime=read(folder/'runtime.json');owner=read(folder/'owner.json');c=read(folder/'config.json')
    if owner['pid']!=os.getppid() or proc_start(owner['pid'])!=owner['start']:raise PermissionError('owned live parent')
    if owner['runtime_sha256']!=sha(folder/'runtime.json') or runtime['config_sha256']!=sha(folder/'config.json'):raise PermissionError('runtime changed')
    from .bd_spec_v10 import SCOPE as V10_SCOPE
    extra={}
    if anchor is not None or c['scope'] in (V10_SCOPE,V11_SCOPE,V12_SCOPE,V13_SCOPE,V14_SCOPE,V15_SCOPE,V16_SCOPE,V17_SCOPE,V18_SCOPE,V19_SCOPE,BATCH_SCOPE,dual.SCOPE,cand.SCOPE):
        from .public_review_v10 import verify_process
        credential=verify_process(folder,c,anchor,os.getppid())
        extra['initial_admission_sha256']=anchor
    else:
        verify_files(c['source_binding'])
    task=next(t for t in c['tasks'] if t['id']==name);out=folder/name
    def stop():
        if (folder/'STOP').exists():raise InterruptedError('owned STOP')
    stop()
    if phase not in ('train','test'):raise ValueError('unknown worker phase')
    if c['scope']==dual.SCOPE:
        pin=credential['preparation']['sha256']
        task=dual.resolve(task,c,pin)
        extra.update(preparation_sha256=pin,dataset_variant=dual.VARIANT,mode='full')
    if c['scope']==cand.SCOPE:
        extra.update(cand.verify_task(task,c,credential))
    thread_identity=configure_threads(task,c['resource_plan'])
    if phase=='train':
        out.mkdir(exist_ok=False)
        binding=(dict(task_id=name,config_sha256=credential['config_sha256'],commit=credential['commit'])
                 if anchor else dict(task_id=name,config_sha256=sha(folder/'config.json'),commit=runtime['commit']))
        if c['scope']==dual.SCOPE:
            binding.update(preparation_sha256=pin,dataset_variant=dual.VARIANT,mode='full')
        if c['scope']==cand.SCOPE:
            binding.update(cand.binding(task))
        final=None
    else:
        binding=claim_test(folder,name);final=prepare_final_domain(task,folder)
    write_new(out/(phase+'-thread-identity.json'),dict(task_id=name,phase=phase,**thread_identity))
    from .worker import run
    result=run(task,out,phase,stop,binding,test_folder=final)
    write_new(folder/'receipts'/(name+'-'+phase+'.json'),dict(**extra,phase=phase,task_id=name,result=result,
              files={str(p.relative_to(folder)):sha(p) for p in out.rglob('*') if p.is_file()}))


def supervise(config,auth,folder,expected=None):
    from .bd_spec_v10 import SCOPE as V10_SCOPE
    from .public_review_v10 import check_paths, write_credential
    folder=Path(folder)
    c,a=admission(config,auth,folder=folder,expected=expected)
    anchor=None
    if c['scope'] in (V10_SCOPE,V11_SCOPE,V12_SCOPE,V13_SCOPE,V14_SCOPE,V15_SCOPE,V16_SCOPE,V17_SCOPE,V18_SCOPE,V19_SCOPE,BATCH_SCOPE,dual.SCOPE,cand.SCOPE):
        check_paths(config,auth,folder,a)
        if expected is None:
            raise PermissionError('v10 launch input hashes required')
    if not folder.resolve().is_relative_to(ROOT.parent/'amd-execution-evidence/m7'):raise PermissionError('M7 evidence scope')
    with open(a['resource_plan']['global_lock'],'a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        folder.mkdir(parents=True,exist_ok=False)
        extra={}
        from .bd_spec_v10 import SCOPE as V10_SCOPE
        if c['scope'] in (V10_SCOPE,V11_SCOPE,V12_SCOPE,V13_SCOPE,V14_SCOPE,V15_SCOPE,V16_SCOPE,V17_SCOPE,V18_SCOPE,V19_SCOPE,BATCH_SCOPE,dual.SCOPE,cand.SCOPE):
            receipt=a['_public_receipt']
            with (folder/'config.json').open('xb') as stream:
                stream.write(a['_config_bytes']);stream.flush();os.fsync(stream.fileno())
            if ((sha(config),sha(auth))!=expected or sha(folder/'config.json')!=receipt['config_sha256']
                    or expected!=(receipt['config_sha256'],receipt['auth_sha256'])):
                raise PermissionError('v10 input drift before credential publication')
            if c['scope']==cand.SCOPE:
                receipt['new_data']=c['new_data']
            if c['scope'] in (dual.SCOPE,cand.SCOPE):
                receipt['preparation']=c['preparation']
            anchor=write_credential(folder,receipt)
            extra['initial_admission_sha256']=anchor
        else:
            write_new(folder/'config.json',c)
        write_new(folder/'runtime.json',dict(**extra,scope=c['scope'],commit=a['commit'],config_sha256=receipt['config_sha256'] if anchor else sha(folder/'config.json'),
                   auth_path=str(Path(auth).resolve()),auth_sha256=receipt['auth_sha256'] if anchor else sha(auth),session=os.environ.get('TMUX'),environment=c['environment'],device_admission=a.get('_device_admission')))
        runtime_pin=sha(folder/'runtime.json')
        write_new(folder/'owner.json',dict(**extra,pid=os.getpid(),start=proc_start(os.getpid()),runtime_sha256=runtime_pin))
        for name in ('logs','claims','receipts'):(folder/name).mkdir()
        children=[];launched=[];failure_receipts=[];finalization_errors=[];signals=[]
        supervisor_started_at=lifecycle.stamp();supervisor_start=time.monotonic()
        previous_handlers={}
        def on_signal(number,frame):signals.append(dict(signal=number,monotonic=time.monotonic()))
        for number in (signal.SIGTERM,signal.SIGINT):
            previous_handlers[number]=signal.signal(number,on_signal)
        def check_stop():
            if signals:raise InterruptedError('supervisor termination signal '+str(signals[-1]['signal']))
            if (folder/'STOP').exists():raise InterruptedError('user/worker STOP')
        def finalize(entry):
            if entry.get('finalized'):return
            child=entry['child']
            if child.poll() is None:return
            entry['finalized']=True
            try:reference=lifecycle.finish(folder,entry['record'],child.returncode)
            except BaseException as error:
                finalization_errors.append(dict(task=entry['record']['task_id'],phase=entry['record']['phase'],error_type=type(error).__name__,error=str(error)))
                raise
            entry['failure_receipt']=reference
            if reference:failure_receipts.append(reference)
        try:
            from .bd_spec_v4 import SCOPE as V4_SCOPE
            from .bd_spec_v5 import SCOPE as V5_SCOPE
            from .bd_spec_v6 import SCOPE as V6_SCOPE
            from .bd_spec_v7 import SCOPE as V7_SCOPE
            from .bd_spec_v8 import SCOPE as V8_SCOPE
            from .bd_spec_v9 import SCOPE as V9_SCOPE
            from .bd_spec_v10 import SCOPE as V10_SCOPE
            if c['scope'] in (V4_SCOPE,V5_SCOPE,V6_SCOPE,V7_SCOPE,V8_SCOPE,V9_SCOPE,V10_SCOPE,V11_SCOPE,V12_SCOPE,V13_SCOPE,V14_SCOPE,V15_SCOPE,V16_SCOPE,V17_SCOPE,V18_SCOPE,V19_SCOPE,BATCH_SCOPE,dual.SCOPE,cand.SCOPE):
                from .grouped_execution import stages
                execution=stages(c,folder,freeze_best)
            else:
                def batch_stages():
                    yield 'train',a['resource_plan']['waves']
                    freeze_best(c,folder)
                    yield 'test',[[t['id']] for t in c['tasks']]
                execution=batch_stages()
            child_env=worker_environment(os.environ)
            if c['scope'] in (dual.SCOPE,cand.SCOPE):
                from .public_review_v10 import verify_process
                verify_process(folder,c,anchor,os.getpid(),runtime_pin=runtime_pin)
                (cand if c['scope']==cand.SCOPE else dual).verify_assets(c)
                check_stop()
            counters={'train':0,'test':0}
            for phase,waves in execution:
                for wave in waves:
                    wave_no=counters[phase];counters[phase]+=1
                    check_stop()
                    children=[]
                    wave_entries=[]
                    for name in wave:
                        check_stop()
                        log=(folder/'logs'/(name+'-'+phase+'.log')).open('x')
                        record=lifecycle.begin(folder,name,phase)
                        try:child=subprocess.Popen([sys.executable,'-B','-m','ch4.queue','worker','--folder',str(folder),'--task',name,'--phase',phase]+(['--anchor',anchor] if anchor else []),cwd=ROOT,stdout=log,stderr=subprocess.STDOUT,start_new_session=True,env=child_env)
                        finally:log.close()
                        children.append(child);entry=dict(child=child,record=record);launched.append(entry);wave_entries.append(entry)
                        lifecycle.attach(folder,record,child)
                    write_new(folder/f'{phase}-wave-{wave_no}-children.json',[dict(task=e['record']['task_id'],pid=e['child'].pid,start=e['record']['proc_start']) for e in wave_entries])
                    while True:
                        check_stop()
                        for entry in wave_entries:finalize(entry)
                        if any(e.get('failure_receipt') for e in wave_entries):
                            check_stop()
                            raise RuntimeError('technical failure; later scheduling stopped')
                        check_stop()
                        if all(e.get('finalized') for e in wave_entries):break
                        time.sleep(PROCESS_POLL_SECONDS)
                    if any(e.get('failure_receipt') for e in wave_entries):raise RuntimeError('technical failure; later scheduling stopped')
                    for name in wave:
                        receipt=read(folder/'receipts'/(name+'-'+phase+'.json'))
                        if anchor and receipt.get('initial_admission_sha256')!=anchor:
                            raise PermissionError('worker admission mismatch')
                        verify_files({str(folder/p):h for p,h in receipt['files'].items()})
                    write_new(folder/f'{phase}-wave-{wave_no}-complete.json',dict(tasks=wave))
            from .reporting import seal
            check_stop()
            if c['scope'] in (dual.SCOPE,cand.SCOPE):
                (cand if c['scope']==cand.SCOPE else dual).verify_assets(c)
            if anchor:seal(c,folder,anchor=anchor,runtime_pin=runtime_pin,check_stop=check_stop)
            else:seal(c,folder)
        except BaseException as error:
            failure_traceback=traceback.format_exc()
            cleanup_errors=[];cleanup=None
            try:
                if not (folder/'STOP').exists():write_new(folder/'STOP',dict(reason='supervisor failure',error_type=type(error).__name__,message=str(error),signals=signals))
            except BaseException as stop_error:cleanup_errors.append(dict(stage='STOP',error=repr(stop_error)))
            try:cleanup=bounded_shutdown(launched)
            except BaseException as cleanup_error:cleanup_errors.append(dict(stage='bounded_shutdown',error=repr(cleanup_error)))
            for entry in launched:
                try:
                    if entry['child'].poll() is None:
                        reference=lifecycle.finish(folder,entry['record'],None)
                        entry['finalized']=True
                        if reference:failure_receipts.append(reference)
                    else:finalize(entry)
                except BaseException as accounting_error:cleanup_errors.append(dict(stage='finalize',task=entry['record']['task_id'],error=repr(accounting_error)))
            failure_record=dict(supervisor_started_at=supervisor_started_at,
                      supervisor_ended_at=lifecycle.stamp(),supervisor_elapsed_seconds=time.monotonic()-supervisor_start,
                      failure_type=type(error).__module__+'.'+type(error).__qualname__,failure_message=str(error),
                      traceback=failure_traceback,failure_receipts=failure_receipts,signals=signals,
                      cleanup=cleanup,cleanup_errors=cleanup_errors,finalization_errors=finalization_errors,
                      all_workers_exit_confirmed=all(e['child'].poll() is not None for e in launched))
            try:write_new(folder/'failure.json',failure_record)
            except BaseException as accounting_error:print('supervisor failure recording failed: '+repr(accounting_error),file=sys.stderr,flush=True)
            raise
        finally:
            for number,handler in previous_handlers.items():signal.signal(number,handler)


        if c.get('publish_results'):
            try:
                from .test_results import publish
                publish(folder,Path(c['history']['path']),c['history']['sha256'])
            except Exception:
                print('生产成功、结果汇总未完成。仅重试发布。',file=sys.stderr)
                raise


def owned_stop(folder):
    folder=Path(folder);owner=read(folder/'owner.json')
    if proc_start(owner['pid'])!=owner['start'] or owner['runtime_sha256']!=sha(folder/'runtime.json'):raise PermissionError('STOP owner mismatch')
    if not (folder/'STOP').exists():write_new(folder/'STOP',dict(owner=owner,requested=time.time()))


def main():
    p=argparse.ArgumentParser();p.add_argument('command',choices=['preflight','start','worker','stop','status'])
    for key in ('config','auth','folder','task','phase','config-sha','auth-sha','anchor'):p.add_argument('--'+key)
    a=p.parse_args()
    if a.command=='preflight':admission(a.config,a.auth)
    elif a.command=='start':supervise(a.config,a.auth,a.folder,(a.config_sha,a.auth_sha) if a.config_sha or a.auth_sha else None)
    elif a.command=='worker':worker(a.folder,a.task,a.phase,a.anchor)
    elif a.command=='stop':owned_stop(a.folder)
    else:
        folder=Path(a.folder)
        print(json.dumps(dict(receipts=len(list((folder/'receipts').glob('*.json'))),complete=(folder/'complete.json').exists(),failure=(folder/'failure.json').exists(),stop=(folder/'STOP').exists())))


if __name__=='__main__':main()

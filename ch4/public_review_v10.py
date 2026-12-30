"""Initial public-contract check and local continuation credential for sourcelag-v10."""
import hashlib
import json
import subprocess
from pathlib import Path

from .imports import sha
from .runtime_io import read, proc_start

DOCUMENTS = ('AMD_EV_Thesis_Final_Implementation_Plan_v2.1.md',
             'milestones/M7_ch4_development_and_experiments.md')
PUBLIC_ROOT = Path(__file__).resolve().parents[2] / 'docs'


PACKAGE = PUBLIC_ROOT.parent / 'amd-execution-evidence/m7/M7-BD-sourcelag-v10-admission-repair-r1'


PACKAGE_BATCH = PUBLIC_ROOT.parent / 'amd-execution-evidence/m7/M7-BD-threepaths-v20-v22-implementation-r1'
PACKAGE_V19 = PUBLIC_ROOT.parent / 'amd-execution-evidence/m7/M7-BD-basisview-v19-implementation-r1'
PACKAGE_V18 = PUBLIC_ROOT.parent / 'amd-execution-evidence/m7/M7-BD-routedcenter-v18-implementation-r1'
PACKAGE_V17 = PUBLIC_ROOT.parent / 'amd-execution-evidence/m7/M7-BD-innerpair-v17-implementation-r1'
PACKAGE_V16 = PUBLIC_ROOT.parent / 'amd-execution-evidence/m7/M7-BD-nullread-v16-implementation-r1'
PACKAGE_V15 = PUBLIC_ROOT.parent / 'amd-execution-evidence/m7/M7-BD-messagegate-v15-implementation-r1'
PACKAGE_V14 = PUBLIC_ROOT.parent / 'amd-execution-evidence/m7/M7-BD-hiddenpair-v14-implementation-r1'
PACKAGE_V13 = PUBLIC_ROOT.parent / 'amd-execution-evidence/m7/M7-BD-forecasttransport-v13-implementation-r1'
PACKAGE_V12 = PUBLIC_ROOT.parent / 'amd-execution-evidence/m7/M7-BD-scaleread-v12-implementation-r1'
PACKAGE_V11 = PUBLIC_ROOT.parent / 'amd-execution-evidence/m7/M7-BD-pairscale-v11-implementation-r1'


def package_for(scope):
    from . import charged_dual as dual, candidate_protocol as cand
    if scope==cand.SCOPE:
        return cand.PACKAGE, cand.ATTEMPT
    if scope==dual.SCOPE:
        return dual.PACKAGE, dual.ATTEMPT
    from .bd_spec_v19 import SCOPE as V19_SCOPE
    from .bd_spec_v18 import SCOPE as V18_SCOPE
    from .bd_spec_three import SCOPE as BATCH_SCOPE
    if scope == BATCH_SCOPE:
        return PACKAGE_BATCH, 'run-v20-v22-r1'
    if scope == V19_SCOPE:
        return PACKAGE_V19, 'run-v19-r1'
    if scope == V18_SCOPE:
        return PACKAGE_V18, 'run-v18-r1'
    from .bd_spec_v17 import SCOPE as V17_SCOPE
    if scope == V17_SCOPE:
        return PACKAGE_V17, 'run-v17-r1'
    from .bd_spec_v16 import SCOPE as V16_SCOPE
    if scope == V16_SCOPE:
        return PACKAGE_V16, 'run-v16-r1'
    from .bd_spec_v15 import SCOPE as V15_SCOPE
    if scope == V15_SCOPE:
        return PACKAGE_V15, 'run-v15-r1'
    from .bd_spec_v14 import SCOPE as V14_SCOPE
    if scope == V14_SCOPE:
        return PACKAGE_V14, 'run-v14-r1'
    from .bd_spec_v13 import SCOPE as V13_SCOPE
    if scope == V13_SCOPE:
        return PACKAGE_V13, 'run-v13-r1'
    from .bd_spec_v12 import SCOPE as V12_SCOPE
    if scope == V12_SCOPE:
        return PACKAGE_V12, 'run-v12-r1'
    from .bd_spec_v11 import SCOPE
    return (PACKAGE_V11, 'run-v11-r1') if scope == SCOPE else (PACKAGE, 'run-v10-r1')


def snapshot(path):
    raw = Path(path).read_bytes()
    return json.loads(raw), hashlib.sha256(raw).hexdigest(), raw


def check_paths(config, auth, folder, authorization):
    package, attempt = package_for(authorization.get('scope'))
    run = package / attempt
    paths = ((config, package / 'development-plan.json'), (auth, package / 'AUTH.json'),
             (folder, run))
    if any(Path(p) != expected or Path(p).resolve() != expected for p, expected in paths):
        raise PermissionError('v10 fixed package and sole attempt required')
    if authorization.get('attempt_path') != str(run):
        raise PermissionError('v10 AUTH attempt mismatch')


def initial_review(config, auth, config_sha, auth_sha, code):
    public_root = PUBLIC_ROOT
    def git(*args):
        return subprocess.check_output(['git', '-C', str(public_root), *args], timeout=30)

    review = auth['public_document_review']
    if (not review.get('commit') or set(review['sha256']) != set(DOCUMENTS) or
            git('branch', '--show-current').strip() != b'thesis-docs' or git('status', '--porcelain')):
        raise PermissionError('reviewed public contract and clean thesis-docs required')
    current = git('rev-parse', 'HEAD').decode().strip()
    approved = review['commit']
    if git('rev-parse', '--verify', approved + '^{commit}').decode().strip() != approved:
        raise PermissionError('actual public closure commit required')
    git('merge-base', '--is-ancestor', approved, current)
    approved_bytes = {}
    current_bytes = {}
    for name in DOCUMENTS:
        approved_bytes[name] = hashlib.sha256(git('show', approved + ':' + name)).hexdigest()
        current_bytes[name] = hashlib.sha256(git('show', current + ':' + name)).hexdigest()
    if approved_bytes != review['sha256']:
        raise PermissionError('public closure blob mismatch')
    # Navigation-only changes outside these two documents need no new decision.
    # For changes inside either document, AUTH must identify the exact reviewed
    # successor and explicitly confirm continued applicability to this frozen plan.
    if current_bytes != approved_bytes:
        successor = review.get('compatible_successors', {}).get(current)
        if successor != dict(sha256=current_bytes, config_sha256=config_sha,
                             scope=config['scope'], science_and_scope_unchanged=True):
            raise PermissionError('changed public contract requires scoped compatibility review')
    return dict(scope=config['scope'], task_ids=auth['task_ids'], commit=auth['commit'],
                config_sha256=config_sha, auth_sha256=auth_sha,
                attempt_path=auth['attempt_path'], code=code,
                public_commit=approved, public_sha256=approved_bytes,
                observed_public_commit=current, observed_public_sha256=current_bytes)


def write_credential(folder, receipt):
    from .runtime_io import write_new
    raw = (json.dumps(receipt, ensure_ascii=False, sort_keys=True, indent=2,
                      allow_nan=False) + '\n').encode('utf-8')
    digest = hashlib.sha256(raw).hexdigest()
    path = folder / 'initial-admission.json'
    write_new(path, receipt)
    if sha(path) != digest:
        raise PermissionError('persisted credential differs from approved bytes')
    return digest


def verify_local(folder, config, runtime, expected):
    path = Path(folder) / 'initial-admission.json'
    if not path.is_file():
        raise PermissionError('missing v10 initial admission')
    receipt, digest, _ = snapshot(path)
    if not expected or digest != expected or runtime.get('initial_admission_sha256') != expected:
        raise PermissionError('changed v10 initial admission')
    config_path = package_for(config['scope'])[0] / 'development-plan.json'
    check_paths(config_path, runtime['auth_path'], folder, receipt)
    from . import charged_dual as dual, candidate_protocol as cand
    if config['scope']==cand.SCOPE and receipt.get('new_data')!=config['new_data']:
        raise PermissionError('new domains changed')
    if config['scope'] in (dual.SCOPE,cand.SCOPE) and receipt.get('preparation')!=config['preparation']:
        raise PermissionError('independent preparation binding changed')
    stored, config_sha, _ = snapshot(Path(folder) / 'config.json')
    if (stored != config or config_sha != receipt['config_sha256'] or
            sha(config_path) != config_sha or runtime['config_sha256'] != config_sha or
            receipt['scope'] != config['scope'] or receipt['commit'] != runtime['commit'] or
            receipt['auth_sha256'] != runtime['auth_sha256'] or
            sha(runtime['auth_path']) != receipt['auth_sha256'] or
            receipt['task_ids'] != [t['id'] for t in config['tasks']]):
        raise PermissionError('v10 local admission identity drift')
    return receipt


def verify_process(folder, config, expected, supervisor_pid, *, runtime_pin=None):
    from .queue import git, verify_files
    runtime, runtime_sha, _ = snapshot(folder / 'runtime.json')
    owner = read(folder / 'owner.json')
    if ((runtime_pin is not None and runtime_sha != runtime_pin) or owner['pid'] != supervisor_pid or owner['start'] != proc_start(supervisor_pid) or
            owner['runtime_sha256'] != runtime_sha or owner.get('initial_admission_sha256') != expected):
        raise PermissionError('v10 owner/runtime drift')
    receipt = verify_local(folder, config, runtime, expected)
    if (git('rev-parse', 'HEAD') != receipt['commit'] or git('status', '--porcelain') or
            git('branch', '--show-current') != receipt['code']['branch']):
        raise PermissionError('local v10 code identity changed')
    verify_files(config['source_binding'])
    verify_files(config['dependency_identity']['source_snapshots'])
    if (folder / 'STOP').exists():
        raise InterruptedError('owned STOP')
    return receipt

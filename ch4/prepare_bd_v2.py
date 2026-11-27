"""Prepare only the fixed 12-task revision. Metadata/source reads; no model or arrays."""
import argparse
import copy
from pathlib import Path
from .imports import sha
from .runtime_io import read, write_new
from .bd_spec import REVISION, SCOPE, revision_task, validate_task
from .dependencies import execution_seeds, execution_assets, import_closure
from .protocol import validate_plan
from .resources import V2_AUTH_BOUND_BLOCKERS

ROOT=Path(__file__).resolve().parents[1]
PARENT=ROOT.parent/'CH4-v10-spatial'
EVIDENCE=ROOT.parent/'amd-execution-evidence/m7'


def prepare(folder):
    folder=Path(folder).resolve()
    parent_path=PARENT/'ch4/comparison-plan.json';parent=read(parent_path)
    if sha(parent_path)!='f27aabb571e8324bb3ae1f8f24b7ef40f13e5ca3d7d79bd049c3e373d54b4abf':raise ValueError('parent bytes')
    tasks=[revision_task(t) for t in parent['tasks'] if t['model']=='ch4_v10_pdformer_him_v1']
    for task in tasks:
        p=Path(task['data_path'])/'metadata.json'
        if sha(p)!=task['metadata_sha256']:raise ValueError('metadata bytes')
        validate_task(task,read(p))
    temporal=read(ROOT/'ch4/temporal_sources.json');source_root=EVIDENCE/'M7-v10-spatial-implementation-r1/sources'
    seeds=execution_seeds(ROOT,source_root,temporal);closure=import_closure(seeds);assets=execution_assets(ROOT,source_root,temporal)
    # Retain conservative author/config/cache identities, but rebind local execution to this worktree.
    binding={}
    for p,h in parent['source_binding'].items():
        path=Path(p)
        if path.is_relative_to(PARENT):
            path=ROOT/path.relative_to(PARENT);h=sha(path)
        binding[str(path)]=h
    binding.update(closure['files']);binding.update(assets)
    binding[str(parent_path)]=sha(parent_path)
    resources=copy.deepcopy(parent['resource_plan'])
    resources.update(waves=[[t['id']] for t in tasks],test_task_ids=[t['id'] for t in tasks],
                     selection_decision='q1/T2 reused with fixed histstate-v2 sparse cost assessment; no new GPU measurement')
    assessment=folder/'resource-assessment.json'
    resources['evidence']['v2_difference_assessment']=dict(path=str(assessment),sha256=sha(assessment))
    resource_path=folder/'resources.json';write_new(resource_path,resources)
    for ref in resources['evidence'].values():binding[ref['path']]=ref['sha256']
    binding[str(resource_path)]=sha(resource_path)
    plan=dict(scope=SCOPE,model_revision=REVISION,models=[REVISION],tasks=tasks,
              production_commit='791ab775e808f3ed0c9a93136d26b37774f99fb3',
              development_base_commit='eddb068464b7364a1025a79ef7688b4413d77b05',
              parent_comparison_plan=dict(path=str(parent_path),sha256=sha(parent_path)),
              test_usage='development_feedback_not_blind',baseline_policy='reuse original 17 references and v1; no baseline reruns',
              previous_test_evaluations=216,planned_additional_test_evaluations=12,
              source_binding=binding,dependency_identity=dict(runtime_python=closure,runtime_assets=assets,
                  import_roots=[dict(file=str(p),root=str(r)) for p,r in seeds],source_snapshots=parent['dependency_identity']['source_snapshots']),
              environment=parent['environment'],training_jobs=12,max_run_epochs=900,
              proposed_max_optimizer_updates=370400,formal_test_evaluations=12,
              resource_admission_policy=parent['resource_admission_policy'],resource_frozen=True,
              resource_plan=resources,resource_selection_reference=dict(path=str(resource_path),sha256=sha(resource_path)),
              execution_authorized=False,preparation_blockers=V2_AUTH_BOUND_BLOCKERS,
              budget_note='12 revision tasks only; 900 run-epochs / 370400 updates; no formal wall-clock cap')
    validate_plan(plan)
    write_new(folder/'development-plan.json',plan)
    return plan


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--folder',required=True)
    args=parser.parse_args();plan=prepare(args.folder)
    print(dict(tasks=len(plan['tasks']),bindings=len(plan['source_binding']),epochs=plan['max_run_epochs'],updates=plan['proposed_max_optimizer_updates']))

"""Prepare the exact approved v3 twelve tasks; metadata/source only, no arrays/models."""
import argparse
import copy
from pathlib import Path
from .imports import sha
from .runtime_io import read, write_new
from .bd_spec_v3 import REVISION, SCOPE, PARENT_SHA, BASE_COMMIT, V2_PRODUCER, revision_task, validate_task
from .dependencies import execution_seeds, execution_assets, import_closure
from .protocol import validate_plan
from .resources import V3_AUTH_BOUND_BLOCKERS

ROOT=Path(__file__).resolve().parents[1]
PARENT_ROOT=ROOT.parent/'CH4-v10-BD-v2'
EVIDENCE=ROOT.parent/'amd-execution-evidence/m7'
PARENT_PLAN=EVIDENCE/'M7-BD-histstate-v2-implementation-r1/development-plan.json'


def prepare(folder):
    folder=Path(folder).resolve()
    if sha(PARENT_PLAN)!=PARENT_SHA:raise ValueError('frozen v2 plan bytes')
    parent=read(PARENT_PLAN);tasks=[revision_task(t) for t in parent['tasks']]
    for task in tasks:
        metadata=Path(task['data_path'])/'metadata.json'
        if sha(metadata)!=task['metadata_sha256']:raise ValueError('metadata bytes')
        validate_task(task,read(metadata))
    temporal=read(ROOT/'ch4/temporal_sources.json');source_root=EVIDENCE/'M7-v10-spatial-implementation-r1/sources'
    seeds=execution_seeds(ROOT,source_root,temporal);closure=import_closure(seeds);assets=execution_assets(ROOT,source_root,temporal)
    binding={}
    for p,h in parent['source_binding'].items():
        path=Path(p)
        if path.is_relative_to(PARENT_ROOT):
            path=ROOT/path.relative_to(PARENT_ROOT);h=sha(path)
        binding[str(path)]=h
    binding.update(closure['files']);binding.update(assets)
    binding[str(PARENT_PLAN)]=PARENT_SHA
    resources=copy.deepcopy(parent['resource_plan'])
    resources.update(waves=[[t['id']] for t in tasks],test_task_ids=[t['id'] for t in tasks],
        selection_decision='q1/T2 reused from successful v2 with msgcond-v3 difference assessment; no new GPU measurement')
    assessment=folder/'resource-assessment.json'
    resources['evidence']['v3_difference_assessment']=dict(path=str(assessment),sha256=sha(assessment))
    resource_path=folder/'resources.json';write_new(resource_path,resources)
    for ref in resources['evidence'].values():binding[ref['path']]=ref['sha256']
    binding[str(resource_path)]=sha(resource_path)
    plan=copy.deepcopy(parent)
    plan.update(scope=SCOPE,model_revision=REVISION,models=[REVISION],tasks=tasks,
        development_base_commit=BASE_COMMIT,v2_producer_commit=V2_PRODUCER,
        parent_development_plan=dict(path=str(PARENT_PLAN),sha256=PARENT_SHA),
        baseline_policy='reuse original 17 references, v1 and v2; no baseline reruns',
        previous_test_evaluations=228,planned_additional_test_evaluations=12,
        source_binding=binding,dependency_identity=dict(runtime_python=closure,runtime_assets=assets,
            import_roots=[dict(file=str(p),root=str(r)) for p,r in seeds],source_snapshots=parent['dependency_identity']['source_snapshots']),
        resource_plan=resources,resource_selection_reference=dict(path=str(resource_path),sha256=sha(resource_path)),
        execution_authorized=False,preparation_blockers=V3_AUTH_BOUND_BLOCKERS,
        budget_note='12 fresh v3 tasks only; 900 run-epochs / 370400 updates; no formal wall-clock cap; planned cumulative tests240 only after completion')
    validate_plan(plan);write_new(folder/'development-plan.json',plan)
    return plan


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--folder',required=True)
    args=parser.parse_args();p=prepare(args.folder)
    print(dict(tasks=len(p['tasks']),bindings=len(p['source_binding']),epochs=p['max_run_epochs'],updates=p['proposed_max_optimizer_updates']))

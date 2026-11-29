"""Prepare only the approved 32 tasks, reading metadata and source identities."""
import argparse
import copy
from pathlib import Path
from .imports import sha
from .runtime_io import read,write_new
from .bd_spec_v4 import REVISION,SCOPE,MODELS,PARENT_SHA,V1_PLAN_SHA,BASE_COMMIT,expected_tasks,groups_for,validate_task
from .dependencies import execution_seeds,execution_assets,import_closure
from .protocol import validate_plan
from .resources import V4_AUTH_BOUND_BLOCKERS
ROOT=Path(__file__).resolve().parents[1]
EVIDENCE=ROOT.parent/'amd-execution-evidence/m7'
PARENT_ROOT=ROOT.parent/'CH4-v10-BD-v3'
PARENT_PLAN=EVIDENCE/'M7-BD-msgcond-v3-implementation-r1/development-plan.json'
V1_PLAN=ROOT.parent/'CH4-v10-spatial/ch4/comparison-plan.json'


def prepare(folder):
    folder=Path(folder).resolve()
    if sha(PARENT_PLAN)!=PARENT_SHA or sha(V1_PLAN)!=V1_PLAN_SHA:raise ValueError('frozen parent plan bytes')
    parent=read(PARENT_PLAN);tasks=expected_tasks(parent,read(V1_PLAN))
    for task in tasks:
        meta=Path(task['data_path'])/'metadata.json'
        if sha(meta)!=task['metadata_sha256']:raise ValueError('metadata bytes')
        validate_task(task,read(meta))
    temporal=read(ROOT/'ch4/temporal_sources.json');source_root=EVIDENCE/'M7-v10-spatial-implementation-r1/sources'
    seeds=execution_seeds(ROOT,source_root,temporal);closure=import_closure(seeds);assets=execution_assets(ROOT,source_root,temporal)
    binding={}
    for p,h in parent['source_binding'].items():
        path=Path(p)
        if path.is_relative_to(PARENT_ROOT):path=ROOT/path.relative_to(PARENT_ROOT);h=sha(path)
        binding[str(path)]=h
    binding.update(closure['files']);binding.update(assets)
    binding[str(PARENT_PLAN)]=PARENT_SHA;binding[str(V1_PLAN)]=V1_PLAN_SHA
    resources=copy.deepcopy(parent['resource_plan'])
    resources.update(waves=[[t['id']] for t in tasks],test_task_ids=[t['id'] for t in tasks],
        selection_decision='q1/T2 reused; forecastcond-v4 contracted response and original-v1 ablation difference assessment; no new GPU measurement')
    assessment=folder/'resource-assessment.json'
    resources['evidence']['v4_difference_assessment']=dict(path=str(assessment),sha256=sha(assessment))
    resource_path=folder/'resources.json';write_new(resource_path,resources)
    for ref in resources['evidence'].values():binding[ref['path']]=ref['sha256']
    binding[str(resource_path)]=sha(resource_path)
    reused=folder/'reused-results.json';binding[str(reused)]=sha(reused)
    plan=copy.deepcopy(parent)
    plan.update(scope=SCOPE,model_revision=REVISION,models=list(MODELS),tasks=tasks,
        development_base_commit=BASE_COMMIT,parent_development_plan=dict(path=str(PARENT_PLAN),sha256=PARENT_SHA),
        parent_comparison_plan=dict(path=str(V1_PLAN),sha256=V1_PLAN_SHA),
        baseline_policy='reuse M7 original 17 references and full v1; only the approved four ablation blocks are fresh',
        reused_results=dict(path=str(reused),sha256=sha(reused)),
        previous_test_evaluations=240,planned_additional_test_evaluations=32,
        training_jobs=32,formal_test_evaluations=32,max_run_epochs=2500,proposed_max_optimizer_updates=992400,
        execution_groups=groups_for(tasks),test_schedule='per_data_group_train_freeze_test',
        source_binding=binding,dependency_identity=dict(runtime_python=closure,runtime_assets=assets,
            import_roots=[dict(file=str(p),root=str(r)) for p,r in seeds],source_snapshots=parent['dependency_identity']['source_snapshots']),
        resource_plan=resources,resource_selection_reference=dict(path=str(resource_path),sha256=sha(resource_path)),
        execution_authorized=False,preparation_blockers=V4_AUTH_BOUND_BLOCKERS,
        budget_note='32 fresh tasks; 2500 run-epochs / 992400 updates; no wall-clock cap; cumulative272 only after32 actual tests')
    validate_plan(plan);write_new(folder/'development-plan.json',plan)
    return plan


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--folder',required=True);args=p.parse_args();result=prepare(args.folder)
    print(dict(tasks=len(result['tasks']),bindings=len(result['source_binding']),epochs=result['max_run_epochs'],updates=result['proposed_max_optimizer_updates']))

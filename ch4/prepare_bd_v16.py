"""Prepare the fixed 18 fresh tasks; historical references never become fresh receipt/claim."""
import argparse,copy
from pathlib import Path
from .imports import sha
from .runtime_io import read,write_new
from .bd_spec_v16 import REVISION,SCOPE,MODELS,PARENT_SHA,BASE_COMMIT,POSTRUN,expected_tasks,groups_for,validate_task
from .dependencies import execution_seeds,execution_assets,import_closure
from .protocol import validate_plan
from .resources import V16_AUTH_BOUND_BLOCKERS
ROOT=Path(__file__).resolve().parents[1]
EVIDENCE=ROOT.parent/'amd-execution-evidence/m7'
PARENT_ROOT=ROOT.parent/'CH4-v10-BD-v15'
PARENT_PLAN=EVIDENCE/'M7-BD-messagegate-v15-implementation-r1/development-plan.json'


def prepare(folder):
    folder=Path(folder).resolve()
    if sha(PARENT_PLAN)!=PARENT_SHA:raise ValueError('frozen v15 parent')
    parent=read(PARENT_PLAN);tasks=expected_tasks(parent)
    for task in tasks:
        meta=Path(task['data_path'])/'metadata.json'
        if sha(meta)!=task['metadata_sha256']:raise ValueError('metadata bytes')
        validate_task(task,read(meta))
    temporal=read(ROOT/'ch4/temporal_sources.json');source_root=EVIDENCE/'M7-v10-spatial-implementation-r1/sources'
    seeds=execution_seeds(ROOT,source_root,temporal);closure=import_closure(seeds);assets=execution_assets(ROOT,source_root,temporal)
    binding={}
    for p,h in parent['source_binding'].items():
        path=Path(p)
        if path.name=='reused-results.json' or any(part.startswith('run-v') for part in path.parts):
            continue  # historical cache receipts are not execution inputs
        if path.is_relative_to(PARENT_ROOT):path=ROOT/path.relative_to(PARENT_ROOT);h=sha(path)
        binding[str(path)]=h
    entry = ROOT/'ch4/prepare_bd_v16.py'
    binding[str(entry)] = sha(entry)
    binding.update(closure['files']);binding.update(assets);binding[str(PARENT_PLAN)]=PARENT_SHA
    resources=copy.deepcopy(parent['resource_plan'])
    resources.update(waves=[[t['id']] for t in tasks],test_task_ids=[t['id'] for t in tasks],
        selection_decision='q1/T2 reused; v16 null readout vs v11/v14/v15 difference assessment; no new GPU measurement')
    assessment=folder/'resource-assessment.json';resources['evidence']['v16_difference_assessment']=dict(path=str(assessment),sha256=sha(assessment))
    resource_path=folder/'resources.json';write_new(resource_path,resources)
    for ref in resources['evidence'].values():binding[ref['path']]=ref['sha256']
    binding[str(resource_path)]=sha(resource_path)
    plan=copy.deepcopy(parent)
    cache = folder/'reused-results.json'
    refs = read(cache)['text_sources']
    for path, digest in refs.items():
        if path in binding and binding[path] != digest:
            raise ValueError('conflicting cache binding')
        binding[path] = digest
    binding[str(cache)] = sha(cache)
    plan['reused_results'] = dict(path=str(cache), sha256=sha(cache))
    plan.update(postrun_analysis=copy.deepcopy(POSTRUN),scope=SCOPE,model_revision=REVISION,models=list(MODELS),tasks=tasks,
        development_base_commit=BASE_COMMIT,parent_development_plan=dict(path=str(PARENT_PLAN),sha256=PARENT_SHA),
        baseline_policy='reuse existing M7 17 references and historical versions; 10 cached controls; zero new reference cost/test',
        previous_test_evaluations=509,planned_additional_test_evaluations=18,
        training_jobs=18,formal_test_evaluations=18,max_run_epochs=1500,proposed_max_optimizer_updates=659700,
        execution_groups=groups_for(tasks),test_schedule='per_data_group_train_freeze_test',
        source_binding=binding,dependency_identity=dict(runtime_python=closure,runtime_assets=assets,
            import_roots=[dict(file=str(p),root=str(r)) for p,r in seeds],source_snapshots=parent['dependency_identity']['source_snapshots']),
        resource_plan=resources,resource_selection_reference=dict(path=str(resource_path),sha256=sha(resource_path)),
        execution_authorized=False,preparation_blockers=V16_AUTH_BOUND_BLOCKERS,
        budget_note='18 fresh tasks;1500 run-epochs/659700 updates;historical references zero new evaluations/cost;509 previous,527 only after18 actual tests;no wall-clock cap')
    validate_plan(plan);write_new(folder/'development-plan.json',plan);return plan


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--folder',required=True);args=p.parse_args();plan=prepare(args.folder)
    print(dict(tasks=len(plan['tasks']),bindings=len(plan['source_binding']),epochs=plan['max_run_epochs'],updates=plan['proposed_max_optimizer_updates']))

"""Exact msgcond-v3 identity and transformation from the frozen v2 plan."""
import copy
from . import bd_spec as v2

REVISION='ch4_v10_bd_msgcond_v3'
SCOPE='m7-bd-msgcond-v3-12-v1'
ORDER=v2.ORDER
PARENT_SHA='54ef0cd7299c4c65ce566e61e8bd018533f67e52adb18ab950d488f7614de83d'
BASE_COMMIT='98644673ce3b222e82982a9b8a2c2c0765f718dd'
V2_PRODUCER='01e6abb04fc937b165298650b9f7d612842b0845'


def spatial_spec(domain,features):
    spec=v2.spatial_spec(domain,features)
    spec.update(revision=REVISION,message_conditioning=dict(
        location='after_condition_0_before_GELU',input='own_branch_aggregated_message',
        projection_shape=[32,64],bias=False,initialization='zeros_after_all_v2_initialization',
        branches=['geo','sem'],additional_parameters=4096,detach=False,
        formula='condition[0]([z;e;c]) + F.linear(m,Wm)',optimizer='same_uniform_task_optimizer'))
    return spec


def validate_task(task,metadata=None):
    if task['model']!=REVISION or task.get('model_revision')!=REVISION:
        raise ValueError('v3 revision identity')
    if task['structure']['space']!=spatial_spec(task['domain'],task['features']):
        raise ValueError('v3 fixed message-conditioned specification')
    parent=copy.deepcopy(task)
    parent.update(model=v2.REVISION,model_revision=v2.REVISION)
    parent['structure']['space']=v2.spatial_spec(task['domain'],task['features'])
    v2.validate_task(parent,metadata)
    return True


def revision_task(original):
    v2.validate_task(original)
    task=copy.deepcopy(original)
    task.update(id=f"{task['domain']}-H{task['H']}-{REVISION}-s2024",model=REVISION,model_revision=REVISION)
    task['structure']['space']=spatial_spec(task['domain'],task['features'])
    return task


def validate_parent_tasks(plan):
    from .imports import sha
    from .runtime_io import read
    ref=plan['parent_development_plan']
    if ref['sha256']!=PARENT_SHA or sha(ref['path'])!=PARENT_SHA:
        raise ValueError('frozen v2 plan identity')
    parent=read(ref['path'])
    if parent['scope']!=v2.SCOPE or parent['model_revision']!=v2.REVISION:
        raise ValueError('v2 parent scope')
    if plan['tasks']!=[revision_task(t) for t in parent['tasks']]:
        raise ValueError('v3 task science/order differs from frozen v2 transformation')
    if plan.get('development_base_commit')!=BASE_COMMIT or plan.get('v2_producer_commit')!=V2_PRODUCER:
        raise ValueError('v3 development base / historical producer identity')
    if plan.get('production_commit')!=parent['production_commit']:
        raise ValueError('original v1 producer identity')

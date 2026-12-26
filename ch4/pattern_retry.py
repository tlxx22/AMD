"""Bounded first-empty retry for projected CHARGED pattern preparation only."""
import time
import numpy as np
from .imports import sha
from .pattern_candidates import candidate_indices, build_candidates
from .pattern_initialization import select_initial_centers, array_sha, library_identity
from .kshape_rollback import RollbackKShape, EmptyClusterError
from .native_graphs import validate_pattern_fit
from .runtime_io import read, write_new

RULE = 'first-update-empty-original-ordinals-1-to-10-v1'


def retryable(record):
    return (record['stop_reason']=='first_update_empty_no_legal_update'
            and record['legal_updates_completed']==0 and record['attempted_updates']==1
            and record['triggered'] and record['empty_clusters']
            and record['before']==record['restored'])


def prior_spo(base, candidates, reference):
    prior=base/'patterns'
    policy=prior/'kshape-policy.json'
    if (base.name!='SPO' or sha(policy)!='4909fab27bdc35048469f26d2ce0880d3d2a5fb613acb420c354ee42cb2c2199'
        or reference['sha256']!='8f3387596fad379c66a6b3bcc751eb9ba3be600b108f0e1c52f0eb7ee02386ed'):
        raise ValueError('not the reviewed SPO failure')
    attempts=read(policy)['attempts']
    previous=read(prior/'initialization-identity.json')
    details=previous['initialization']
    centers=candidates[details['selected_indices']].astype(np.float64)
    if (len(attempts)!=10 or not all(map(retryable,attempts))
        or previous['candidate_identity']!=reference or not details['witness']['initial_nonempty']
        or details['library']!=library_identity() or array_sha(centers)!=details['centers_array_sha256']
        or array_sha(centers)!='0d349214978ab70ca9f48daac4fb331eb87841b0da3d2066e4bf716cb8295f95'
        or not np.array_equal(centers,np.load(prior/'initial_centers.npy',allow_pickle=False))):
        raise ValueError('SPO initial identity')
    return centers,details


def center_set(centers):
    return frozenset(tuple(row) for row in centers[:,:,0])


class BoundedKShape(RollbackKShape):
    def fit(self, X, y=None):
        try:
            return super().fit(X,y)
        except BaseException:
            # tslearn stores the input before it has accepted any update.
            self._X_fit=None
            raise

    def schedule(self, candidates, initial, emit, reused=False):
        self.pool=candidates
        self.original=initial
        self.first_points=initial['selected_indices'][:10]
        self.emit=emit
        self.seen=set()
        self.cursor=int(reused)
        if reused:
            self.seen.add(center_set(self.init))
            emit(dict(slot=1,first=self.first_points[0],initialization=initial,
                      outcome='reused_spo_failure',historical_attempts=10,seconds=0))

    def _fit_one_init(self, X, rs):
        while self.cursor<len(self.first_points):
            start=time.monotonic()
            first=self.first_points[self.cursor]
            self.cursor+=1
            event=dict(slot=self.cursor,first=first)
            try:
                if self.cursor==1:
                    centers,details=self.init,self.original
                else:
                    centers,details=select_initial_centers(self.pool,first=first)
            except ValueError as exc:
                if str(exc) not in ('shape-equivalent or ambiguous initial centers',
                                    'fewer than 16 separable native-SBD shapes'):
                    raise
                self.emit(dict(event,outcome='ineligible',reason=str(exc),seconds=time.monotonic()-start))
                continue
            except EmptyClusterError as exc:
                raise ValueError('invalid initial witness') from exc
            event.update(initialization=details)
            key=center_set(centers)
            if key in self.seen:
                self.emit(dict(event,outcome='duplicate',seconds=time.monotonic()-start))
                continue
            self.seen.add(key)
            self.init=centers.copy()
            self.chosen=dict(details,retry_rule=RULE,slot=self.cursor,first_points=self.first_points)
            try:
                super()._fit_one_init(X,rs)
            except EmptyClusterError as exc:
                record=self.policy_attempts_[-1]
                if not retryable(record):
                    raise ValueError('empty outside allowed first update') from exc
                self.emit(dict(event,outcome='first_update_empty',record=record,seconds=time.monotonic()-start))
                if self.cursor==len(self.first_points):
                    raise ValueError('fixed initialization list exhausted') from exc
                raise  # tslearn's single outer loop advances to the next distinct set
            except Exception as exc:
                self.emit(dict(event,outcome='fatal',reason=repr(exc),record=self.policy_attempts_[-1],
                               seconds=time.monotonic()-start))
                raise
            self.emit(dict(event,outcome='legal_update',record=self.policy_attempts_[-1],
                           counts=np.bincount(self.labels_,minlength=16).tolist(),seconds=time.monotonic()-start))
            return self
        raise ValueError('fixed initialization list exhausted')


def fit_bounded(y,legal,periods,*,destination,candidate_reference,initialization_stage,policy_stage):
    candidates=build_candidates(y,candidate_indices(legal,14*periods))
    start=time.monotonic()
    reuse=destination.parent.name=='SPO'
    centers,initial=(prior_spo(destination.parent,candidates,candidate_reference) if reuse
                     else select_initial_centers(candidates))
    model=BoundedKShape(n_clusters=16,max_iter=5,random_state=2024,n_init=1,tol=1e-6,init=centers)
    def emit(event):
        event.update(rule=RULE,elapsed_from_selection=time.monotonic()-start)
        write_new(destination/('selection-%02d.json'%event['slot']),event)
        print(destination.parent.name,event['slot'],event['outcome'],event['seconds'],flush=True)
    model.schedule(candidates,initial,emit,reuse)
    try:
        model.fit(candidates)
        result=validate_pattern_fit(model)
        if result['parameters']['init_array_sha256']!=model.chosen['centers_array_sha256']:
            raise ValueError('winning initialization identity')
        initialization_stage(model.init,model.chosen)
    finally:
        policy_stage(model.rollback_record())
    result.update(initialization_rule=RULE,selected_slot=model.cursor)
    return model.cluster_centers_,result

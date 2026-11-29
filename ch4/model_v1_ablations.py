"""Two explicitly named v1 ablations, preserving the v1 constructor/RNG/state/head."""
from .model import Chapter4Model


class Chapter4V1Ablation(Chapter4Model):
    def __init__(self,channels,pred_len,nodes,target_idx=0,seed=2024,*,ablation):
        if ablation not in ('uniform_relation','static_response'):raise ValueError('v1 ablation identity')
        super().__init__(channels,pred_len,nodes,target_idx,spatial=True,seed=seed)
        for branch in (self.spatial.geo,self.spatial.sem):setattr(branch,ablation,True)

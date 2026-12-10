from .model_v8 import Chapter4CalendarReadModel
from .spatial_v9 import SlotRouteSpatialResponse


class Chapter4SlotRouteModel(Chapter4CalendarReadModel):
    def __init__(self, *args, no_slot_key=False, no_route_time=False, **kwargs):
        self.no_slot_key = no_slot_key
        self.no_route_time = no_route_time
        super().__init__(*args, **kwargs)

    def _make_spatial(self, nodes, seed):
        return SlotRouteSpatialResponse(nodes, self.state_dim, seed,
            slots=288 if self.domain.startswith('PEMS') else 24,
            no_slot_key=self.no_slot_key, no_route_time=self.no_route_time)

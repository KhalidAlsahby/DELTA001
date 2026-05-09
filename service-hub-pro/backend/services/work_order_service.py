from collections import defaultdict
from datetime import datetime
from typing import Dict, List

from backend.models.domain import Segment, WorkOrder, WorkOrderStatus


class WorkOrderService:
    """In-memory service layer, replace with repository implementation in production."""

    def __init__(self) -> None:
        self._work_orders: Dict[int, WorkOrder] = {}
        self._id_counter = 1

    def create_work_order(self, wo_number: str, segment: Segment, customer_name: str, asset_id: int) -> WorkOrder:
        work_order = WorkOrder(
            id=self._id_counter,
            wo_number=wo_number,
            segment=segment,
            status=WorkOrderStatus.triage,
            customer_name=customer_name,
            asset_id=asset_id,
            created_at=datetime.utcnow(),
        )
        self._work_orders[self._id_counter] = work_order
        self._id_counter += 1
        return work_order

    def list_work_orders(self) -> List[WorkOrder]:
        return sorted(self._work_orders.values(), key=lambda wo: wo.id)

    def segment_summary(self) -> Dict[str, int]:
        summary = defaultdict(int)
        for wo in self._work_orders.values():
            summary[wo.segment.value] += 1
        return dict(summary)

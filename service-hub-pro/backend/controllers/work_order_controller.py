from pydantic import BaseModel
from backend.models.domain import Segment
from backend.services.work_order_service import WorkOrderService


class CreateWorkOrderRequest(BaseModel):
    wo_number: str
    segment: Segment
    customer_name: str
    asset_id: int


class WorkOrderController:
    def __init__(self, service: WorkOrderService):
        self.service = service

    def create(self, payload: CreateWorkOrderRequest):
        return self.service.create_work_order(
            wo_number=payload.wo_number,
            segment=payload.segment,
            customer_name=payload.customer_name,
            asset_id=payload.asset_id,
        )

    def list(self):
        return self.service.list_work_orders()

    def summary(self):
        return self.service.segment_summary()

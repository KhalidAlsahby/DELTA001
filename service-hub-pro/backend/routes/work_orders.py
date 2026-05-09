from fastapi import APIRouter
from backend.controllers.work_order_controller import CreateWorkOrderRequest, WorkOrderController
from backend.services.work_order_service import WorkOrderService

router = APIRouter(prefix="/work-orders", tags=["work-orders"])
service = WorkOrderService()
controller = WorkOrderController(service)


@router.post("")
def create_work_order(payload: CreateWorkOrderRequest):
    return controller.create(payload)


@router.get("")
def list_work_orders():
    return controller.list()


@router.get("/summary")
def work_order_summary():
    return controller.summary()

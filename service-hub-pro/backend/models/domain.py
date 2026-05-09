from enum import Enum
from pydantic import BaseModel, Field
from datetime import datetime


class Segment(str, Enum):
    workshop = "workshop"
    field_service = "field_service"
    pmc = "pmc"


class WorkOrderStatus(str, Enum):
    triage = "triage"
    awaiting_parts = "awaiting_parts"
    ready_for_bay = "ready_for_bay"
    in_progress = "in_progress"
    qc = "qc"
    stamped = "stamped"
    ready_for_invoice = "ready_for_invoice"
    completed = "completed"
    closed = "closed"


class WorkOrder(BaseModel):
    id: int
    wo_number: str
    segment: Segment
    status: WorkOrderStatus
    customer_name: str
    asset_id: int
    priority: str = Field(default="normal")
    created_at: datetime

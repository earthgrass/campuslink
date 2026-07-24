from __future__ import annotations

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class OrderRead(BaseModel):
    id: UUID
    order_number: str
    order_type: str
    demand_id: UUID | None
    supply_id: UUID | None
    response_id: UUID | None
    requester_id: UUID
    provider_id: UUID
    amount: float
    status: str
    buyer_note: str | None
    seller_note: str | None
    deadline_at: datetime | None
    completed_at: datetime | None
    cancelled_at: datetime | None
    cancel_reason: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class OrderListResponse(BaseModel):
    items: list[OrderRead]
    total: int
    page: int
    page_size: int

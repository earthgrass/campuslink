from __future__ import annotations

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.user import UserSummary


class OrderSubjectSummary(BaseModel):
    id: UUID
    title: str

    model_config = ConfigDict(from_attributes=True)


class OrderStatusHistoryRead(BaseModel):
    from_status: str | None
    to_status: str
    changed_by: UUID
    note: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class OrderRead(BaseModel):
    id: UUID
    order_number: str
    order_type: str
    demand_id: UUID | None
    supply_id: UUID | None
    response_id: UUID | None
    requester_id: UUID
    provider_id: UUID
    requester: UserSummary
    provider: UserSummary
    supply: OrderSubjectSummary | None
    demand: OrderSubjectSummary | None
    amount: float
    status: str
    buyer_note: str | None
    seller_note: str | None
    deadline_at: datetime | None
    completed_at: datetime | None
    cancelled_at: datetime | None
    cancel_reason: str | None
    created_at: datetime
    status_history: list[OrderStatusHistoryRead] = Field(default_factory=list)
    available_actions: list[str] = Field(default_factory=list)

    model_config = ConfigDict(from_attributes=True)


class OrderListResponse(BaseModel):
    items: list[OrderRead]
    total: int
    page: int
    page_size: int

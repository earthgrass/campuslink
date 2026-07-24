from __future__ import annotations

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.user import UserSummary


class ResponseCreate(BaseModel):
    demand_id: UUID | None = None
    supply_id: UUID | None = None
    quoted_price: float = Field(gt=0)
    description: str | None = Field(default=None, max_length=1000)
    estimated_completion_at: datetime | None = None


class ResponseRead(BaseModel):
    id: UUID
    demand_id: UUID
    responder_id: UUID
    responder: UserSummary
    supply_id: UUID | None
    quoted_price: float | None
    description: str | None
    estimated_completion_at: datetime | None
    status: str
    created_at: datetime
    selected_at: datetime | None
    withdrawn_at: datetime | None

    model_config = ConfigDict(from_attributes=True)


class ResponseListResponse(BaseModel):
    items: list[ResponseRead]
    total: int

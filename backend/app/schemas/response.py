from __future__ import annotations

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class ResponseCreate(BaseModel):
    demand_id: UUID
    supply_id: UUID | None = None
    quoted_price: float | None = Field(default=None, ge=0)
    description: str | None = None
    estimated_completion_at: datetime | None = None


class ResponseRead(BaseModel):
    id: UUID
    demand_id: UUID
    responder_id: UUID
    supply_id: UUID | None
    quoted_price: float | None
    description: str | None
    estimated_completion_at: datetime | None
    status: str
    created_at: datetime
    selected_at: datetime | None

    model_config = ConfigDict(from_attributes=True)


class ResponseListResponse(BaseModel):
    items: list[ResponseRead]
    total: int

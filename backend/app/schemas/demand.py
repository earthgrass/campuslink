from __future__ import annotations

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class DemandCreate(BaseModel):
    title: str = Field(max_length=200)
    description: str | None = None
    budget_min: float | None = Field(default=None, ge=0)
    budget_max: float | None = Field(default=None, ge=0)
    category_id: UUID
    campus_id: UUID | None = None
    deadline_at: datetime | None = None


class DemandUpdate(BaseModel):
    title: str | None = Field(default=None, max_length=200)
    description: str | None = None
    budget_min: float | None = Field(default=None, ge=0)
    budget_max: float | None = Field(default=None, ge=0)
    category_id: UUID | None = None
    campus_id: UUID | None = None
    deadline_at: datetime | None = None


class DemandRead(BaseModel):
    id: UUID
    title: str
    description: str | None
    budget_min: float | None
    budget_max: float | None
    transaction_mode: str
    status: str
    category_id: UUID
    campus_id: UUID | None
    school_id: UUID | None
    requester_id: UUID
    selected_response_id: UUID | None
    deadline_at: datetime | None
    created_at: datetime
    published_at: datetime | None
    completed_at: datetime | None

    model_config = ConfigDict(from_attributes=True)


class DemandListResponse(BaseModel):
    items: list[DemandRead]
    total: int
    page: int
    page_size: int

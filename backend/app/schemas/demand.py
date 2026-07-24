from __future__ import annotations

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.category import CampusSummary, CategoryRead
from app.schemas.user import UserSummary


class DemandCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: str | None = None
    isbn: str | None = Field(default=None, max_length=32)
    book_info: str | None = Field(default=None, max_length=500)
    minimum_condition: str | None = Field(default=None, max_length=32)
    budget_min: float | None = Field(default=None, ge=0)
    budget_max: float | None = Field(default=None, ge=0)
    category_id: UUID
    campus_id: UUID | None = None
    deadline_at: datetime | None = None


class DemandUpdate(BaseModel):
    title: str | None = Field(default=None, max_length=200)
    description: str | None = None
    isbn: str | None = Field(default=None, max_length=32)
    book_info: str | None = Field(default=None, max_length=500)
    minimum_condition: str | None = Field(default=None, max_length=32)
    budget_min: float | None = Field(default=None, ge=0)
    budget_max: float | None = Field(default=None, ge=0)
    category_id: UUID | None = None
    campus_id: UUID | None = None
    deadline_at: datetime | None = None


class DemandRead(BaseModel):
    id: UUID
    title: str
    description: str | None
    isbn: str | None
    book_info: str | None
    minimum_condition: str | None
    budget_min: float | None
    budget_max: float | None
    transaction_mode: str
    status: str
    category_id: UUID
    campus_id: UUID | None
    school_id: UUID | None
    requester_id: UUID
    requester: UserSummary
    category: CategoryRead
    campus: CampusSummary | None
    response_count: int = 0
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

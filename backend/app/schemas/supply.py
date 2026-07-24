from __future__ import annotations

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.category import CampusSummary, CategoryRead
from app.schemas.user import UserSummary


class SupplyCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: str | None = None
    price: float = Field(gt=0)
    condition: str | None = None
    brand: str | None = None
    model: str | None = None
    original_price: float | None = None
    has_notes: bool = False
    has_damage: bool = False
    quantity: int = Field(default=1, ge=1)
    category_id: UUID
    campus_id: UUID | None = None
    image_urls: list[str] = Field(default_factory=list)


class SupplyUpdate(BaseModel):
    title: str | None = Field(default=None, max_length=200)
    description: str | None = None
    price: float | None = Field(default=None, gt=0)
    condition: str | None = None
    brand: str | None = None
    model: str | None = None
    original_price: float | None = None
    has_notes: bool | None = None
    has_damage: bool | None = None
    quantity: int | None = Field(default=None, ge=1)
    category_id: UUID | None = None
    campus_id: UUID | None = None


class SupplyImageRead(BaseModel):
    id: UUID
    image_url: str
    sort_order: int

    model_config = ConfigDict(from_attributes=True)


class SupplyRead(BaseModel):
    id: UUID
    title: str
    description: str | None
    price: float
    condition: str | None
    brand: str | None
    model: str | None
    original_price: float | None
    has_notes: bool
    has_damage: bool
    quantity: int
    status: str
    category_id: UUID
    campus_id: UUID | None
    supplier_id: UUID
    seller: UserSummary = Field(validation_alias="supplier")
    category: CategoryRead
    campus: CampusSummary | None
    images: list[SupplyImageRead] = Field(default_factory=list)
    created_at: datetime
    published_at: datetime | None

    model_config = ConfigDict(from_attributes=True)


class SupplyListResponse(BaseModel):
    items: list[SupplyRead]
    total: int
    page: int
    page_size: int

from __future__ import annotations

from datetime import UTC, datetime
from uuid import UUID

from sqlalchemy.orm import Session

from app.core.config import Settings
from app.core.exceptions import AppException
from app.models.category import Category
from app.models.enums import DemandStatus, OrderStatus, OrderType, SupplyStatus
from app.models.supply import Supply, SupplyImage
from app.models.user import User
from app.repositories.supply import SupplyRepository
from app.schemas.supply import (
    SupplyCreate,
    SupplyListResponse,
    SupplyRead,
    SupplyUpdate,
)


class SupplyService:
    def __init__(self, db: Session, settings: Settings) -> None:
        self.db = db
        self.settings = settings
        self.supplies = SupplyRepository(db)

    def create_supply(self, payload: SupplyCreate, supplier: User) -> SupplyRead:
        category = self.db.get(Category, payload.category_id)
        if category is None:
            raise AppException(404, "CATEGORY_NOT_FOUND", "分类不存在")

        supply = Supply(
            supplier_id=supplier.id,
            category_id=payload.category_id,
            school_id=supplier.school_id,
            campus_id=payload.campus_id or supplier.campus_id,
            title=payload.title,
            description=payload.description,
            price=payload.price,
            condition=payload.condition,
            brand=payload.brand,
            model=payload.model,
            original_price=payload.original_price,
            quantity=payload.quantity,
            status=SupplyStatus.DRAFT,
        )
        self.supplies.add(supply)

        for idx, url in enumerate(payload.image_urls):
            img = SupplyImage(supply_id=supply.id, image_url=url, sort_order=idx)
            self.db.add(img)

        self.db.commit()
        self.db.refresh(supply)
        return SupplyRead.model_validate(supply)

    def publish_supply(self, supply_id: UUID, user: User) -> SupplyRead:
        supply = self._get_owned_supply(supply_id, user)
        if supply.status != SupplyStatus.DRAFT:
            raise AppException(400, "INVALID_STATUS", "只能发布草稿状态的商品")
        supply.status = SupplyStatus.PUBLISHED
        supply.published_at = datetime.now(UTC)
        self.db.commit()
        self.db.refresh(supply)
        return SupplyRead.model_validate(supply)

    def update_supply(self, supply_id: UUID, payload: SupplyUpdate, user: User) -> SupplyRead:
        supply = self._get_owned_supply(supply_id, user)
        update_data = payload.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(supply, field, value)
        self.db.commit()
        self.db.refresh(supply)
        return SupplyRead.model_validate(supply)

    def off_shelf_supply(self, supply_id: UUID, user: User) -> SupplyRead:
        supply = self._get_owned_supply(supply_id, user)
        if supply.status not in {SupplyStatus.PUBLISHED, SupplyStatus.RESERVED}:
            raise AppException(400, "INVALID_STATUS", "只能下架已发布的商品")
        supply.status = SupplyStatus.OFF_SHELF
        self.db.commit()
        self.db.refresh(supply)
        return SupplyRead.model_validate(supply)

    def get_supply(self, supply_id: UUID) -> SupplyRead:
        supply = self.supplies.get_by_id(supply_id)
        if supply is None:
            raise AppException(404, "SUPPLY_NOT_FOUND", "商品不存在")
        return SupplyRead.model_validate(supply)

    def list_supplies(
        self, *, category_id: UUID | None = None, campus_id: UUID | None = None,
        page: int = 1, page_size: int = 20,
    ) -> SupplyListResponse:
        offset = (page - 1) * page_size
        items, total = self.supplies.list_published(
            category_id=category_id, campus_id=campus_id, offset=offset, limit=page_size,
        )
        return SupplyListResponse(
            items=[SupplyRead.model_validate(item) for item in items],
            total=total, page=page, page_size=page_size,
        )

    def list_my_supplies(
        self, user: User, *, page: int = 1, page_size: int = 20,
    ) -> SupplyListResponse:
        offset = (page - 1) * page_size
        items, total = self.supplies.list_by_supplier(
            supplier_id=user.id, offset=offset, limit=page_size,
        )
        return SupplyListResponse(
            items=[SupplyRead.model_validate(item) for item in items],
            total=total, page=page, page_size=page_size,
        )

    def _get_owned_supply(self, supply_id: UUID, user: User) -> Supply:
        supply = self.supplies.get_by_id(supply_id)
        if supply is None:
            raise AppException(404, "SUPPLY_NOT_FOUND", "商品不存在")
        if supply.supplier_id != user.id:
            raise AppException(403, "NOT_OWNER", "不是您的商品")
        return supply

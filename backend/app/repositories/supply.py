from __future__ import annotations

from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.orm import Session, joinedload, selectinload

from app.models.enums import SupplyStatus
from app.models.supply import Supply


class SupplyRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_by_id(self, supply_id: UUID) -> Supply | None:
        return self.db.scalar(
            select(Supply)
            .where(Supply.id == supply_id)
            .options(
                joinedload(Supply.supplier),
                joinedload(Supply.category),
                joinedload(Supply.campus),
                selectinload(Supply.images),
            )
        )

    def get_by_id_for_update(self, supply_id: UUID) -> Supply | None:
        return self.db.scalar(
            select(Supply).where(Supply.id == supply_id).with_for_update()
        )

    def list_published(
        self, *, category_id: UUID | None = None, campus_id: UUID | None = None,
        offset: int = 0, limit: int = 20,
    ) -> tuple[list[Supply], int]:
        base = (
            select(Supply)
            .where(Supply.status == SupplyStatus.PUBLISHED)
            .options(
                joinedload(Supply.supplier),
                joinedload(Supply.category),
                joinedload(Supply.campus),
                selectinload(Supply.images),
            )
        )
        count_base = select(func.count()).select_from(Supply).where(
            Supply.status == SupplyStatus.PUBLISHED
        )
        if category_id:
            base = base.where(Supply.category_id == category_id)
            count_base = count_base.where(Supply.category_id == category_id)
        if campus_id:
            base = base.where(Supply.campus_id == campus_id)
            count_base = count_base.where(Supply.campus_id == campus_id)
        total = self.db.scalar(count_base) or 0
        items = list(
            self.db.scalars(
                base.order_by(Supply.created_at.desc()).offset(offset).limit(limit)
            ).all()
        )
        return items, total

    def list_by_supplier(
        self, supplier_id: UUID, *, offset: int = 0, limit: int = 20,
    ) -> tuple[list[Supply], int]:
        base = (
            select(Supply)
            .where(Supply.supplier_id == supplier_id)
            .options(
                joinedload(Supply.supplier),
                joinedload(Supply.category),
                joinedload(Supply.campus),
                selectinload(Supply.images),
            )
        )
        count_base = (
            select(func.count()).select_from(Supply).where(Supply.supplier_id == supplier_id)
        )
        total = self.db.scalar(count_base) or 0
        items = list(
            self.db.scalars(
                base.order_by(Supply.created_at.desc()).offset(offset).limit(limit)
            ).all()
        )
        return items, total

    def add(self, supply: Supply) -> Supply:
        self.db.add(supply)
        self.db.flush()
        return supply

    def delete(self, supply: Supply) -> None:
        self.db.delete(supply)
        self.db.flush()

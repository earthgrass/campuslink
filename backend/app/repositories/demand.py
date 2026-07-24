from __future__ import annotations

from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.orm import Session, joinedload, selectinload

from app.models.demand import Demand
from app.models.enums import DemandStatus


class DemandRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_by_id(self, demand_id: UUID) -> Demand | None:
        return self.db.scalar(
            select(Demand)
            .where(Demand.id == demand_id)
            .options(
                joinedload(Demand.requester),
                joinedload(Demand.category),
                joinedload(Demand.campus),
                selectinload(Demand.responses),
            )
        )

    def get_by_id_for_update(self, demand_id: UUID) -> Demand | None:
        return self.db.scalar(
            select(Demand).where(Demand.id == demand_id).with_for_update()
        )

    def list_open(
        self, *, category_id: UUID | None = None, campus_id: UUID | None = None,
        offset: int = 0, limit: int = 20,
    ) -> tuple[list[Demand], int]:
        base = (
            select(Demand)
            .where(Demand.status.in_([DemandStatus.OPEN, DemandStatus.RESPONDED]))
            .options(
                joinedload(Demand.requester),
                joinedload(Demand.category),
                joinedload(Demand.campus),
                selectinload(Demand.responses),
            )
        )
        count_base = (
            select(func.count())
            .select_from(Demand)
            .where(Demand.status.in_([DemandStatus.OPEN, DemandStatus.RESPONDED]))
        )
        if category_id:
            base = base.where(Demand.category_id == category_id)
            count_base = count_base.where(Demand.category_id == category_id)
        if campus_id:
            base = base.where(Demand.campus_id == campus_id)
            count_base = count_base.where(Demand.campus_id == campus_id)
        total = self.db.scalar(count_base) or 0
        items = list(
            self.db.scalars(
                base.order_by(Demand.created_at.desc()).offset(offset).limit(limit)
            ).all()
        )
        return items, total

    def list_by_requester(
        self, requester_id: UUID, *, offset: int = 0, limit: int = 20,
    ) -> tuple[list[Demand], int]:
        base = (
            select(Demand)
            .where(Demand.requester_id == requester_id)
            .options(
                joinedload(Demand.requester),
                joinedload(Demand.category),
                joinedload(Demand.campus),
                selectinload(Demand.responses),
            )
        )
        count_base = (
            select(func.count()).select_from(Demand).where(Demand.requester_id == requester_id)
        )
        total = self.db.scalar(count_base) or 0
        items = list(
            self.db.scalars(
                base.order_by(Demand.created_at.desc()).offset(offset).limit(limit)
            ).all()
        )
        return items, total

    def add(self, demand: Demand) -> Demand:
        self.db.add(demand)
        self.db.flush()
        return demand

    def delete(self, demand: Demand) -> None:
        self.db.delete(demand)
        self.db.flush()

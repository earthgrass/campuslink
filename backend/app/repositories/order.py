from __future__ import annotations

from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.orm import Session, joinedload, selectinload

from app.models.order import Order


class OrderRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_by_id(self, order_id: UUID) -> Order | None:
        return self.db.scalar(
            select(Order)
            .where(Order.id == order_id)
            .options(
                joinedload(Order.requester),
                joinedload(Order.provider),
                joinedload(Order.supply),
                joinedload(Order.demand),
                selectinload(Order.status_history),
            )
        )

    def get_by_idempotency_key(
        self, requester_id: UUID, idempotency_key: str
    ) -> Order | None:
        return self.db.scalar(
            select(Order).where(
                Order.requester_id == requester_id,
                Order.idempotency_key == idempotency_key,
            )
        )

    def get_by_demand(self, demand_id: UUID) -> Order | None:
        return self.db.scalar(select(Order).where(Order.demand_id == demand_id))

    def get_active_by_supply(self, supply_id: UUID) -> Order | None:
        from app.models.enums import OrderStatus

        return self.db.scalar(
            select(Order).where(
                Order.supply_id == supply_id,
                Order.status.in_(
                    [OrderStatus.PENDING_CONFIRMATION, OrderStatus.CONFIRMED]
                ),
            )
        )

    def list_by_user(
        self, user_id: UUID, *, offset: int = 0, limit: int = 20,
    ) -> tuple[list[Order], int]:
        base = (
            select(Order)
            .where((Order.requester_id == user_id) | (Order.provider_id == user_id))
            .options(
                joinedload(Order.requester),
                joinedload(Order.provider),
                joinedload(Order.supply),
                joinedload(Order.demand),
                selectinload(Order.status_history),
            )
        )
        count_base = (
            select(func.count())
            .select_from(Order)
            .where((Order.requester_id == user_id) | (Order.provider_id == user_id))
        )
        total = self.db.scalar(count_base) or 0
        items = list(
            self.db.scalars(
                base.order_by(Order.created_at.desc()).offset(offset).limit(limit)
            ).all()
        )
        return items, total

    def add(self, order: Order) -> Order:
        self.db.add(order)
        self.db.flush()
        return order

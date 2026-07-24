from __future__ import annotations

from datetime import UTC, datetime
from uuid import UUID

from sqlalchemy.orm import Session

from app.core.config import Settings
from app.core.exceptions import AppException
from app.models.enums import OrderStatus
from app.models.user import User
from app.repositories.order import OrderRepository
from app.schemas.order import OrderListResponse, OrderRead


class OrderService:
    def __init__(self, db: Session, settings: Settings) -> None:
        self.db = db
        self.settings = settings
        self.orders = OrderRepository(db)

    def get_order(self, order_id: UUID, user: User) -> OrderRead:
        order = self.orders.get_by_id(order_id)
        if order is None:
            raise AppException(404, "ORDER_NOT_FOUND", "订单不存在")
        if order.requester_id != user.id and order.provider_id != user.id:
            raise AppException(403, "NOT_INVOLVED", "不是您的订单")
        return OrderRead.model_validate(order)

    def list_my_orders(
        self, user: User, *, page: int = 1, page_size: int = 20,
    ) -> OrderListResponse:
        offset = (page - 1) * page_size
        items, total = self.orders.list_by_user(
            user_id=user.id, offset=offset, limit=page_size,
        )
        return OrderListResponse(
            items=[OrderRead.model_validate(item) for item in items],
            total=total, page=page, page_size=page_size,
        )

    def complete_order(self, order_id: UUID, user: User) -> OrderRead:
        order = self._get_involved_order(order_id, user)
        if order.status != OrderStatus.CONFIRMED:
            raise AppException(400, "INVALID_STATUS", "只能完成已确认的订单")
        order.status = OrderStatus.COMPLETED
        order.completed_at = datetime.now(UTC)
        self.db.commit()
        self.db.refresh(order)
        return OrderRead.model_validate(order)

    def confirm_order(self, order_id: UUID, user: User) -> OrderRead:
        order = self._get_involved_order(order_id, user)
        if order.status != OrderStatus.PENDING_CONFIRMATION:
            raise AppException(400, "INVALID_STATUS", "只能确认待确认的订单")
        order.status = OrderStatus.CONFIRMED
        self.db.commit()
        self.db.refresh(order)
        return OrderRead.model_validate(order)

    def cancel_order(self, order_id: UUID, user: User, reason: str = "") -> OrderRead:
        order = self._get_involved_order(order_id, user)
        if order.status not in {OrderStatus.PENDING_CONFIRMATION, OrderStatus.CONFIRMED}:
            raise AppException(400, "INVALID_STATUS", "订单当前状态不可取消")
        is_buyer = order.requester_id == user.id
        order.status = (
            OrderStatus.CANCELLED_BY_BUYER if is_buyer else OrderStatus.CANCELLED_BY_SELLER
        )
        order.cancelled_at = datetime.now(UTC)
        order.cancelled_by = user.id
        order.cancel_reason = reason
        self.db.commit()
        self.db.refresh(order)
        return OrderRead.model_validate(order)

    def _get_involved_order(self, order_id: UUID, user: User) -> Order:
        order = self.orders.get_by_id(order_id)
        if order is None:
            raise AppException(404, "ORDER_NOT_FOUND", "订单不存在")
        if order.requester_id != user.id and order.provider_id != user.id:
            raise AppException(403, "NOT_INVOLVED", "不是您的订单")
        return order

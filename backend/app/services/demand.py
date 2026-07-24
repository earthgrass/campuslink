from __future__ import annotations

from datetime import UTC, datetime
from uuid import UUID

from sqlalchemy.orm import Session

from app.core.config import Settings
from app.core.exceptions import AppException
from app.models.category import Category
from app.models.demand import Demand
from app.models.enums import (
    DemandStatus,
    OrderStatus,
    OrderType,
    ResponseStatus,
    SupplyStatus,
)
from app.models.order import Order
from app.models.response import Response
from app.models.user import User
from app.repositories.demand import DemandRepository
from app.repositories.response import ResponseRepository
from app.schemas.demand import DemandCreate, DemandListResponse, DemandRead, DemandUpdate
from app.schemas.response import ResponseCreate, ResponseListResponse, ResponseRead


class DemandService:
    def __init__(self, db: Session, settings: Settings) -> None:
        self.db = db
        self.settings = settings
        self.demands = DemandRepository(db)
        self.responses_repo = ResponseRepository(db)

    def create_demand(self, payload: DemandCreate, requester: User) -> DemandRead:
        category = self.db.get(Category, payload.category_id)
        if category is None:
            raise AppException(404, "CATEGORY_NOT_FOUND", "分类不存在")

        demand = Demand(
            requester_id=requester.id,
            category_id=payload.category_id,
            school_id=requester.school_id,
            campus_id=payload.campus_id or requester.campus_id,
            title=payload.title,
            description=payload.description,
            budget_min=payload.budget_min,
            budget_max=payload.budget_max,
            deadline_at=payload.deadline_at,
            status=DemandStatus.OPEN,
            published_at=datetime.now(UTC),
        )
        self.demands.add(demand)
        self.db.commit()
        self.db.refresh(demand)
        return DemandRead.model_validate(demand)

    def update_demand(self, demand_id: UUID, payload: DemandUpdate, user: User) -> DemandRead:
        demand = self._get_owned_demand(demand_id, user)
        if demand.status not in {DemandStatus.OPEN, DemandStatus.RESPONDED}:
            raise AppException(400, "INVALID_STATUS", "只能编辑开放状态的求购")
        update_data = payload.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(demand, field, value)
        self.db.commit()
        self.db.refresh(demand)
        return DemandRead.model_validate(demand)

    def cancel_demand(self, demand_id: UUID, user: User) -> DemandRead:
        demand = self._get_owned_demand(demand_id, user)
        if demand.status not in {DemandStatus.OPEN, DemandStatus.RESPONDED}:
            raise AppException(400, "INVALID_STATUS", "只能取消开放状态的求购")
        demand.status = DemandStatus.CANCELLED
        demand.cancelled_at = datetime.now(UTC)
        self.db.commit()
        self.db.refresh(demand)
        return DemandRead.model_validate(demand)

    def get_demand(self, demand_id: UUID) -> DemandRead:
        demand = self.demands.get_by_id(demand_id)
        if demand is None:
            raise AppException(404, "DEMAND_NOT_FOUND", "求购不存在")
        return DemandRead.model_validate(demand)

    def list_demands(
        self, *, category_id: UUID | None = None, campus_id: UUID | None = None,
        page: int = 1, page_size: int = 20,
    ) -> DemandListResponse:
        offset = (page - 1) * page_size
        items, total = self.demands.list_open(
            category_id=category_id, campus_id=campus_id, offset=offset, limit=page_size,
        )
        return DemandListResponse(
            items=[DemandRead.model_validate(item) for item in items],
            total=total, page=page, page_size=page_size,
        )

    def list_my_demands(
        self, user: User, *, page: int = 1, page_size: int = 20,
    ) -> DemandListResponse:
        offset = (page - 1) * page_size
        items, total = self.demands.list_by_requester(
            requester_id=user.id, offset=offset, limit=page_size,
        )
        return DemandListResponse(
            items=[DemandRead.model_validate(item) for item in items],
            total=total, page=page, page_size=page_size,
        )

    # ---- Responses ----

    def create_response(self, payload: ResponseCreate, responder: User) -> ResponseRead:
        demand = self.demands.get_by_id(payload.demand_id)
        if demand is None:
            raise AppException(404, "DEMAND_NOT_FOUND", "求购不存在")
        if demand.status not in {DemandStatus.OPEN, DemandStatus.RESPONDED}:
            raise AppException(400, "INVALID_STATUS", "该求购已不可响应")
        if demand.requester_id == responder.id:
            raise AppException(400, "SELF_RESPONSE", "不能响应自己的求购")

        response = Response(
            demand_id=demand.id,
            responder_id=responder.id,
            supply_id=payload.supply_id,
            quoted_price=payload.quoted_price,
            description=payload.description,
            estimated_completion_at=payload.estimated_completion_at,
            status=ResponseStatus.PENDING,
        )
        self.responses_repo.add(response)

        if demand.status == DemandStatus.OPEN:
            demand.status = DemandStatus.RESPONDED

        self.db.commit()
        self.db.refresh(response)
        return ResponseRead.model_validate(response)

    def list_responses(self, demand_id: UUID) -> ResponseListResponse:
        items = self.responses_repo.list_by_demand(demand_id)
        return ResponseListResponse(
            items=[ResponseRead.model_validate(item) for item in items],
            total=len(items),
        )

    def select_response(self, response_id: UUID, user: User) -> dict:
        """Select a response, create an order. Returns order read data."""
        response = self.responses_repo.get_by_id(response_id)
        if response is None:
            raise AppException(404, "RESPONSE_NOT_FOUND", "响应不存在")

        demand = self.demands.get_by_id(response.demand_id)
        if demand is None:
            raise AppException(404, "DEMAND_NOT_FOUND", "求购不存在")
        if demand.requester_id != user.id:
            raise AppException(403, "NOT_OWNER", "只能选择自己求购的响应")
        if response.status != ResponseStatus.PENDING:
            raise AppException(400, "INVALID_STATUS", "该响应已不可选择")

        # mark response as selected
        response.status = ResponseStatus.SELECTED
        response.selected_at = datetime.now(UTC)

        # reject other responses
        for other in self.responses_repo.list_by_demand(demand.id):
            if other.id != response_id and other.status == ResponseStatus.PENDING:
                other.status = ResponseStatus.REJECTED

        # update demand
        demand.status = DemandStatus.SELECTED
        demand.selected_response_id = response.id

        # create order
        amount = response.quoted_price or demand.budget_max or 0
        order = Order(
            order_type=OrderType.WANTED_GOODS_TRADE,
            demand_id=demand.id,
            supply_id=response.supply_id,
            response_id=response.id,
            requester_id=demand.requester_id,
            provider_id=response.responder_id,
            school_id=demand.school_id,
            campus_id=demand.campus_id,
            amount=amount,
            status=OrderStatus.PENDING_CONFIRMATION,
        )
        self.db.add(order)
        self.db.commit()
        self.db.refresh(order)

        from app.schemas.order import OrderRead
        return {"order": OrderRead.model_validate(order).model_dump()}

    def _get_owned_demand(self, demand_id: UUID, user: User) -> Demand:
        demand = self.demands.get_by_id(demand_id)
        if demand is None:
            raise AppException(404, "DEMAND_NOT_FOUND", "求购不存在")
        if demand.requester_id != user.id:
            raise AppException(403, "NOT_OWNER", "不是您的求购")
        return demand

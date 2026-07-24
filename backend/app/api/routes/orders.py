from uuid import UUID

from fastapi import APIRouter, Query, Request

from app.api.deps import AppSettings, CurrentUser, DbSession
from app.schemas.common import ApiResponse
from app.schemas.order import OrderListResponse, OrderRead
from app.services.order import OrderService

router = APIRouter()


@router.get("/my", response_model=ApiResponse[OrderListResponse], summary="我的订单")
def list_my_orders(
    request: Request,
    db: DbSession,
    settings: AppSettings,
    current_user: CurrentUser,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
) -> ApiResponse[OrderListResponse]:
    result = OrderService(db, settings).list_my_orders(
        user=current_user, page=page, page_size=page_size,
    )
    return ApiResponse(data=result, request_id=request.state.request_id)


@router.get("/{order_id}", response_model=ApiResponse[OrderRead], summary="订单详情")
def get_order(
    order_id: UUID,
    request: Request,
    db: DbSession,
    settings: AppSettings,
    current_user: CurrentUser,
) -> ApiResponse[OrderRead]:
    result = OrderService(db, settings).get_order(order_id, current_user)
    return ApiResponse(data=result, request_id=request.state.request_id)


@router.post("/{order_id}/confirm", response_model=ApiResponse[OrderRead], summary="确认订单")
def confirm_order(
    order_id: UUID,
    request: Request,
    db: DbSession,
    settings: AppSettings,
    current_user: CurrentUser,
) -> ApiResponse[OrderRead]:
    result = OrderService(db, settings).confirm_order(order_id, current_user)
    return ApiResponse(data=result, message="订单已确认", request_id=request.state.request_id)


@router.post("/{order_id}/complete", response_model=ApiResponse[OrderRead], summary="完成订单")
def complete_order(
    order_id: UUID,
    request: Request,
    db: DbSession,
    settings: AppSettings,
    current_user: CurrentUser,
) -> ApiResponse[OrderRead]:
    result = OrderService(db, settings).complete_order(order_id, current_user)
    return ApiResponse(data=result, message="订单已完成", request_id=request.state.request_id)


@router.post("/{order_id}/cancel", response_model=ApiResponse[OrderRead], summary="取消订单")
def cancel_order(
    order_id: UUID,
    request: Request,
    db: DbSession,
    settings: AppSettings,
    current_user: CurrentUser,
    reason: str = Query(""),
) -> ApiResponse[OrderRead]:
    result = OrderService(db, settings).cancel_order(order_id, current_user, reason)
    return ApiResponse(data=result, message="订单已取消", request_id=request.state.request_id)

from uuid import UUID

from fastapi import APIRouter, Query, Request

from app.api.deps import AppSettings, CurrentUser, DbSession
from app.schemas.common import ApiResponse
from app.schemas.supply import (
    SupplyCreate,
    SupplyListResponse,
    SupplyRead,
    SupplyUpdate,
)
from app.services.supply import SupplyService

router = APIRouter()


@router.get("", response_model=ApiResponse[SupplyListResponse], summary="商品列表")
def list_supplies(
    request: Request,
    db: DbSession,
    settings: AppSettings,
    category_id: UUID | None = Query(None),
    campus_id: UUID | None = Query(None),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
) -> ApiResponse[SupplyListResponse]:
    result = SupplyService(db, settings).list_supplies(
        category_id=category_id, campus_id=campus_id, page=page, page_size=page_size,
    )
    return ApiResponse(data=result, request_id=request.state.request_id)


@router.get("/my", response_model=ApiResponse[SupplyListResponse], summary="我的商品")
def list_my_supplies(
    request: Request,
    db: DbSession,
    settings: AppSettings,
    current_user: CurrentUser,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
) -> ApiResponse[SupplyListResponse]:
    result = SupplyService(db, settings).list_my_supplies(
        user=current_user, page=page, page_size=page_size,
    )
    return ApiResponse(data=result, request_id=request.state.request_id)


@router.get("/{supply_id}", response_model=ApiResponse[SupplyRead], summary="商品详情")
def get_supply(
    supply_id: UUID,
    request: Request,
    db: DbSession,
    settings: AppSettings,
) -> ApiResponse[SupplyRead]:
    result = SupplyService(db, settings).get_supply(supply_id)
    return ApiResponse(data=result, request_id=request.state.request_id)


@router.post("", response_model=ApiResponse[SupplyRead], summary="发布商品")
def create_supply(
    payload: SupplyCreate,
    request: Request,
    db: DbSession,
    settings: AppSettings,
    current_user: CurrentUser,
) -> ApiResponse[SupplyRead]:
    result = SupplyService(db, settings).create_supply(payload, current_user)
    return ApiResponse(data=result, message="商品创建成功", request_id=request.state.request_id)


@router.patch("/{supply_id}", response_model=ApiResponse[SupplyRead], summary="编辑商品")
def update_supply(
    supply_id: UUID,
    payload: SupplyUpdate,
    request: Request,
    db: DbSession,
    settings: AppSettings,
    current_user: CurrentUser,
) -> ApiResponse[SupplyRead]:
    result = SupplyService(db, settings).update_supply(supply_id, payload, current_user)
    return ApiResponse(data=result, message="商品更新成功", request_id=request.state.request_id)


@router.post("/{supply_id}/publish", response_model=ApiResponse[SupplyRead], summary="发布商品上架")
def publish_supply(
    supply_id: UUID,
    request: Request,
    db: DbSession,
    settings: AppSettings,
    current_user: CurrentUser,
) -> ApiResponse[SupplyRead]:
    result = SupplyService(db, settings).publish_supply(supply_id, current_user)
    return ApiResponse(data=result, message="商品已上架", request_id=request.state.request_id)


@router.post("/{supply_id}/off-shelf", response_model=ApiResponse[SupplyRead], summary="下架商品")
def off_shelf_supply(
    supply_id: UUID,
    request: Request,
    db: DbSession,
    settings: AppSettings,
    current_user: CurrentUser,
) -> ApiResponse[SupplyRead]:
    result = SupplyService(db, settings).off_shelf_supply(supply_id, current_user)
    return ApiResponse(data=result, message="商品已下架", request_id=request.state.request_id)

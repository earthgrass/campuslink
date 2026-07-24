from uuid import UUID

from fastapi import APIRouter, Query, Request

from app.api.deps import AppSettings, CurrentUser, DbSession
from app.schemas.common import ApiResponse
from app.schemas.demand import DemandCreate, DemandListResponse, DemandRead, DemandUpdate
from app.schemas.response import ResponseCreate, ResponseListResponse, ResponseRead
from app.services.demand import DemandService

router = APIRouter()


@router.get("", response_model=ApiResponse[DemandListResponse], summary="求购列表")
def list_demands(
    request: Request,
    db: DbSession,
    settings: AppSettings,
    category_id: UUID | None = Query(None),
    campus_id: UUID | None = Query(None),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
) -> ApiResponse[DemandListResponse]:
    result = DemandService(db, settings).list_demands(
        category_id=category_id, campus_id=campus_id, page=page, page_size=page_size,
    )
    return ApiResponse(data=result, request_id=request.state.request_id)


@router.get("/my", response_model=ApiResponse[DemandListResponse], summary="我的求购")
def list_my_demands(
    request: Request,
    db: DbSession,
    settings: AppSettings,
    current_user: CurrentUser,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
) -> ApiResponse[DemandListResponse]:
    result = DemandService(db, settings).list_my_demands(
        user=current_user, page=page, page_size=page_size,
    )
    return ApiResponse(data=result, request_id=request.state.request_id)


@router.get("/{demand_id}", response_model=ApiResponse[DemandRead], summary="求购详情")
def get_demand(
    demand_id: UUID,
    request: Request,
    db: DbSession,
    settings: AppSettings,
) -> ApiResponse[DemandRead]:
    result = DemandService(db, settings).get_demand(demand_id)
    return ApiResponse(data=result, request_id=request.state.request_id)


@router.post("", response_model=ApiResponse[DemandRead], summary="发布求购")
def create_demand(
    payload: DemandCreate,
    request: Request,
    db: DbSession,
    settings: AppSettings,
    current_user: CurrentUser,
) -> ApiResponse[DemandRead]:
    result = DemandService(db, settings).create_demand(payload, current_user)
    return ApiResponse(data=result, message="求购发布成功", request_id=request.state.request_id)


@router.patch("/{demand_id}", response_model=ApiResponse[DemandRead], summary="编辑求购")
def update_demand(
    demand_id: UUID,
    payload: DemandUpdate,
    request: Request,
    db: DbSession,
    settings: AppSettings,
    current_user: CurrentUser,
) -> ApiResponse[DemandRead]:
    result = DemandService(db, settings).update_demand(demand_id, payload, current_user)
    return ApiResponse(data=result, message="求购更新成功", request_id=request.state.request_id)


@router.post("/{demand_id}/cancel", response_model=ApiResponse[DemandRead], summary="取消求购")
def cancel_demand(
    demand_id: UUID,
    request: Request,
    db: DbSession,
    settings: AppSettings,
    current_user: CurrentUser,
) -> ApiResponse[DemandRead]:
    result = DemandService(db, settings).cancel_demand(demand_id, current_user)
    return ApiResponse(data=result, message="求购已取消", request_id=request.state.request_id)


# ---- Responses ----

@router.get(
    "/{demand_id}/responses",
    response_model=ApiResponse[ResponseListResponse],
    summary="查看求购响应列表",
)
def list_responses(
    demand_id: UUID,
    request: Request,
    db: DbSession,
    settings: AppSettings,
) -> ApiResponse[ResponseListResponse]:
    result = DemandService(db, settings).list_responses(demand_id)
    return ApiResponse(data=result, request_id=request.state.request_id)


@router.post(
    "/{demand_id}/responses",
    response_model=ApiResponse[ResponseRead],
    summary="响应求购",
)
def create_response(
    demand_id: UUID,
    payload: ResponseCreate,
    request: Request,
    db: DbSession,
    settings: AppSettings,
    current_user: CurrentUser,
) -> ApiResponse[ResponseRead]:
    payload.demand_id = demand_id
    result = DemandService(db, settings).create_response(payload, current_user)
    return ApiResponse(data=result, message="响应成功", request_id=request.state.request_id)


@router.post(
    "/responses/{response_id}/select",
    response_model=ApiResponse[dict],
    summary="选择响应（创建订单）",
)
def select_response(
    response_id: UUID,
    request: Request,
    db: DbSession,
    settings: AppSettings,
    current_user: CurrentUser,
) -> ApiResponse[dict]:
    result = DemandService(db, settings).select_response(response_id, current_user)
    return ApiResponse(data=result, message="已选择响应并创建订单", request_id=request.state.request_id)

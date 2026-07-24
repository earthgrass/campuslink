from fastapi import APIRouter, Request

from app.api.deps import AppSettings, CurrentUser, DbSession
from app.schemas.auth import DevLoginRequest, TokenPair, UserRead
from app.schemas.common import ApiResponse
from app.services.auth import AuthService

router = APIRouter()


@router.post("/dev-login", response_model=ApiResponse[TokenPair], summary="开发环境模拟登录")
def dev_login(
    payload: DevLoginRequest,
    request: Request,
    db: DbSession,
    settings: AppSettings,
) -> ApiResponse[TokenPair]:
    tokens = AuthService(db, settings).dev_login(payload)
    return ApiResponse(data=tokens, message="登录成功", request_id=request.state.request_id)


@router.get("/me", response_model=ApiResponse[UserRead], summary="获取当前登录用户")
def auth_me(request: Request, current_user: CurrentUser) -> ApiResponse[UserRead]:
    return ApiResponse(
        data=UserRead.model_validate(current_user),
        message="ok",
        request_id=request.state.request_id,
    )


from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends, Request
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy import text

from app.api.deps import AppSettings, DbSession, get_redis
from app.schemas.common import ApiResponse
from app.schemas.health import HealthData, ServiceHealth

router = APIRouter()


@router.get("/health", response_model=ApiResponse[HealthData], summary="Service health check")
def health_check(
    request: Request,
    db: DbSession,
    settings: AppSettings,
    redis_client: Annotated[object, Depends(get_redis)],
) -> ApiResponse[HealthData] | JSONResponse:
    services: dict[str, ServiceHealth] = {}

    try:
        db.execute(text("SELECT 1"))
        services["database"] = ServiceHealth(status="up")
    except Exception as exc:
        services["database"] = ServiceHealth(status="down", detail=type(exc).__name__)

    try:
        if redis_client is not None:
            redis_client.ping()
            services["redis"] = ServiceHealth(status="up")
        else:
            services["redis"] = ServiceHealth(status="down", detail="not available")
    except Exception as exc:
        services["redis"] = ServiceHealth(status="down", detail=type(exc).__name__)

    is_healthy = all(service.status == "up" for service in services.values())
    data = HealthData(
        status="healthy" if is_healthy else "unhealthy",
        environment=settings.app_env,
        services=services,
    )
    payload: ApiResponse[HealthData] = ApiResponse(
        success=is_healthy,
        data=data,
        message="ok" if is_healthy else "service unavailable",
        request_id=request.state.request_id,
    )
    if not is_healthy:
        return JSONResponse(status_code=503, content=jsonable_encoder(payload))
    return payload

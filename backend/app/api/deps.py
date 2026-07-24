from __future__ import annotations

from collections.abc import Generator
from typing import Annotated

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.core.config import Settings, get_settings
from app.core.exceptions import AppException
from app.core.security import decode_token
from app.db.session import get_db
from app.models.user import User
from app.repositories.user import UserRepository

bearer_scheme = HTTPBearer(auto_error=False)
DbSession = Annotated[Session, Depends(get_db)]
AppSettings = Annotated[Settings, Depends(get_settings)]


def get_redis(settings: AppSettings) -> Generator:
    try:
        from redis import Redis
        client = Redis.from_url(settings.redis_url, decode_responses=True)
        try:
            yield client
        finally:
            client.close()
    except Exception:
        yield None


def get_current_user(
    db: DbSession,
    settings: AppSettings,
    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(bearer_scheme)],
) -> User:
    if credentials is None:
        raise AppException(401, "AUTHENTICATION_REQUIRED", "请先登录")
    user_id = decode_token(credentials.credentials, "access", settings)
    user = UserRepository(db).get_by_id(user_id)
    if user is None:
        raise AppException(401, "USER_NOT_FOUND", "登录用户不存在")
    return user


CurrentUser = Annotated[User, Depends(get_current_user)]


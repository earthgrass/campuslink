from __future__ import annotations

from datetime import UTC, datetime, timedelta
from typing import Any, Literal
from uuid import UUID, uuid4

import jwt

from app.core.config import Settings
from app.core.exceptions import AppException

TokenType = Literal["access", "refresh"]


def create_token(subject: UUID, token_type: TokenType, settings: Settings) -> str:
    now = datetime.now(UTC)
    expires_delta = (
        timedelta(minutes=settings.access_token_expire_minutes)
        if token_type == "access"
        else timedelta(days=settings.refresh_token_expire_days)
    )
    payload: dict[str, Any] = {
        "sub": str(subject),
        "type": token_type,
        "iat": now,
        "exp": now + expires_delta,
        "jti": str(uuid4()),
    }
    return jwt.encode(payload, settings.jwt_secret_key, algorithm=settings.jwt_algorithm)


def decode_token(token: str, expected_type: TokenType, settings: Settings) -> UUID:
    try:
        payload = jwt.decode(
            token,
            settings.jwt_secret_key,
            algorithms=[settings.jwt_algorithm],
        )
        if payload.get("type") != expected_type:
            raise AppException(401, "INVALID_TOKEN_TYPE", "令牌类型无效")
        return UUID(str(payload["sub"]))
    except AppException:
        raise
    except (jwt.PyJWTError, KeyError, TypeError, ValueError) as exc:
        raise AppException(401, "INVALID_TOKEN", "登录令牌无效或已过期") from exc


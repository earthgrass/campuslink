from __future__ import annotations

from datetime import UTC, datetime

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.config import Settings
from app.core.exceptions import AppException
from app.core.security import create_token
from app.models.enums import UserStatus
from app.models.user import User
from app.repositories.user import UserRepository
from app.schemas.auth import DevLoginRequest, TokenPair, UserRead


class AuthService:
    def __init__(self, db: Session, settings: Settings) -> None:
        self.db = db
        self.settings = settings
        self.users = UserRepository(db)

    def dev_login(self, payload: DevLoginRequest) -> TokenPair:
        if not self.settings.dev_login_available:
            raise AppException(404, "DEV_LOGIN_DISABLED", "开发环境模拟登录未启用")

        openid = f"dev:{payload.external_id}"
        user = self.users.get_by_openid(openid)
        if user is None:
            user = User(wechat_openid=openid, nickname=payload.nickname)
            try:
                self.users.add(user)
            except IntegrityError as exc:
                self.db.rollback()
                user = self.users.get_by_openid(openid)
                if user is None:
                    raise AppException(409, "LOGIN_CONFLICT", "登录账户创建冲突") from exc
        else:
            user.nickname = payload.nickname

        if user.status in {UserStatus.SUSPENDED, UserStatus.BANNED, UserStatus.DELETED}:
            raise AppException(403, "ACCOUNT_UNAVAILABLE", "账户当前不可登录")

        user.last_login_at = datetime.now(UTC)
        self.db.commit()
        self.db.refresh(user)

        return TokenPair(
            access_token=create_token(user.id, "access", self.settings),
            refresh_token=create_token(user.id, "refresh", self.settings),
            expires_in=self.settings.access_token_expire_minutes * 60,
            user=UserRead.model_validate(user),
        )


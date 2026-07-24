from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from app.models.enums import UserRole, UserStatus, VerificationStatus


class DevLoginRequest(BaseModel):
    external_id: str = Field(min_length=3, max_length=64, pattern=r"^[A-Za-z0-9_-]+$")
    nickname: str = Field(min_length=1, max_length=40)


class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    nickname: str
    avatar_url: str | None
    school_id: UUID | None
    campus_id: UUID | None
    role: UserRole
    status: UserStatus
    verification_status: VerificationStatus
    credit_score: int
    average_rating: Decimal
    created_at: datetime
    last_login_at: datetime | None


class TokenPair(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int
    user: UserRead


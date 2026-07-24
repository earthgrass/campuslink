from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from uuid import UUID

from sqlalchemy import DateTime, Enum, ForeignKey, Integer, Numeric, String, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.base import TimestampMixin, UUIDPrimaryKeyMixin
from app.models.enums import UserRole, UserStatus, VerificationStatus


class User(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "users"

    wechat_openid: Mapped[str] = mapped_column(String(128), unique=True, index=True)
    unionid: Mapped[str | None] = mapped_column(String(128), unique=True)
    nickname: Mapped[str] = mapped_column(String(80))
    avatar_url: Mapped[str | None] = mapped_column(String(500))
    phone: Mapped[str | None] = mapped_column(String(32))
    email: Mapped[str | None] = mapped_column(String(255))
    school_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("schools.id", ondelete="SET NULL"), index=True
    )
    campus_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("campuses.id", ondelete="SET NULL"), index=True
    )
    college_id: Mapped[UUID | None] = mapped_column(Uuid)
    major_id: Mapped[UUID | None] = mapped_column(Uuid)
    enrollment_year: Mapped[int | None] = mapped_column(Integer)
    role: Mapped[UserRole] = mapped_column(
        Enum(UserRole, native_enum=False, length=32), default=UserRole.USER
    )
    status: Mapped[UserStatus] = mapped_column(
        Enum(UserStatus, native_enum=False, length=16), default=UserStatus.ACTIVE
    )
    verification_status: Mapped[VerificationStatus] = mapped_column(
        Enum(VerificationStatus, native_enum=False, length=16),
        default=VerificationStatus.UNVERIFIED,
    )
    credit_score: Mapped[int] = mapped_column(Integer, default=100)
    average_rating: Mapped[Decimal] = mapped_column(Numeric(3, 2), default=Decimal("0.00"))
    completed_order_count: Mapped[int] = mapped_column(Integer, default=0)
    cancelled_order_count: Mapped[int] = mapped_column(Integer, default=0)
    last_login_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    school: Mapped[object | None] = relationship("School", back_populates="users")
    campus: Mapped[object | None] = relationship("Campus", back_populates="users")
    supplies: Mapped[list[object]] = relationship(
        "Supply", back_populates="supplier", cascade="all, delete-orphan"
    )
    demands: Mapped[list[object]] = relationship(
        "Demand", back_populates="requester", cascade="all, delete-orphan"
    )
    responses: Mapped[list[object]] = relationship(
        "Response", back_populates="responder", cascade="all, delete-orphan"
    )
    orders_as_requester: Mapped[list[object]] = relationship(
        "Order", back_populates="requester", foreign_keys="Order.requester_id",
        cascade="all, delete-orphan",
    )
    orders_as_provider: Mapped[list[object]] = relationship(
        "Order", back_populates="provider", foreign_keys="Order.provider_id",
        cascade="all, delete-orphan",
    )


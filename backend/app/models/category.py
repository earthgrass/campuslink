from __future__ import annotations

from decimal import Decimal
from uuid import UUID

from sqlalchemy import Boolean, Enum, ForeignKey, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.base import TimestampMixin, UUIDPrimaryKeyMixin
from app.models.enums import MarketType, RecordStatus, RiskLevel, TransactionMode


class Category(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "categories"

    parent_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("categories.id", ondelete="RESTRICT"), index=True
    )
    code: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    name: Mapped[str] = mapped_column(String(100))
    icon: Mapped[str | None] = mapped_column(String(255))
    market_type: Mapped[MarketType] = mapped_column(
        Enum(MarketType, native_enum=False, length=32)
    )
    transaction_mode: Mapped[TransactionMode] = mapped_column(
        Enum(TransactionMode, native_enum=False, length=16)
    )
    risk_level: Mapped[RiskLevel] = mapped_column(
        Enum(RiskLevel, native_enum=False, length=16), default=RiskLevel.LOW
    )
    requires_review: Mapped[bool] = mapped_column(Boolean, default=False)
    requires_extra_verification: Mapped[bool] = mapped_column(Boolean, default=False)
    max_amount: Mapped[Decimal | None] = mapped_column(Numeric(10, 2))
    daily_publish_limit: Mapped[int] = mapped_column(Integer, default=10)
    status: Mapped[RecordStatus] = mapped_column(
        Enum(RecordStatus, native_enum=False, length=16), default=RecordStatus.ACTIVE
    )

    parent: Mapped[Category | None] = relationship(
        remote_side="Category.id", back_populates="children"
    )
    children: Mapped[list[Category]] = relationship(back_populates="parent")

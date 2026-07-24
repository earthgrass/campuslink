from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING
from uuid import UUID

from sqlalchemy import Boolean, DateTime, Enum, ForeignKey, Integer, Numeric, String, Text, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.base import TimestampMixin, UUIDPrimaryKeyMixin
from app.models.enums import SupplyStatus

if TYPE_CHECKING:
    from app.models.category import Category
    from app.models.school import Campus, School
    from app.models.user import User


class Supply(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "supplies"

    supplier_id: Mapped[UUID] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), index=True
    )
    category_id: Mapped[UUID] = mapped_column(
        ForeignKey("categories.id", ondelete="RESTRICT"), index=True
    )
    school_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("schools.id", ondelete="SET NULL"), index=True
    )
    campus_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("campuses.id", ondelete="SET NULL"), index=True
    )
    title: Mapped[str] = mapped_column(String(200))
    description: Mapped[str | None] = mapped_column(Text)
    price: Mapped[float] = mapped_column(Numeric(10, 2))
    condition: Mapped[str | None] = mapped_column(String(32))
    brand: Mapped[str | None] = mapped_column(String(100))
    model: Mapped[str | None] = mapped_column(String(100))
    original_price: Mapped[float | None] = mapped_column(Numeric(10, 2))
    has_notes: Mapped[bool] = mapped_column(Boolean, default=False)
    has_damage: Mapped[bool] = mapped_column(Boolean, default=False)
    quantity: Mapped[int] = mapped_column(Integer, default=1)
    status: Mapped[SupplyStatus] = mapped_column(
        Enum(SupplyStatus, native_enum=False, length=32),
        default=SupplyStatus.DRAFT,
        index=True,
    )
    published_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    expired_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    supplier: Mapped[User] = relationship("User", back_populates="supplies")
    category: Mapped[Category] = relationship("Category")
    school: Mapped[School | None] = relationship("School")
    campus: Mapped[Campus | None] = relationship("Campus")
    images: Mapped[list[SupplyImage]] = relationship(
        "SupplyImage", back_populates="supply", cascade="all, delete-orphan"
    )
    orders: Mapped[list[Order]] = relationship(
        "Order", back_populates="supply", foreign_keys="Order.supply_id"
    )


class SupplyImage(UUIDPrimaryKeyMixin, Base):
    __tablename__ = "supply_images"

    supply_id: Mapped[UUID] = mapped_column(
        ForeignKey("supplies.id", ondelete="CASCADE"), index=True
    )
    image_url: Mapped[str] = mapped_column(String(500))
    sort_order: Mapped[int] = mapped_column(Integer, default=0)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=__import__("sqlalchemy").func.now()
    )

    supply: Mapped[Supply] = relationship("Supply", back_populates="images")

from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING
from uuid import UUID

from sqlalchemy import DateTime, Enum, ForeignKey, Integer, Numeric, String, Text, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.base import TimestampMixin, UUIDPrimaryKeyMixin
from app.models.enums import DemandStatus, TransactionMode

if TYPE_CHECKING:
    from app.models.category import Category
    from app.models.school import Campus, School
    from app.models.user import User


class Demand(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "demands"

    requester_id: Mapped[UUID] = mapped_column(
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
    isbn: Mapped[str | None] = mapped_column(String(32))
    book_info: Mapped[str | None] = mapped_column(String(500))
    minimum_condition: Mapped[str | None] = mapped_column(String(32))
    budget_min: Mapped[float | None] = mapped_column(Numeric(10, 2))
    budget_max: Mapped[float | None] = mapped_column(Numeric(10, 2))
    transaction_mode: Mapped[TransactionMode] = mapped_column(
        Enum(TransactionMode, native_enum=False, length=32),
        default=TransactionMode.QUOTE,
    )
    status: Mapped[DemandStatus] = mapped_column(
        Enum(DemandStatus, native_enum=False, length=32),
        default=DemandStatus.DRAFT,
        index=True,
    )
    selected_response_id: Mapped[UUID | None] = mapped_column(Uuid)
    deadline_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    published_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    cancelled_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    requester: Mapped[User] = relationship("User", back_populates="demands")
    category: Mapped[Category] = relationship("Category")
    school: Mapped[School | None] = relationship("School")
    campus: Mapped[Campus | None] = relationship("Campus")
    responses: Mapped[list[Response]] = relationship(
        "Response", back_populates="demand", cascade="all, delete-orphan"
    )
    orders: Mapped[list[Order]] = relationship(
        "Order", back_populates="demand", foreign_keys="Order.demand_id"
    )

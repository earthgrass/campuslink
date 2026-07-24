from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING
from uuid import UUID, uuid4

from sqlalchemy import DateTime, Enum, ForeignKey, Numeric, String, Text, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.base import TimestampMixin, UUIDPrimaryKeyMixin
from app.models.enums import OrderStatus, OrderType

if TYPE_CHECKING:
    from app.models.demand import Demand
    from app.models.school import Campus, School
    from app.models.supply import Supply
    from app.models.user import User


class Order(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "orders"

    order_number: Mapped[str] = mapped_column(
        String(32), unique=True, index=True, default=lambda: f"CL{uuid4().hex[:12].upper()}"
    )
    order_type: Mapped[OrderType] = mapped_column(
        Enum(OrderType, native_enum=False, length=32)
    )
    demand_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("demands.id", ondelete="SET NULL"), index=True
    )
    supply_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("supplies.id", ondelete="SET NULL"), index=True
    )
    response_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("responses.id", ondelete="SET NULL")
    )
    requester_id: Mapped[UUID] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), index=True
    )
    provider_id: Mapped[UUID] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), index=True
    )
    school_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("schools.id", ondelete="SET NULL")
    )
    campus_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("campuses.id", ondelete="SET NULL")
    )
    amount: Mapped[float] = mapped_column(Numeric(10, 2))
    status: Mapped[OrderStatus] = mapped_column(
        Enum(OrderStatus, native_enum=False, length=32),
        default=OrderStatus.PENDING_CONFIRMATION,
        index=True,
    )
    deadline_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    cancelled_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    cancelled_by: Mapped[UUID | None] = mapped_column(Uuid)
    cancel_reason: Mapped[str | None] = mapped_column(Text)
    buyer_note: Mapped[str | None] = mapped_column(Text)
    seller_note: Mapped[str | None] = mapped_column(Text)
    dispute_status: Mapped[str | None] = mapped_column(String(32))

    demand: Mapped[Demand | None] = relationship(
        "Demand", back_populates="orders", foreign_keys=[demand_id]
    )
    supply: Mapped[Supply | None] = relationship(
        "Supply", back_populates="orders", foreign_keys=[supply_id]
    )
    requester: Mapped[User] = relationship(
        "User", foreign_keys=[requester_id], back_populates="orders_as_requester"
    )
    provider: Mapped[User] = relationship(
        "User", foreign_keys=[provider_id], back_populates="orders_as_provider"
    )
    school: Mapped[School | None] = relationship("School")
    campus: Mapped[Campus | None] = relationship("Campus")

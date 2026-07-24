from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING
from uuid import UUID

from sqlalchemy import DateTime, Enum, ForeignKey, Index, Numeric, String, Text, Uuid, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.base import TimestampMixin, UUIDPrimaryKeyMixin
from app.models.enums import ResponseStatus

if TYPE_CHECKING:
    from app.models.demand import Demand
    from app.models.supply import Supply
    from app.models.user import User


class Response(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "responses"
    __table_args__ = (
        Index(
            "uq_responses_active_demand_responder",
            "demand_id",
            "responder_id",
            unique=True,
            postgresql_where=text("status IN ('PENDING', 'SELECTED')"),
            sqlite_where=text("status IN ('PENDING', 'SELECTED')"),
        ),
    )

    demand_id: Mapped[UUID] = mapped_column(
        ForeignKey("demands.id", ondelete="CASCADE"), index=True
    )
    responder_id: Mapped[UUID] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), index=True
    )
    supply_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("supplies.id", ondelete="SET NULL")
    )
    quoted_price: Mapped[float | None] = mapped_column(Numeric(10, 2))
    description: Mapped[str | None] = mapped_column(Text)
    estimated_completion_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    status: Mapped[ResponseStatus] = mapped_column(
        Enum(ResponseStatus, native_enum=False, length=16),
        default=ResponseStatus.PENDING,
        index=True,
    )
    selected_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    withdrawn_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    demand: Mapped[Demand] = relationship("Demand", back_populates="responses")
    responder: Mapped[User] = relationship("User", back_populates="responses")
    supply: Mapped[Supply | None] = relationship("Supply")

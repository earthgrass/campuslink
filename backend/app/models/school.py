from __future__ import annotations

from typing import TYPE_CHECKING
from uuid import UUID

from sqlalchemy import Enum, ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.base import TimestampMixin, UUIDPrimaryKeyMixin
from app.models.enums import RecordStatus

if TYPE_CHECKING:
    from app.models.user import User


class School(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "schools"

    code: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    name: Mapped[str] = mapped_column(String(160), unique=True)
    status: Mapped[RecordStatus] = mapped_column(
        Enum(RecordStatus, native_enum=False, length=16), default=RecordStatus.ACTIVE
    )

    campuses: Mapped[list[Campus]] = relationship(
        back_populates="school", cascade="all, delete-orphan"
    )
    users: Mapped[list[User]] = relationship(back_populates="school")


class Campus(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "campuses"
    __table_args__ = (UniqueConstraint("school_id", "code", name="uq_campuses_school_code"),)

    school_id: Mapped[UUID] = mapped_column(
        ForeignKey("schools.id", ondelete="CASCADE"), index=True
    )
    code: Mapped[str] = mapped_column(String(64))
    name: Mapped[str] = mapped_column(String(160))
    address: Mapped[str | None] = mapped_column(String(255))
    status: Mapped[RecordStatus] = mapped_column(
        Enum(RecordStatus, native_enum=False, length=16), default=RecordStatus.ACTIVE
    )

    school: Mapped[School] = relationship(back_populates="campuses")
    users: Mapped[list[User]] = relationship(back_populates="campus")


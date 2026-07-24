from __future__ import annotations

from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.models.response import Response


class ResponseRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_by_id(self, response_id: UUID) -> Response | None:
        return self.db.scalar(
            select(Response)
            .where(Response.id == response_id)
            .options(joinedload(Response.responder), joinedload(Response.supply))
        )

    def get_by_id_for_update(self, response_id: UUID) -> Response | None:
        return self.db.scalar(
            select(Response).where(Response.id == response_id).with_for_update()
        )

    def list_by_demand(self, demand_id: UUID) -> list[Response]:
        return list(
            self.db.scalars(
                select(Response)
                .where(Response.demand_id == demand_id)
                .options(joinedload(Response.responder), joinedload(Response.supply))
                .order_by(Response.created_at.desc())
            ).all()
        )

    def get_active_by_user(self, demand_id: UUID, responder_id: UUID) -> Response | None:
        from app.models.enums import ResponseStatus

        return self.db.scalar(
            select(Response).where(
                Response.demand_id == demand_id,
                Response.responder_id == responder_id,
                Response.status.in_([ResponseStatus.PENDING, ResponseStatus.SELECTED]),
            )
        )

    def add(self, response: Response) -> Response:
        self.db.add(response)
        self.db.flush()
        return response

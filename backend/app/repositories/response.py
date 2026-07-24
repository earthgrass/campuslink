from __future__ import annotations

from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.response import Response


class ResponseRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_by_id(self, response_id: UUID) -> Response | None:
        return self.db.get(Response, response_id)

    def list_by_demand(self, demand_id: UUID) -> list[Response]:
        return list(
            self.db.scalars(
                select(Response)
                .where(Response.demand_id == demand_id)
                .order_by(Response.created_at.desc())
            ).all()
        )

    def add(self, response: Response) -> Response:
        self.db.add(response)
        self.db.flush()
        return response

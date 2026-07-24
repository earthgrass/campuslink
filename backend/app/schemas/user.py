from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, ConfigDict

from app.models.enums import VerificationStatus


class UserSummary(BaseModel):
    id: UUID
    nickname: str
    avatar_url: str | None
    verification_status: VerificationStatus
    average_rating: Decimal
    completed_order_count: int

    model_config = ConfigDict(from_attributes=True)

from uuid import UUID

from pydantic import BaseModel, ConfigDict

from app.models.enums import MarketType, RecordStatus, TransactionMode


class CategoryRead(BaseModel):
    id: UUID
    code: str
    name: str
    icon: str | None
    market_type: MarketType
    transaction_mode: TransactionMode
    status: RecordStatus

    model_config = ConfigDict(from_attributes=True)


class CampusSummary(BaseModel):
    id: UUID
    code: str
    name: str

    model_config = ConfigDict(from_attributes=True)

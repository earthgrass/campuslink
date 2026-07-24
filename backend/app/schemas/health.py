from typing import Literal

from pydantic import BaseModel


class ServiceHealth(BaseModel):
    status: Literal["up", "down"]
    detail: str | None = None


class HealthData(BaseModel):
    status: Literal["healthy", "unhealthy"]
    environment: str
    services: dict[str, ServiceHealth]


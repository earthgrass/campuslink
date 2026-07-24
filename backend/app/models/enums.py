from enum import StrEnum


class UserRole(StrEnum):
    USER = "USER"
    MODERATOR = "MODERATOR"
    ADMIN = "ADMIN"
    SUPER_ADMIN = "SUPER_ADMIN"


class UserStatus(StrEnum):
    ACTIVE = "ACTIVE"
    LIMITED = "LIMITED"
    SUSPENDED = "SUSPENDED"
    BANNED = "BANNED"
    DELETED = "DELETED"


class VerificationStatus(StrEnum):
    UNVERIFIED = "UNVERIFIED"
    PENDING = "PENDING"
    VERIFIED = "VERIFIED"
    REJECTED = "REJECTED"
    EXPIRED = "EXPIRED"


class RecordStatus(StrEnum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"


class MarketType(StrEnum):
    GOODS = "GOODS"
    WANTED_GOODS = "WANTED_GOODS"
    ERRAND = "ERRAND"


class TransactionMode(StrEnum):
    DIRECT = "DIRECT"
    QUOTE = "QUOTE"
    CLAIM = "CLAIM"


class RiskLevel(StrEnum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"


class SupplyStatus(StrEnum):
    DRAFT = "DRAFT"
    PUBLISHED = "PUBLISHED"
    RESERVED = "RESERVED"
    SOLD = "SOLD"
    OFF_SHELF = "OFF_SHELF"
    REJECTED = "REJECTED"
    EXPIRED = "EXPIRED"


class DemandStatus(StrEnum):
    DRAFT = "DRAFT"
    OPEN = "OPEN"
    RESPONDED = "RESPONDED"
    SELECTED = "SELECTED"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"
    EXPIRED = "EXPIRED"


class ResponseStatus(StrEnum):
    PENDING = "PENDING"
    SELECTED = "SELECTED"
    REJECTED = "REJECTED"
    WITHDRAWN = "WITHDRAWN"
    EXPIRED = "EXPIRED"


class OrderStatus(StrEnum):
    PENDING_CONFIRMATION = "PENDING_CONFIRMATION"
    CONFIRMED = "CONFIRMED"
    COMPLETED = "COMPLETED"
    CANCELLED_BY_BUYER = "CANCELLED_BY_BUYER"
    CANCELLED_BY_SELLER = "CANCELLED_BY_SELLER"
    DISPUTED = "DISPUTED"


class OrderType(StrEnum):
    GOODS_TRADE = "GOODS_TRADE"
    WANTED_GOODS_TRADE = "WANTED_GOODS_TRADE"


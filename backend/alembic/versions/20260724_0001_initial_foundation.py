"""Create first-round foundation tables.

Revision ID: 20260724_0001
Revises:
Create Date: 2026-07-24 00:00:00
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "20260724_0001"
down_revision: str | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "schools",
        sa.Column("code", sa.String(length=64), nullable=False),
        sa.Column("name", sa.String(length=160), nullable=False),
        sa.Column("status", sa.String(length=16), nullable=False),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False
        ),
        sa.Column(
            "updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False
        ),
        sa.CheckConstraint("status IN ('ACTIVE', 'INACTIVE')", name="ck_schools_status"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("name"),
    )
    op.create_index(op.f("ix_schools_code"), "schools", ["code"], unique=True)

    op.create_table(
        "categories",
        sa.Column("parent_id", sa.Uuid(), nullable=True),
        sa.Column("code", sa.String(length=64), nullable=False),
        sa.Column("name", sa.String(length=100), nullable=False),
        sa.Column("icon", sa.String(length=255), nullable=True),
        sa.Column("market_type", sa.String(length=32), nullable=False),
        sa.Column("transaction_mode", sa.String(length=16), nullable=False),
        sa.Column("risk_level", sa.String(length=16), nullable=False),
        sa.Column("requires_review", sa.Boolean(), nullable=False),
        sa.Column("requires_extra_verification", sa.Boolean(), nullable=False),
        sa.Column("max_amount", sa.Numeric(precision=10, scale=2), nullable=True),
        sa.Column("daily_publish_limit", sa.Integer(), nullable=False),
        sa.Column("status", sa.String(length=16), nullable=False),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False
        ),
        sa.Column(
            "updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False
        ),
        sa.CheckConstraint(
            "market_type IN ('GOODS', 'WANTED_GOODS', 'ERRAND')",
            name="ck_categories_market_type",
        ),
        sa.CheckConstraint(
            "transaction_mode IN ('DIRECT', 'QUOTE', 'CLAIM')",
            name="ck_categories_transaction_mode",
        ),
        sa.CheckConstraint(
            "risk_level IN ('LOW', 'MEDIUM', 'HIGH')", name="ck_categories_risk_level"
        ),
        sa.CheckConstraint("status IN ('ACTIVE', 'INACTIVE')", name="ck_categories_status"),
        sa.ForeignKeyConstraint(["parent_id"], ["categories.id"], ondelete="RESTRICT"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("ix_categories_code"), "categories", ["code"], unique=True)
    op.create_index(op.f("ix_categories_parent_id"), "categories", ["parent_id"], unique=False)

    op.create_table(
        "campuses",
        sa.Column("school_id", sa.Uuid(), nullable=False),
        sa.Column("code", sa.String(length=64), nullable=False),
        sa.Column("name", sa.String(length=160), nullable=False),
        sa.Column("address", sa.String(length=255), nullable=True),
        sa.Column("status", sa.String(length=16), nullable=False),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False
        ),
        sa.Column(
            "updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False
        ),
        sa.CheckConstraint("status IN ('ACTIVE', 'INACTIVE')", name="ck_campuses_status"),
        sa.ForeignKeyConstraint(["school_id"], ["schools.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("school_id", "code", name="uq_campuses_school_code"),
    )
    op.create_index(op.f("ix_campuses_school_id"), "campuses", ["school_id"], unique=False)

    op.create_table(
        "users",
        sa.Column("wechat_openid", sa.String(length=128), nullable=False),
        sa.Column("unionid", sa.String(length=128), nullable=True),
        sa.Column("nickname", sa.String(length=80), nullable=False),
        sa.Column("avatar_url", sa.String(length=500), nullable=True),
        sa.Column("phone", sa.String(length=32), nullable=True),
        sa.Column("email", sa.String(length=255), nullable=True),
        sa.Column("school_id", sa.Uuid(), nullable=True),
        sa.Column("campus_id", sa.Uuid(), nullable=True),
        sa.Column("college_id", sa.Uuid(), nullable=True),
        sa.Column("major_id", sa.Uuid(), nullable=True),
        sa.Column("enrollment_year", sa.Integer(), nullable=True),
        sa.Column("role", sa.String(length=32), nullable=False),
        sa.Column("status", sa.String(length=16), nullable=False),
        sa.Column("verification_status", sa.String(length=16), nullable=False),
        sa.Column("credit_score", sa.Integer(), nullable=False),
        sa.Column("average_rating", sa.Numeric(precision=3, scale=2), nullable=False),
        sa.Column("completed_order_count", sa.Integer(), nullable=False),
        sa.Column("cancelled_order_count", sa.Integer(), nullable=False),
        sa.Column("last_login_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False
        ),
        sa.Column(
            "updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False
        ),
        sa.CheckConstraint(
            "role IN ('USER', 'MODERATOR', 'ADMIN', 'SUPER_ADMIN')", name="ck_users_role"
        ),
        sa.CheckConstraint(
            "status IN ('ACTIVE', 'LIMITED', 'SUSPENDED', 'BANNED', 'DELETED')",
            name="ck_users_status",
        ),
        sa.CheckConstraint(
            "verification_status IN ('UNVERIFIED', 'PENDING', 'VERIFIED', 'REJECTED', 'EXPIRED')",
            name="ck_users_verification_status",
        ),
        sa.ForeignKeyConstraint(["campus_id"], ["campuses.id"], ondelete="SET NULL"),
        sa.ForeignKeyConstraint(["school_id"], ["schools.id"], ondelete="SET NULL"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("unionid"),
    )
    op.create_index(op.f("ix_users_campus_id"), "users", ["campus_id"], unique=False)
    op.create_index(op.f("ix_users_school_id"), "users", ["school_id"], unique=False)
    op.create_index(op.f("ix_users_wechat_openid"), "users", ["wechat_openid"], unique=True)


def downgrade() -> None:
    op.drop_index(op.f("ix_users_wechat_openid"), table_name="users")
    op.drop_index(op.f("ix_users_school_id"), table_name="users")
    op.drop_index(op.f("ix_users_campus_id"), table_name="users")
    op.drop_table("users")
    op.drop_index(op.f("ix_campuses_school_id"), table_name="campuses")
    op.drop_table("campuses")
    op.drop_index(op.f("ix_categories_parent_id"), table_name="categories")
    op.drop_index(op.f("ix_categories_code"), table_name="categories")
    op.drop_table("categories")
    op.drop_index(op.f("ix_schools_code"), table_name="schools")
    op.drop_table("schools")

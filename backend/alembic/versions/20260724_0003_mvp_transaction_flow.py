"""complete MVP transaction flow invariants

Revision ID: 20260724_0003
Revises: ee1d5acbfb78
Create Date: 2026-07-24
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "20260724_0003"
down_revision: str | None = "ee1d5acbfb78"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.add_column(
        "supplies",
        sa.Column("has_notes", sa.Boolean(), nullable=False, server_default=sa.false()),
    )
    op.add_column(
        "supplies",
        sa.Column("has_damage", sa.Boolean(), nullable=False, server_default=sa.false()),
    )
    op.add_column("demands", sa.Column("isbn", sa.String(length=32), nullable=True))
    op.add_column("demands", sa.Column("book_info", sa.String(length=500), nullable=True))
    op.add_column(
        "demands", sa.Column("minimum_condition", sa.String(length=32), nullable=True)
    )
    op.add_column(
        "orders", sa.Column("idempotency_key", sa.String(length=128), nullable=True)
    )

    # Preserve every row while making any historic duplicate pending responses inactive.
    op.execute(
        """
        WITH ranked AS (
            SELECT id,
                   row_number() OVER (
                       PARTITION BY demand_id, responder_id
                       ORDER BY created_at DESC, id DESC
                   ) AS row_number
            FROM responses
            WHERE status IN ('PENDING', 'SELECTED')
        )
        UPDATE responses
        SET status = 'REJECTED'
        WHERE id IN (SELECT id FROM ranked WHERE row_number > 1)
        """
    )

    op.create_index(
        "uq_responses_active_demand_responder",
        "responses",
        ["demand_id", "responder_id"],
        unique=True,
        postgresql_where=sa.text("status IN ('PENDING', 'SELECTED')"),
    )
    op.create_unique_constraint(
        "uq_orders_requester_idempotency_key",
        "orders",
        ["requester_id", "idempotency_key"],
    )
    op.create_index(
        "uq_orders_active_supply",
        "orders",
        ["supply_id"],
        unique=True,
        postgresql_where=sa.text(
            "supply_id IS NOT NULL "
            "AND status IN ('PENDING_CONFIRMATION', 'CONFIRMED')"
        ),
    )
    op.create_index(
        "uq_orders_demand",
        "orders",
        ["demand_id"],
        unique=True,
        postgresql_where=sa.text("demand_id IS NOT NULL"),
    )
    op.create_index(
        "uq_orders_response",
        "orders",
        ["response_id"],
        unique=True,
        postgresql_where=sa.text("response_id IS NOT NULL"),
    )

    op.create_table(
        "order_status_history",
        sa.Column("order_id", sa.Uuid(), nullable=False),
        sa.Column("from_status", sa.String(length=32), nullable=True),
        sa.Column("to_status", sa.String(length=32), nullable=False),
        sa.Column("changed_by", sa.Uuid(), nullable=False),
        sa.Column("note", sa.String(length=500), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.ForeignKeyConstraint(["changed_by"], ["users.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["order_id"], ["orders.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(
        "ix_order_status_history_order_id",
        "order_status_history",
        ["order_id"],
    )
    op.create_index(
        "ix_order_status_history_changed_by",
        "order_status_history",
        ["changed_by"],
    )

    op.create_table(
        "transaction_notices",
        sa.Column("order_id", sa.Uuid(), nullable=False),
        sa.Column("recipient_id", sa.Uuid(), nullable=False),
        sa.Column("event", sa.String(length=64), nullable=False),
        sa.Column("message", sa.String(length=500), nullable=False),
        sa.Column("read_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.ForeignKeyConstraint(["order_id"], ["orders.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["recipient_id"], ["users.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(
        "ix_transaction_notices_order_id", "transaction_notices", ["order_id"]
    )
    op.create_index(
        "ix_transaction_notices_recipient_id",
        "transaction_notices",
        ["recipient_id"],
    )

    op.alter_column("supplies", "has_notes", server_default=None)
    op.alter_column("supplies", "has_damage", server_default=None)


def downgrade() -> None:
    op.drop_index("ix_transaction_notices_recipient_id", table_name="transaction_notices")
    op.drop_index("ix_transaction_notices_order_id", table_name="transaction_notices")
    op.drop_table("transaction_notices")
    op.drop_index(
        "ix_order_status_history_changed_by", table_name="order_status_history"
    )
    op.drop_index("ix_order_status_history_order_id", table_name="order_status_history")
    op.drop_table("order_status_history")
    op.drop_index("uq_orders_response", table_name="orders")
    op.drop_index("uq_orders_demand", table_name="orders")
    op.drop_index("uq_orders_active_supply", table_name="orders")
    op.drop_constraint(
        "uq_orders_requester_idempotency_key", "orders", type_="unique"
    )
    op.drop_index(
        "uq_responses_active_demand_responder", table_name="responses"
    )
    op.drop_column("orders", "idempotency_key")
    op.drop_column("demands", "minimum_condition")
    op.drop_column("demands", "book_info")
    op.drop_column("demands", "isbn")
    op.drop_column("supplies", "has_damage")
    op.drop_column("supplies", "has_notes")

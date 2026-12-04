"""add trip ownership and itinerary storage

Revision ID: 63e8f481bf04
Revises: d99990f94718
Create Date: 2026-12-04 05:33:57.758097
"""

from collections.abc import Sequence

import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

from alembic import op

revision: str = "63e8f481bf04"
down_revision: str | Sequence[str] | None = "d99990f94718"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""

    op.add_column(
        "trips",
        sa.Column("user_id", sa.Integer(), nullable=True),
    )

    op.add_column(
        "trips",
        sa.Column(
            "itinerary_data",
            postgresql.JSONB(astext_type=sa.Text()),
            nullable=True,
        ),
    )

    op.create_index(
        op.f("ix_trips_user_id"),
        "trips",
        ["user_id"],
        unique=False,
    )

    op.create_foreign_key(
        "fk_trips_user_id_users",
        "trips",
        "users",
        ["user_id"],
        ["id"],
        ondelete="CASCADE",
    )


def downgrade() -> None:
    """Downgrade schema."""

    op.drop_constraint(
        "fk_trips_user_id_users",
        "trips",
        type_="foreignkey",
    )

    op.drop_index(
        op.f("ix_trips_user_id"),
        table_name="trips",
    )

    op.drop_column("trips", "itinerary_data")
    op.drop_column("trips", "user_id")

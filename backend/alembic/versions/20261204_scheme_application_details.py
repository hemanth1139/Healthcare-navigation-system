"""Add portal_url, guidelines_url, verification_status, and how_to_apply to government_schemes.

Revision ID: 20261204_scheme_apply
Revises: 20261004_user_notifications
"""

from alembic import op
import sqlalchemy as sa


revision = "20261204_scheme_apply"
down_revision = "20261004_user_notifications"
branch_labels = None
depends_on = None


def upgrade() -> None:
    bind = op.get_bind()
    inspector = sa.inspect(bind)
    if not inspector.has_table("government_schemes"):
        return

    existing = {col["name"] for col in inspector.get_columns("government_schemes")}
    if "portal_url" not in existing:
        op.add_column("government_schemes", sa.Column("portal_url", sa.Text(), nullable=True))
    if "guidelines_url" not in existing:
        op.add_column("government_schemes", sa.Column("guidelines_url", sa.Text(), nullable=True))
    if "verification_status" not in existing:
        op.add_column("government_schemes", sa.Column("verification_status", sa.String(length=50), nullable=True))
    if "how_to_apply" not in existing:
        op.add_column("government_schemes", sa.Column("how_to_apply", sa.JSON(), nullable=True))


def downgrade() -> None:
    bind = op.get_bind()
    inspector = sa.inspect(bind)
    if not inspector.has_table("government_schemes"):
        return

    existing = {col["name"] for col in inspector.get_columns("government_schemes")}
    for col in ("how_to_apply", "verification_status", "guidelines_url", "portal_url"):
        if col in existing:
            op.drop_column("government_schemes", col)

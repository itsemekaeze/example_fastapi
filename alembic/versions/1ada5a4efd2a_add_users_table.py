"""add users table

Revision ID: 1ada5a4efd2a
Revises: 3f1a6a7cb064
Create Date: 2025-09-30 12:57:39.798510

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '1ada5a4efd2a'
down_revision: Union[str, Sequence[str], None] = '3f1a6a7cb064'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table("users",
                     sa.Column("id", sa.Integer(), nullable=False),
                     sa.Column("email", sa.String(), nullable=False), 
                     sa.Column("password", sa.String(), nullable=False),
                     sa.Column("created_at", sa.TIMESTAMP(timezone=True), server_default=sa.text("now()"), nullable=False),
                     sa.PrimaryKeyConstraint("id"), sa.UniqueConstraint("email")
                     
                    )
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("users")
    pass

"""add cont to posts table

Revision ID: 3f1a6a7cb064
Revises: b39df3a8d543
Create Date: 2025-09-30 12:52:04.037324

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '3f1a6a7cb064'
down_revision: Union[str, Sequence[str], None] = 'b39df3a8d543'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("posts", sa.Column("content", sa.String(), nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("posts", "content")
    pass

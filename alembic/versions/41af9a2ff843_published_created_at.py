"""published_created at

Revision ID: 41af9a2ff843
Revises: 1ada5a4efd2a
Create Date: 2025-10-03 05:31:19.590149

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '41af9a2ff843'
down_revision: Union[str, Sequence[str], None] = '1ada5a4efd2a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("posts", sa.Column("published", sa.String(), nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("posts", "published")
    pass

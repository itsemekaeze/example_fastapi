"""owner

Revision ID: ffc416199897
Revises: 41af9a2ff843
Create Date: 2025-10-05 21:51:05.882842

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ffc416199897'
down_revision: Union[str, Sequence[str], None] = '41af9a2ff843'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # op.add_column("posts", sa.Column("owner_id", sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False))

    op.add_column("posts", sa.Column("owner_id", sa.Integer(), nullable=False))
    op.create_foreign_key(
        "posts_owner_id_fkey",  # constraint name
        "posts",  # source table
        "users",  # target table
        ["owner_id"],  # source columns
        ["id"],  # target columns
        ondelete="CASCADE"
    )
    pass


def downgrade() -> None:
    """Downgrade schema."""
    # op.drop_column("posts", "owner_id")
    op.drop_constraint("posts_owner_id_fkey", "posts", type_="foreignkey")
    op.drop_column("posts", "owner_id")
    pass

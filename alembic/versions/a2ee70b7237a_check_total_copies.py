"""check total_copies

Revision ID: a2ee70b7237a
Revises: 03d043b8c07c
Create Date: 2026-12-29 13:09:10.928095

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a2ee70b7237a'
down_revision: Union[str, Sequence[str], None] = '03d043b8c07c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_check_constraint('zero or more', 'books', 'total_copies >= 0')


def downgrade() -> None:
    op.drop_constraint('zero or more', 'books', type_='check')
"""migrasi awal tabel matkul

Revision ID: c0b8f6c3373e
Revises:
Create Date: 2026-12-08 20:02:36.322087
"""

from typing import Sequence, Union

from alembic import op

revision: str = "c0b8f6c3373e"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass

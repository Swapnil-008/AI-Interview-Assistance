"""remove unique constraint from uploaded_documents

Revision ID: b82fca3f734f
Revises: 3846033587ec
Create Date: 2026-07-25 23:52:32.095242

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b82fca3f734f'
down_revision: Union[str, Sequence[str], None] = '3846033587ec'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.drop_constraint(
        "unique_user_document",
        "uploaded_documents",
        type_="unique",
    )


def downgrade():
    op.create_unique_constraint(
        "unique_user_document",
        "uploaded_documents",
        ["user_id", "document_type"],
    )
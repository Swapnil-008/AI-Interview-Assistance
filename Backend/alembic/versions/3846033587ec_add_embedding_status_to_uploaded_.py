"""add embedding status to uploaded documents

Revision ID: 3846033587ec
Revises: 77f70b64e43d
Create Date: 2026-07-24 11:18:32.269672
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "3846033587ec"
down_revision: Union[str, Sequence[str], None] = "77f70b64e43d"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


embedding_status_enum = sa.Enum(
    "PENDING",
    "COMPLETED",
    "FAILED",
    name="embedding_status",
)


def upgrade() -> None:
    embedding_status_enum.create(op.get_bind(), checkfirst=True)

    op.add_column(
        "uploaded_documents",
        sa.Column(
            "embedding_status",
            embedding_status_enum,
            nullable=False,
            server_default="PENDING",
        ),
    )

    op.alter_column(
        "uploaded_documents",
        "embedding_status",
        server_default=None,
    )


def downgrade() -> None:
    op.drop_column("uploaded_documents", "embedding_status")

    embedding_status_enum.drop(op.get_bind(), checkfirst=True)
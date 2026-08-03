"""create job_analysis table

Revision ID: d4e2a1f09c7b
Revises: b82fca3f734f
Create Date: 2026-08-03 00:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


# revision identifiers, used by Alembic.
revision: str = "d4e2a1f09c7b"
down_revision: Union[str, Sequence[str], None] = "b82fca3f734f"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "job_analysis",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("candidate_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("job_document_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("resume_version", sa.Integer(), nullable=False, server_default="1"),
        sa.Column("job_version", sa.Integer(), nullable=False, server_default="1"),
        sa.Column("evaluation", sa.JSON(), nullable=True),
        sa.Column("resume_suggestions", sa.JSON(), nullable=True),
        sa.Column("interview_questions", sa.JSON(), nullable=True),
        sa.Column("skill_gap", sa.JSON(), nullable=True),
        sa.Column("learning_roadmap", sa.JSON(), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(["candidate_id"], ["users.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(
            ["job_document_id"],
            ["uploaded_documents.id"],
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint(
            "candidate_id",
            "job_document_id",
            name="uq_job_analysis_candidate_document",
        ),
    )


def downgrade() -> None:
    op.drop_table("job_analysis")
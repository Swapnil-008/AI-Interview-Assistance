from uuid import uuid4

from sqlalchemy import DateTime, ForeignKey, JSON, Integer, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import UniqueConstraint

from app.db.base import Base   # FIX: was `from app.db.database import Base`
                                # app/db/database.py does not exist in this project
                                # (only app/db/base.py does). Importing this module
                                # previously raised ModuleNotFoundError, which meant
                                # JobAnalysis could never be imported/registered on
                                # Base.metadata, and every part of the app that relies
                                # on it (JobAnalysisRepository, Alembic migrations,
                                # the caching layer described in the report) was
                                # silently dead.


class JobAnalysis(Base):
    __tablename__ = "job_analysis"
    __table_args__ = (
        UniqueConstraint(
            "candidate_id",
            "job_document_id",
            name="uq_job_analysis_candidate_document",
        ),
    )

    id: Mapped[UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid4,
    )

    candidate_id: Mapped[UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    )

    job_document_id: Mapped[UUID] = mapped_column(
        UUID(as_uuid=True),
        # FIX: was ForeignKey("documents.id") - that table does not exist.
        # UploadedDocument.__tablename__ == "uploaded_documents", so the old FK
        # would fail as soon as a migration tried to create it, meaning
        # job_document_id was never actually guaranteed to reference a real
        # uploaded document.
        ForeignKey("uploaded_documents.id", ondelete="CASCADE"),
        nullable=False,
    )

    resume_version: Mapped[int] = mapped_column(
        Integer,
        default=1,
        nullable=False,
    )

    job_version: Mapped[int] = mapped_column(
        Integer,
        default=1,
        nullable=False,
    )

    evaluation: Mapped[dict | None] = mapped_column(
        JSON,
        nullable=True,
    )

    resume_suggestions: Mapped[dict | None] = mapped_column(
        JSON,
        nullable=True,
    )

    interview_questions: Mapped[dict | None] = mapped_column(
        JSON,
        nullable=True,
    )

    skill_gap: Mapped[dict | None] = mapped_column(
        JSON,
        nullable=True,
    )

    learning_roadmap: Mapped[dict | None] = mapped_column(
        JSON,
        nullable=True,
    )

    created_at: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    updated_at: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )

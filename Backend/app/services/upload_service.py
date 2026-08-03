from __future__ import annotations

import logging
import os
import uuid
from pathlib import Path

import anyio
from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.uploaded_document import (
    UploadedDocument,
    DocumentType,
    EmbeddingStatus,
)
from app.repositories.uploaded_document_repository import (
    UploadedDocumentRepository,
)
from app.services.document_processor import process_pdf

logger = logging.getLogger(__name__)

UPLOAD_DIR = "uploads"

# FIX: nothing previously capped upload size. A user could upload an
# arbitrarily large "pdf" and have it fully buffered into memory
# (`await file.read()`) before any validation happened, which is an easy
# denial-of-service vector (memory exhaustion / disk fill). 20 MB is a
# generous ceiling for a resume/JD/interview-notes PDF.
MAX_UPLOAD_BYTES = 20 * 1024 * 1024


class UploadService:

    def __init__(self, db: Session):
        self.db = db
        self.repo = UploadedDocumentRepository(db)

    async def upload_document(
        self,
        *,
        file,
        user,
        document_type: DocumentType,
    ):
        os.makedirs(UPLOAD_DIR, exist_ok=True)

        # Candidates can have only one Resume and one Interview Notes document.
        # HRs can upload multiple Job Descriptions.
        if (
            user.role.value == "CANDIDATE"
            or document_type != DocumentType.JOB_DESCRIPTION
        ):
            existing = self.repo.get_by_user_and_type(
                user.id,
                document_type,
            )

            if existing:
                if os.path.exists(existing.file_path):
                    os.remove(existing.file_path)
                self.repo.delete(existing)

        # FIX (security - path traversal / arbitrary file write): the
        # original code built the on-disk filename as
        #   f"{user.id}_{document_type.value}_{file.filename}"
        # using the client-supplied filename verbatim. A filename such as
        # "../../../etc/cron.d/evil" (or one containing path separators)
        # would change the effective save location once joined with
        # os.path.join, potentially writing outside UPLOAD_DIR. We now take
        # only the basename of the client filename for *display* purposes,
        # and use a server-generated uuid for the actual on-disk name so
        # user input never determines a filesystem path.
        original_name = Path(file.filename or "upload.pdf").name
        stored_name = f"{user.id}_{document_type.value}_{uuid.uuid4().hex}.pdf"
        file_path = os.path.join(UPLOAD_DIR, stored_name)

        content = await file.read()

        if len(content) > MAX_UPLOAD_BYTES:
            raise HTTPException(
                status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
                detail=(
                    f"File exceeds the {MAX_UPLOAD_BYTES // (1024 * 1024)}MB "
                    "upload limit."
                ),
            )

        if not content:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Uploaded file is empty.",
            )

        # Minimal content sniff: a real PDF starts with "%PDF-". This is not
        # a substitute for a full antivirus/content scan, but it catches the
        # common case of a renamed non-PDF file getting past the
        # extension-only check in the router.
        if not content.startswith(b"%PDF-"):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="File does not appear to be a valid PDF.",
            )

        with open(file_path, "wb") as f:
            f.write(content)

        document = UploadedDocument(
            user_id=user.id,
            document_type=document_type,
            file_name=original_name,
            file_path=file_path,
            embedding_status=EmbeddingStatus.PENDING,
        )

        document = self.repo.create(document)

        try:
            # FIX (event-loop blocking): process_pdf() does synchronous PDF
            # parsing, text splitting, embedding generation, and FAISS
            # save_local() disk I/O - all CPU/IO-bound blocking work. This
            # method is `async def` and was calling process_pdf() directly,
            # which would freeze FastAPI's event loop (and therefore every
            # other concurrent request) for the whole duration of embedding
            # a document. Running it via anyio.to_thread.run_sync moves that
            # work onto a worker thread.
            chunks = await anyio.to_thread.run_sync(
                lambda: process_pdf(
                    file_path=file_path,
                    user_id=user.id,
                    user_role=user.role.value,
                    document_id=document.id,
                    doc_type=document_type.value,
                    file_name=original_name,
                )
            )

            document.embedding_status = EmbeddingStatus.COMPLETED
            self.repo.update(document)

        except Exception:
            logger.exception(
                "Failed to process uploaded document %s for user %s",
                document.id,
                user.id,
            )
            document.embedding_status = EmbeddingStatus.FAILED
            self.repo.update(document)
            raise

        return {
            "filename": original_name,
            "document_type": document_type.value,
            "chunks_processed": chunks,
            "message": "Document uploaded successfully.",
        }

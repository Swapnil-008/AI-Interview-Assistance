from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.uploaded_document import (
    DocumentType,
    UploadedDocument,
)


class UploadedDocumentRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_by_user_and_type(
        self,
        user_id,
        document_type: DocumentType,
    ) -> UploadedDocument | None:

        stmt = (
            select(UploadedDocument)
            .where(
                UploadedDocument.user_id == user_id,
                UploadedDocument.document_type == document_type,
            )
        )

        return self.db.scalar(stmt)

    def create(
        self,
        document: UploadedDocument,
    ) -> UploadedDocument:

        self.db.add(document)
        self.db.commit()
        self.db.refresh(document)

        return document

    def update(
        self,
        document: UploadedDocument,
    ) -> UploadedDocument:

        self.db.commit()
        self.db.refresh(document)

        return document

    def delete(
        self,
        document: UploadedDocument,
    ):

        self.db.delete(document)
        self.db.commit()
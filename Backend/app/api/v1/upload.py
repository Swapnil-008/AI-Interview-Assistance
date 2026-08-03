from __future__ import annotations

from fastapi import (
    APIRouter,
    Depends,
    File,
    Form,
    HTTPException,
    UploadFile,
)
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.uploaded_document import DocumentType
from app.models.user import User
from app.services.upload_service import UploadService
from app.api.deps import get_current_user

router = APIRouter(
    prefix="/api/v1/upload",
    tags=["Upload"],
)


@router.post("")
async def upload_document(
    file: UploadFile = File(...),
    document_type: DocumentType = Form(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported.",
        )

    service = UploadService(db)

    return await service.upload_document(
        file=file,
        user=current_user,
        document_type=document_type,
    )
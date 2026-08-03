from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.user import User
from app.schemas.resume_schema import ResumeImprovementResponse
from app.services.resume_service import ResumeService

router = APIRouter(
    prefix="/api/v1/resume",
    tags=["Resume"],
)


@router.get(
    "/suggestions/{job_document_id}",
    response_model=ResumeImprovementResponse,
)
def generate_resume_suggestions(
    job_document_id: UUID,
    # FIX: see app/api/v1/interview.py - required by the new caching layer,
    # route/response contract is unchanged.
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return ResumeService.generate_resume_suggestions(
        db=db,
        candidate_id=current_user.id,
        job_document_id=job_document_id,
    )

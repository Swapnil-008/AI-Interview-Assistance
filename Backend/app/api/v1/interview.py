from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.user import User
from app.schemas.interview_schema import InterviewQuestionResponse
from app.services.interview_service import InterviewService

router = APIRouter(
    prefix="/api/v1/interview",
    tags=["Interview"],
)

service = InterviewService()


@router.get(
    "/questions/{job_document_id}",
    response_model=InterviewQuestionResponse,
)
def generate_interview_questions(
    job_document_id: UUID,
    # FIX: db session is now required so InterviewService can read/write the
    # cached JobAnalysis row (see EvaluationService.get_or_create_ai_context).
    # This does not change the route, method, or response schema - only an
    # added internal dependency - so no frontend changes are needed.
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return service.generate_interview_questions(
        db=db,
        candidate_id=current_user.id,
        job_document_id=job_document_id,
    )

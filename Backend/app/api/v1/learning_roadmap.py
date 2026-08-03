from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.user import User
from app.schemas.learning_roadmap_schema import LearningRoadmapResponse
from app.services.learning_roadmap_service import LearningRoadmapService

router = APIRouter(
    prefix="/api/v1/learning-roadmap",
    tags=["Learning Roadmap"],
)

service = LearningRoadmapService()


@router.get(
    "/{job_document_id}",
    response_model=LearningRoadmapResponse,
)
def generate_learning_roadmap(
    job_document_id: UUID,
    # FIX: see app/api/v1/interview.py - required by the new caching layer,
    # route/response contract is unchanged.
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return service.generate_learning_roadmap(
        db=db,
        candidate_id=current_user.id,
        job_document_id=job_document_id,
    )

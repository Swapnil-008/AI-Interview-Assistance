from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.user import User
from app.schemas.skill_gap_schema import SkillGapResponse
from app.services.skill_gap_service import SkillGapService

router = APIRouter(
    prefix="/api/v1/skill-gap",
    tags=["Skill Gap"],
)

service = SkillGapService()


@router.get(
    "/{job_document_id}",
    response_model=SkillGapResponse,
)
def generate_skill_gap(
    job_document_id: UUID,
    # FIX: see app/api/v1/interview.py - required by the new caching layer,
    # route/response contract is unchanged.
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return service.generate_skill_gap(
        db=db,
        candidate_id=current_user.id,
        job_document_id=job_document_id,
    )

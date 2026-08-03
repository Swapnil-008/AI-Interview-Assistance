from uuid import UUID

from fastapi import APIRouter, Depends

from app.api.deps import get_current_user
from app.models.user import User
from app.schemas.matching import MatchingResponse
from app.services.matching_service import MatchingService

router = APIRouter(
    prefix="/api/v1/matching",
    tags=["Matching"],
)


@router.get(
    "/jobs",
    response_model=MatchingResponse,
)
def get_matching_jobs(
    current_user: User = Depends(get_current_user),
):
    results = MatchingService.find_matching_jobs(current_user.id)

    return MatchingResponse(
        success=True,
        total_matches=len(results),
        results=results,
    )


# ---------------------------------------------------------------------------
# CRITICAL BUG FIX
#
# `MatchingService.find_matching_candidates` is defined as:
#     find_matching_candidates(document_id: UUID, top_k: int = 5)
# i.e. it needs the *job description document's* id to find resumes that
# match it. The original endpoint called it as:
#     MatchingService.find_matching_candidates(current_user.id)
# passing the logged-in HR user's own user id as `document_id`. Unless an
# HR user's user id ever happens to equal a real job-description document
# id (it never will), `get_all_chunks_for_document()` finds zero chunks and
# the endpoint silently returns an empty match list on every call - the
# "find candidates for my job posting" feature was effectively non-functional.
#
# Fix: require the job_document_id the HR user wants candidates for.
#
# >>> FRONTEND IMPACT <<<
#   Backend file changed: app/api/v1/matching.py
#   Frontend file(s) to update: the HR "find matching candidates" screen's
#     API call (e.g. src/api/matching.ts or similar)
#   Exact change required: GET /api/v1/matching/candidates now requires a
#     `job_document_id` query parameter, e.g.:
#         GET /api/v1/matching/candidates?job_document_id=<uuid>
#     The HR UI must pass the id of the job description being matched
#     against (this is presumably already available wherever the HR user
#     selects/views that job posting).
# ---------------------------------------------------------------------------
@router.get(
    "/candidates",
    response_model=MatchingResponse,
)
def get_matching_candidates(
    job_document_id: UUID,
    current_user: User = Depends(get_current_user),
):
    results = MatchingService.find_matching_candidates(job_document_id)

    return MatchingResponse(
        success=True,
        total_matches=len(results),
        results=results,
    )

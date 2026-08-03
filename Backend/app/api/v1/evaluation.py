from uuid import UUID

from fastapi import APIRouter, Depends, Query

from app.api.deps import get_current_user
from app.models.user import User
from app.schemas.evaluation_schema import DocumentEvaluationListResponse
from app.services.evaluation_service import EvaluationService

router = APIRouter(
    prefix="/api/v1/evaluation",
    tags=["Evaluation"],
)

service = EvaluationService()


# ---------------------------------------------------------------------------
# CRITICAL BUG FIX
#
# The original file defined TWO functions, both named
# `evaluate_matching_candidates`, both decorated with the SAME route and
# method: `@router.get("/candidates/{job_document_id}")`. FastAPI (Starlette
# routing) matches routes in registration order, so the second definition
# could *never* be reached - every request to that path always executed the
# first function's body, no matter which one the caller intended.
#
# On top of that, the first function's *body* did not match its name or its
# path parameter: it called `service.evaluate_matching_jobs(candidate_id=...)`
# ("find jobs that match this candidate") while accepting a `job_document_id`
# path parameter and a `top_k` query parameter that were never used/forwarded.
# The second, shadowed function was the one that actually implemented
# "evaluate candidates for a given job" using `job_document_id` and `top_k`
# correctly.
#
# Net effect in production: calling GET /api/v1/evaluation/candidates/{id}
# silently ignored the id and top_k you passed and always ran the candidate's
# own "which jobs match me" evaluation instead. The genuine
# "which candidates match this job" feature was completely unreachable.
#
# Fix: give the two behaviors two distinct paths so both are reachable, and
# make the first endpoint actually use the top_k it declares.
#
# >>> FRONTEND IMPACT <<<
#   Backend file changed: app/api/v1/evaluation.py
#   Frontend file(s) to update: wherever the evaluation endpoints are called
#     (e.g. src/api/evaluation.ts / evaluationService.js or similar)
#   Exact change required:
#     - "Jobs that match me" (candidate -> jobs) now lives at:
#         GET /api/v1/evaluation/matching-jobs?top_k=5
#       (no path parameter; previously this was incorrectly served from
#       /api/v1/evaluation/candidates/{job_document_id} and ignored the id).
#     - "Candidates that match a job" (HR -> candidates) stays at:
#         GET /api/v1/evaluation/candidates/{job_document_id}?top_k=5
#       but is now the endpoint that actually runs (previously dead code).
#   Any frontend code that called .../candidates/{job_document_id} expecting
#   "jobs matching me" behavior must be repointed to /matching-jobs.
# ---------------------------------------------------------------------------


@router.get(
    "/matching-jobs",
    response_model=DocumentEvaluationListResponse,
)
def evaluate_matching_jobs_for_candidate(
    top_k: int = Query(5, ge=1, le=20),
    current_user: User = Depends(get_current_user),
):
    results = service.evaluate_matching_jobs(
        candidate_id=current_user.id,
        top_k=top_k,
    )

    return DocumentEvaluationListResponse(
        success=True,
        total_results=len(results),
        results=results,
    )


@router.get(
    "/candidates/{job_document_id}",
    response_model=DocumentEvaluationListResponse,
)
def evaluate_matching_candidates_for_job(
    job_document_id: UUID,
    top_k: int = Query(5, ge=1, le=20),
):
    results = service.evaluate_matching_candidates(
        job_id=job_document_id,
        top_k=top_k,
    )

    return DocumentEvaluationListResponse(
        success=True,
        total_results=len(results),
        results=results,
    )

from uuid import UUID

from sqlalchemy.orm import Session

from app.core.llm import structured_llm
from app.models.job_analysis import JobAnalysis
from app.repositories.job_analysis_repository import JobAnalysisRepository
from app.schemas.ai_context_schema import AIContext
from app.prompts.evaluation_prompt import evaluation_prompt
from app.schemas.evaluation_schema import (
    DocumentEvaluationResponse,
    MatchEvaluation,
)
from app.services.matching_service import MatchingService
from app.services.vector_store import (
    get_document_text,
    get_user_document_text,
)


class EvaluationService:
    """
    Responsible for:
        1. Resume <-> Job Description evaluation using the LLM.
        2. Evaluating all matching jobs for a candidate.
        3. Building (and caching) the shared AI context that the
           interview/skill-gap/learning-roadmap/resume-suggestion services
           are built on top of.
    """

    def __init__(self):
        # FIX: reuse the single shared client from app.core.llm instead of
        # constructing a brand-new ChatGroq("llama-3.3-70b-versatile", ...)
        # here. This was a *third* place in the codebase creating its own
        # client with a hardcoded model string that could silently diverge
        # from app/core/llm.py and app/agent/graph.py.
        self.llm = structured_llm.with_structured_output(MatchEvaluation)
        self.chain = evaluation_prompt | self.llm

    def evaluate(
        self,
        *,
        resume_text: str,
        job_description_text: str,
    ) -> MatchEvaluation:
        """
        Evaluate one resume against one job description.
        """
        return self.chain.invoke(
            {
                "resume": resume_text,
                "job_description": job_description_text,
            }
        )

    def _evaluate_document_pair(
        self,
        *,
        resume_text: str,
        job_description_text: str,
    ) -> MatchEvaluation:
        return self.evaluate(
            resume_text=resume_text,
            job_description_text=job_description_text,
        )

    def _build_document_response(
        self,
        *,
        match: dict,
        llm_evaluation: MatchEvaluation,
    ) -> DocumentEvaluationResponse:
        return DocumentEvaluationResponse(
            document_id=UUID(match["document_id"]),
            file_name=match["file_name"],
            semantic_match_score=match["score"],
            evaluation=llm_evaluation,
        )

    def evaluate_matching_jobs(
        self,
        candidate_id: UUID,
        top_k: int = 5,
    ) -> list[DocumentEvaluationResponse]:

        matches = MatchingService.find_matching_jobs(
            user_id=candidate_id,
            top_k=top_k,
        )

        if not matches:
            return []

        resume_text = get_user_document_text(
            user_id=candidate_id,
            doc_type="RESUME",
        )

        if not resume_text:
            return []

        results: list[DocumentEvaluationResponse] = []

        for match in matches:
            jd_text = get_document_text(
                document_id=UUID(match["document_id"]),
                doc_type="JOB_DESCRIPTION",
            )

            if not jd_text:
                continue

            llm_evaluation = self._evaluate_document_pair(
                resume_text=resume_text,
                job_description_text=jd_text,
            )

            results.append(
                self._build_document_response(
                    match=match,
                    llm_evaluation=llm_evaluation,
                )
            )

        return results

    def evaluate_matching_candidates(
        self,
        job_id: UUID,
        top_k: int = 5,
    ) -> list[DocumentEvaluationResponse]:
        """
        Evaluate the top matching candidates for a Job Description.
        """
        matches = MatchingService.find_matching_candidates(
            document_id=job_id,
            top_k=top_k,
        )

        if not matches:
            return []

        job_description_text = get_document_text(
            document_id=job_id,
            doc_type="JOB_DESCRIPTION",
        )

        if not job_description_text:
            return []

        results: list[DocumentEvaluationResponse] = []

        for match in matches:
            resume_text = get_document_text(
                document_id=UUID(match["document_id"]),
                doc_type="RESUME",
            )

            if not resume_text:
                continue

            llm_evaluation = self._evaluate_document_pair(
                resume_text=resume_text,
                job_description_text=job_description_text,
            )

            results.append(
                self._build_document_response(
                    match=match,
                    llm_evaluation=llm_evaluation,
                )
            )

        return results

    # -------------------------------------------------------------------
    # Cached single-pair context
    #
    # FIX (critical, token/cost/latency): app/services/interview_service.py,
    # learning_roadmap_service.py, skill_gap_service.py and resume_service.py
    # each independently called (the old) build_ai_context(), which ran a
    # full evaluation LLM call *every single time*, even though:
    #   - app/models/job_analysis.py + JobAnalysisRepository already exist
    #     specifically to persist this evaluation per (candidate, job) pair,
    #   - the evaluation for a given resume+job pair does not change between
    #     calls unless the underlying documents change.
    # So generating an interview plan, then a roadmap, then a skill gap
    # analysis, then resume suggestions for the same job triggered FIVE
    # evaluation LLM calls (one per downstream feature, all recomputing the
    # identical evaluation) plus their own generation call, instead of ONE
    # evaluation call reused four times. On top of that, job_analysis.py
    # could not even be imported before the fix in this review (see that
    # file), so none of this caching was reachable at all.
    #
    # get_or_create_ai_context() below fixes both: it makes JobAnalysis
    # importable/usable, and reuses a persisted evaluation whenever one
    # already exists for this (candidate_id, job_document_id) pair.
    # -------------------------------------------------------------------
    def get_or_create_ai_context(
        self,
        db: Session,
        *,
        candidate_id: UUID,
        job_document_id: UUID,
    ) -> tuple[AIContext, JobAnalysis]:

        resume_text = get_user_document_text(
            user_id=candidate_id,
            doc_type="RESUME",
        )

        if not resume_text:
            raise ValueError("Resume not found.")

        job_description_text = get_document_text(
            document_id=job_document_id,
            doc_type="JOB_DESCRIPTION",
        )

        if not job_description_text:
            raise ValueError("Job description not found.")

        analysis = JobAnalysisRepository.get_by_job_document(
            db,
            candidate_id=candidate_id,
            job_document_id=job_document_id,
        )

        if analysis is None:
            analysis = JobAnalysisRepository.create(
                db,
                candidate_id=candidate_id,
                job_document_id=job_document_id,
            )

        if analysis.evaluation:
            evaluation = MatchEvaluation.model_validate(analysis.evaluation)
        else:
            evaluation = self.evaluate(
                resume_text=resume_text,
                job_description_text=job_description_text,
            )
            JobAnalysisRepository.save_evaluation(
                db,
                analysis,
                evaluation.model_dump(mode="json"),
            )

        context = AIContext(
            resume_text=resume_text,
            job_description_text=job_description_text,
            evaluation=evaluation,
        )

        return context, analysis

    def build_ai_context(
        self,
        *,
        candidate_id: UUID,
        job_document_id: UUID,
    ) -> AIContext:
        """
        Deprecated: kept only so any remaining direct callers keep working.
        Always recomputes the evaluation - prefer get_or_create_ai_context()
        (used by the interview/roadmap/skill-gap/resume services) which
        caches the evaluation in Postgres via JobAnalysisRepository.
        """
        resume_text = get_user_document_text(
            user_id=candidate_id,
            doc_type="RESUME",
        )

        if not resume_text:
            raise ValueError("Resume not found.")

        job_description_text = get_document_text(
            document_id=job_document_id,
            doc_type="JOB_DESCRIPTION",
        )

        if not job_description_text:
            raise ValueError("Job description not found.")

        evaluation = self.evaluate(
            resume_text=resume_text,
            job_description_text=job_description_text,
        )

        return AIContext(
            resume_text=resume_text,
            job_description_text=job_description_text,
            evaluation=evaluation,
        )

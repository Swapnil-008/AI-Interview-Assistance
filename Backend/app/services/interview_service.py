from uuid import UUID

from sqlalchemy.orm import Session

from app.core.llm import structured_llm
from app.prompts.interview_prompt import INTERVIEW_PROMPT
from app.repositories.job_analysis_repository import JobAnalysisRepository
from app.schemas.interview_schema import InterviewQuestionResponse
from app.services.evaluation_service import EvaluationService
from app.utils.ai_prompt_context import build_prompt_context


class InterviewService:

    def __init__(self):
        # FIX: reuse the shared client (see app/core/llm.py) instead of a
        # separate ChatGroq instantiation.
        self.structured_llm = structured_llm.with_structured_output(
            InterviewQuestionResponse
        )
        self.evaluation_service = EvaluationService()

    def generate_interview_questions(
        self,
        *,
        db: Session,
        candidate_id: UUID,
        job_document_id: UUID,
    ) -> InterviewQuestionResponse:

        # FIX: get_or_create_ai_context reuses a persisted evaluation for
        # this (candidate, job) pair instead of re-running the evaluation
        # LLM call every time this endpoint is hit (see EvaluationService
        # for the full rationale).
        context, analysis = self.evaluation_service.get_or_create_ai_context(
            db,
            candidate_id=candidate_id,
            job_document_id=job_document_id,
        )

        # FIX: if we've already generated interview questions for this exact
        # (candidate, job) pair, return the cached result instead of paying
        # for another structured-output generation call.
        if analysis.interview_questions:
            return InterviewQuestionResponse.model_validate(
                analysis.interview_questions
            )

        prompt = INTERVIEW_PROMPT.format(**build_prompt_context(context))

        result = self.structured_llm.invoke(prompt)

        JobAnalysisRepository.save_interview_questions(
            db,
            analysis,
            result.model_dump(mode="json"),
        )

        return result

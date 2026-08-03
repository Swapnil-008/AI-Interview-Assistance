from uuid import UUID

from sqlalchemy.orm import Session

from app.core.llm import structured_llm
from app.prompts.resume_prompt import RESUME_IMPROVEMENT_PROMPT
from app.repositories.job_analysis_repository import JobAnalysisRepository
from app.schemas.resume_schema import ResumeImprovementResponse
from app.services.evaluation_service import EvaluationService
from app.utils.ai_prompt_context import build_prompt_context


class ResumeService:

    @staticmethod
    def generate_resume_suggestions(
        *,
        db: Session,
        candidate_id: UUID,
        job_document_id: UUID,
    ) -> ResumeImprovementResponse:

        evaluation_service = EvaluationService()

        context, analysis = evaluation_service.get_or_create_ai_context(
            db,
            candidate_id=candidate_id,
            job_document_id=job_document_id,
        )

        if analysis.resume_suggestions:
            return ResumeImprovementResponse.model_validate(
                analysis.resume_suggestions
            )

        response_llm = structured_llm.with_structured_output(
            ResumeImprovementResponse
        )

        prompt = RESUME_IMPROVEMENT_PROMPT.format(
            **build_prompt_context(context)
        )

        result = response_llm.invoke(prompt)

        JobAnalysisRepository.save_resume_suggestions(
            db,
            analysis,
            result.model_dump(mode="json"),
        )

        return result

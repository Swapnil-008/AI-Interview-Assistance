from uuid import UUID

from sqlalchemy.orm import Session

from app.core.llm import structured_llm
from app.prompts.learning_roadmap_prompt import LEARNING_ROADMAP_PROMPT
from app.repositories.job_analysis_repository import JobAnalysisRepository
from app.schemas.learning_roadmap_schema import LearningRoadmapResponse
from app.services.evaluation_service import EvaluationService
from app.utils.ai_prompt_context import build_prompt_context


class LearningRoadmapService:

    def __init__(self):
        self.structured_llm = structured_llm.with_structured_output(
            LearningRoadmapResponse
        )
        self.evaluation_service = EvaluationService()

    def generate_learning_roadmap(
        self,
        *,
        db: Session,
        candidate_id: UUID,
        job_document_id: UUID,
    ) -> LearningRoadmapResponse:

        context, analysis = self.evaluation_service.get_or_create_ai_context(
            db,
            candidate_id=candidate_id,
            job_document_id=job_document_id,
        )

        if analysis.learning_roadmap:
            return LearningRoadmapResponse.model_validate(
                analysis.learning_roadmap
            )

        prompt = LEARNING_ROADMAP_PROMPT.format(**build_prompt_context(context))

        result = self.structured_llm.invoke(prompt)

        JobAnalysisRepository.save_learning_roadmap(
            db,
            analysis,
            result.model_dump(mode="json"),
        )

        return result

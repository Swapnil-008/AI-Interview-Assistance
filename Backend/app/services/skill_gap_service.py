from uuid import UUID

from sqlalchemy.orm import Session

from app.core.llm import structured_llm
from app.prompts.skill_gap_prompt import SKILL_GAP_PROMPT
from app.repositories.job_analysis_repository import JobAnalysisRepository
from app.schemas.skill_gap_schema import SkillGapResponse
from app.services.evaluation_service import EvaluationService
from app.utils.ai_prompt_context import build_prompt_context

class SkillGapService:
    def __init__(self):
        self.structured_llm = structured_llm.with_structured_output(SkillGapResponse)
        self.evaluation_service = EvaluationService()

    def generate_skill_gap(
        self,
        *,
        db: Session,
        candidate_id: UUID,
        job_document_id: UUID,
    ) -> SkillGapResponse:

        context, analysis = self.evaluation_service.get_or_create_ai_context(
            db,
            candidate_id=candidate_id,
            job_document_id=job_document_id,
        )

        if analysis.skill_gap:
            return SkillGapResponse.model_validate(analysis.skill_gap)

        prompt = SKILL_GAP_PROMPT.format(**build_prompt_context(context))

        result = self.structured_llm.invoke(prompt)

        JobAnalysisRepository.save_skill_gap(
            db,
            analysis,
            result.model_dump(mode="json"),
        )

        return result

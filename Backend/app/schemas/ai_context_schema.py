from pydantic import BaseModel

from app.schemas.evaluation_schema import MatchEvaluation


class AIContext(BaseModel):
    resume_text: str
    job_description_text: str
    evaluation: MatchEvaluation
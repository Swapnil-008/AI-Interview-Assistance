from uuid import UUID

from pydantic import BaseModel, Field


class MatchEvaluation(BaseModel):
    """
    Detailed AI evaluation of a candidate against a Job Description.
    """

    overall_fit: str = Field(
        description="Strong Match, Good Match, Weak Match or Poor Match."
    )

    match_score: int = Field(
        ge=0,
        le=100,
        description="Overall AI match score."
    )

    recommendation: str = Field(
        description="Final hiring recommendation."
    )

    confidence: int = Field(
        ge=0,
        le=100,
        description="AI confidence in this evaluation."
    )

    # ---------- Skills ----------

    matching_skills: list[str] = Field(default_factory=list)

    missing_skills: list[str] = Field(default_factory=list)

    # ---------- Candidate Analysis ----------

    strengths: list[str] = Field(default_factory=list)

    improvement_areas: list[str] = Field(default_factory=list)

    # ---------- Future Features ----------

    interview_focus_topics: list[str] = Field(
        default_factory=list,
        description="Topics the interviewer should focus on."
    )

    resume_improvement_suggestions: list[str] = Field(
        default_factory=list,
        description="Concrete resume improvements."
    )

    summary: str = Field(
        description="Short explanation supporting the evaluation."
    )


class DocumentEvaluationResponse(BaseModel):
    """
    Evaluation of a matched document.
    Can represent either:
        - Job Description (Candidate → Jobs)
        - Resume (HR → Candidates)
    """

    document_id: UUID

    file_name: str

    semantic_match_score: float = Field(
        description="Similarity score returned by semantic matching."
    )

    evaluation: MatchEvaluation


class DocumentEvaluationListResponse(BaseModel):
    success: bool

    total_results: int

    results: list[DocumentEvaluationResponse]
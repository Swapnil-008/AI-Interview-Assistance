from pydantic import BaseModel, Field


class LearningPriority(BaseModel):
    skill: str = Field(
        ...,
        description="Name of the skill that should be learned."
    )

    priority: str = Field(
        ...,
        description="Priority level: High, Medium, or Low."
    )

    reason: str = Field(
        ...,
        description="Reason why learning this skill is important."
    )


class SkillGapResponse(BaseModel):
    overall_gap: str = Field(
        ...,
        description="Overall assessment of the candidate's skill gap."
    )

    matched_skills: list[str] = Field(
        ...,
        description="Skills already matching the job requirements."
    )

    missing_skills: list[str] = Field(
        ...,
        description="Skills missing from the candidate's profile."
    )

    learning_priorities: list[LearningPriority] = Field(
        ...,
        description="Prioritized learning recommendations."
    )

    summary: str = Field(
        ...,
        description="Short summary of the overall skill gap analysis."
    )
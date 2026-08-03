from pydantic import BaseModel, Field


class ResumeSuggestion(BaseModel):
    title: str = Field(
        ...,
        description="Short title describing the improvement."
    )

    description: str = Field(
        ...,
        description="Detailed explanation of the suggested improvement."
    )

    priority: str = Field(
        ...,
        description="Priority level: High, Medium, or Low."
    )


class ResumeImprovementResponse(BaseModel):
    overall_feedback: str = Field(
        ...,
        description="Overall assessment of the candidate's resume."
    )

    improvements: list[ResumeSuggestion] = Field(
        ...,
        description="List of actionable resume improvement suggestions."
    )
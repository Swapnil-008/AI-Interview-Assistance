from pydantic import BaseModel, Field


class InterviewQuestion(BaseModel):
    question: str = Field(
        ...,
        description="Interview question."
    )

    reason: str = Field(
        ...,
        description="Why this question is being asked."
    )

    difficulty: str = Field(
        ...,
        description="Easy, Medium, or Hard."
    )


class InterviewSection(BaseModel):
    title: str = Field(
        ...,
        description="Category of interview questions."
    )

    questions: list[InterviewQuestion]


class InterviewQuestionResponse(BaseModel):
    interview_summary: str = Field(
        ...,
        description="Overall interview assessment."
    )

    sections: list[InterviewSection]
from pydantic import BaseModel, Field


class RoadmapStep(BaseModel):
    title: str = Field(
        ...,
        description="Title of the learning step."
    )

    duration: str = Field(
        ...,
        description="Estimated duration (e.g., 1 Week, 2 Weeks)."
    )

    topics: list[str] = Field(
        ...,
        description="Topics to learn."
    )

    outcome: str = Field(
        ...,
        description="Expected outcome after completing this step."
    )


class LearningRoadmapResponse(BaseModel):
    overview: str = Field(
        ...,
        description="Overall roadmap overview."
    )

    total_duration: str = Field(
        ...,
        description="Estimated total learning duration."
    )

    roadmap: list[RoadmapStep] = Field(
        ...,
        description="Step-by-step learning roadmap."
    )

    final_goal: str = Field(
        ...,
        description="Expected outcome after completing the roadmap."
    )
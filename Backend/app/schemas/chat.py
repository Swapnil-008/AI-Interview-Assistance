from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=1,
        max_length=2000,
    )

    doc_type: str = Field(
        ...,
        description="Document type to query",
    )

class ChatResponse(BaseModel):
    answer: str
    route_taken: str
from pydantic import BaseModel
from typing import List


class MatchingResult(BaseModel):
    document_id: str
    user_id: str
    file_name: str
    score: float
    best_similarity: float
    average_similarity: float
    resume_coverage: float
    matched_chunks: int


class MatchingResponse(BaseModel):
    success: bool
    total_matches: int
    results: List[MatchingResult]
from __future__ import annotations

from pydantic import BaseModel


class UploadResponse(BaseModel):
    filename: str
    document_type: str
    chunks_processed: int
    message: str
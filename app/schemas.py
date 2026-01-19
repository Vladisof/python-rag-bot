from typing import List, Optional
from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    status: str = "healthy"
    document_count: int = 0
    collection_name: str = ""


class IngestRequest(BaseModel):
    force_reload: bool = Field(default=False)


class IngestResponse(BaseModel):
    status: str
    documents_processed: int
    chunks_created: int
    message: str


class ChatRequest(BaseModel):
    question: str = Field(..., min_length=1)
    top_k: int = Field(default=4, ge=1, le=10)


class SourceInfo(BaseModel):
    document: str
    chunk_id: str


class ChatResponse(BaseModel):
    answer: str
    sources: List[SourceInfo]


class RetrievedChunk(BaseModel):
    text: str
    document: str
    chunk_id: str
    score: float


class ErrorResponse(BaseModel):
    error: str
    detail: Optional[str] = None

from typing import List, Dict, Any

from app.rag.vectorstore import VectorStoreService
from app.schemas import RetrievedChunk


class RetrievalService:
    def __init__(self, vector_store: VectorStoreService = None):
        self.vector_store = vector_store or VectorStoreService()

    def retrieve(self, query: str, top_k: int = 4) -> List[RetrievedChunk]:
        results = self.vector_store.similarity_search(query, top_k)
        chunks = []
        for result in results:
            chunks.append(RetrievedChunk(
                text=result["text"],
                document=result["document"],
                chunk_id=result["chunk_id"],
                score=result["score"]
            ))
        return chunks

    def retrieve_with_threshold(self, query: str, top_k: int = 4, min_score: float = 0.3) -> List[RetrievedChunk]:
        chunks = self.retrieve(query, top_k)
        return [chunk for chunk in chunks if chunk.score >= min_score]

    def format_context(self, chunks: List[RetrievedChunk]) -> str:
        if not chunks:
            return "No relevant information found in the knowledge base."

        context_parts = []
        for i, chunk in enumerate(chunks, 1):
            context_parts.append(
                f"[Source {i}: {chunk.document}]\n{chunk.text}"
            )

        return "\n\n---\n\n".join(context_parts)

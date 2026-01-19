from typing import List, Tuple

from app.rag.vectorstore import VectorStoreService
from app.rag.retrieval import RetrievalService
from app.rag.prompt import build_rag_prompt
from app.rag.llm import LLMService
from app.rag.ingest import DocumentIngestor
from app.schemas import ChatResponse, SourceInfo, RetrievedChunk


class RAGChatbot:
    """RAG chatbot implementation."""

    def __init__(self):
        self.vector_store = VectorStoreService()
        self.retrieval = RetrievalService(self.vector_store)
        self.llm = LLMService()
        self.ingestor = DocumentIngestor()

    def ingest_knowledge_base(self, force_reload: bool = False) -> Tuple[int, int]:
        """Load documents into vector store."""
        if force_reload:
            self.vector_store.delete_collection()

        # Load and chunk documents
        chunks = self.ingestor.ingest_all()

        if not chunks:
            return 0, 0

        # Get document count
        documents = self.ingestor.load_documents()

        # Add to vector store
        self.vector_store.add_chunks(chunks)

        return len(documents), len(chunks)

    def chat(self, question: str, top_k: int = 4) -> ChatResponse:
        """Process question and return response."""
        chunks = self.retrieval.retrieve(question, top_k)
        context = self.retrieval.format_context(chunks)
        messages = build_rag_prompt(context, question)
        answer = self.llm.generate_response(messages)

        sources = [
            SourceInfo(document=chunk.document, chunk_id=chunk.chunk_id)
            for chunk in chunks
        ]
        return ChatResponse(answer=answer, sources=sources)

    def chat_with_details(self, question: str, top_k: int = 4) -> Tuple[ChatResponse, List[RetrievedChunk]]:
        """Process question and return response with chunk details."""
        chunks = self.retrieval.retrieve(question, top_k)
        context = self.retrieval.format_context(chunks)
        messages = build_rag_prompt(context, question)
        answer = self.llm.generate_response(messages)

        sources = [
            SourceInfo(document=chunk.document, chunk_id=chunk.chunk_id)
            for chunk in chunks
        ]
        response = ChatResponse(answer=answer, sources=sources)
        return response, chunks

    def is_knowledge_base_loaded(self) -> bool:
        return self.vector_store.collection_exists()

    def get_document_count(self) -> int:
        return self.vector_store.get_document_count()

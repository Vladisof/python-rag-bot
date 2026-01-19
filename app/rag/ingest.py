import os
from typing import List, Dict, Any
from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.config import get_settings


class DocumentChunk:
    def __init__(self, text: str, document_name: str, chunk_id: str):
        self.text = text
        self.document_name = document_name
        self.chunk_id = chunk_id

    def to_dict(self) -> Dict[str, Any]:
        return {
            "text": self.text,
            "document_name": self.document_name,
            "chunk_id": self.chunk_id
        }


class DocumentIngestor:
    SUPPORTED_EXTENSIONS = {".md", ".txt"}

    def __init__(self, knowledge_base_path: str = None):
        settings = get_settings()
        self.knowledge_base_path = knowledge_base_path or settings.knowledge_base_path
        self.chunk_size = settings.chunk_size
        self.chunk_overlap = settings.chunk_overlap

        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=self.chunk_size,
            chunk_overlap=self.chunk_overlap,
            length_function=len,
            separators=["\n\n", "\n", ". ", " ", ""]
        )

    def load_documents(self) -> List[Dict[str, str]]:
        documents = []
        kb_path = Path(self.knowledge_base_path)

        if not kb_path.exists():
            raise FileNotFoundError(f"Knowledge base path not found: {self.knowledge_base_path}")

        for file_path in kb_path.iterdir():
            if file_path.is_file() and file_path.suffix.lower() in self.SUPPORTED_EXTENSIONS:
                try:
                    with open(file_path, "r", encoding="utf-8") as f:
                        content = f.read()
                    documents.append({"name": file_path.name, "content": content})
                except Exception as e:
                    print(f"Error reading file {file_path}: {e}")

        return documents

    def chunk_document(self, document: Dict[str, str]) -> List[DocumentChunk]:
        chunks = []
        doc_name = document["name"]
        content = document["content"]
        text_chunks = self.text_splitter.split_text(content)

        for i, chunk_text in enumerate(text_chunks):
            chunk_id = f"{doc_name}_chunk_{i}"
            chunks.append(DocumentChunk(
                text=chunk_text,
                document_name=doc_name,
                chunk_id=chunk_id
            ))

        return chunks

    def ingest_all(self) -> List[DocumentChunk]:
        """Load and chunk all documents from the knowledge base.

        Returns:
            List of all document chunks.
        """
        all_chunks = []
        documents = self.load_documents()

        for doc in documents:
            chunks = self.chunk_document(doc)
            all_chunks.extend(chunks)

        return all_chunks

    def get_stats(self) -> Dict[str, int]:
        """Get statistics about the knowledge base.

        Returns:
            Dictionary with document and chunk counts.
        """
        documents = self.load_documents()
        total_chunks = 0

        for doc in documents:
            chunks = self.chunk_document(doc)
            total_chunks += len(chunks)

        return {
            "documents": len(documents),
            "chunks": total_chunks
        }

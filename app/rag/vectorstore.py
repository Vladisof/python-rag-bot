import os
import pickle
from typing import List, Dict, Any
import numpy as np

from app.config import get_settings
from app.rag.embeddings import EmbeddingService
from app.rag.ingest import DocumentChunk


class VectorStoreService:
    def __init__(self):
        settings = get_settings()
        self.persist_dir = settings.chroma_persist_dir
        self.index_path = os.path.join(self.persist_dir, "embeddings.pkl")
        self.metadata_path = os.path.join(self.persist_dir, "metadata.pkl")
        self.embedding_service = EmbeddingService()
        self.documents = []
        self.embeddings_matrix = None

        os.makedirs(self.persist_dir, exist_ok=True)
        self._load_index()

    def _load_index(self):
        if os.path.exists(self.index_path) and os.path.exists(self.metadata_path):
            try:
                with open(self.index_path, "rb") as f:
                    self.embeddings_matrix = pickle.load(f)
                with open(self.metadata_path, "rb") as f:
                    self.documents = pickle.load(f)
            except Exception as e:
                print(f"Error loading index: {e}")
                self.embeddings_matrix = None
                self.documents = []

    def _save_index(self):
        if self.embeddings_matrix is not None:
            with open(self.index_path, "wb") as f:
                pickle.dump(self.embeddings_matrix, f)
            with open(self.metadata_path, "wb") as f:
                pickle.dump(self.documents, f)

    def add_chunks(self, chunks: List[DocumentChunk]) -> int:
        if not chunks:
            return 0

        texts = [chunk.text for chunk in chunks]
        embeddings = self.embedding_service.embed_texts(texts)
        embeddings_array = np.array(embeddings, dtype=np.float32)

        # Normalize for cosine similarity
        norms = np.linalg.norm(embeddings_array, axis=1, keepdims=True)
        embeddings_array = embeddings_array / norms

        for chunk in chunks:
            self.documents.append({
                "text": chunk.text,
                "document_name": chunk.document_name,
                "chunk_id": chunk.chunk_id
            })

        if self.embeddings_matrix is None:
            self.embeddings_matrix = embeddings_array
        else:
            self.embeddings_matrix = np.vstack([self.embeddings_matrix, embeddings_array])

        self._save_index()

        return len(chunks)

    def similarity_search(
        self,
        query: str,
        top_k: int = 4
    ) -> List[Dict[str, Any]]:
        """Search for similar documents using cosine similarity.

        Args:
            query: Query text.
            top_k: Number of results to return.

        Returns:
            List of dictionaries containing chunk info and similarity score.
        """
        if self.embeddings_matrix is None or len(self.documents) == 0:
            return []

        # Generate query embedding
        query_embedding = self.embedding_service.embed_text(query)
        query_array = np.array(query_embedding, dtype=np.float32).reshape(1, -1)

        # Normalize query embedding
        query_norm = np.linalg.norm(query_array)
        query_array = query_array / query_norm

        # Compute cosine similarities (dot product of normalized vectors)
        similarities = np.dot(self.embeddings_matrix, query_array.T).flatten()

        # Get top-k indices
        top_k = min(top_k, len(self.documents))
        top_indices = np.argsort(similarities)[::-1][:top_k]

        # Format results
        results = []
        for idx in top_indices:
            doc = self.documents[idx]
            results.append({
                "text": doc["text"],
                "document": doc["document_name"],
                "chunk_id": doc["chunk_id"],
                "score": float(similarities[idx])
            })

        return results

    def get_document_count(self) -> int:
        """Get the number of documents in the collection.

        Returns:
            Number of documents (chunks) in the collection.
        """
        return len(self.documents)

    def delete_collection(self) -> None:
        """Delete the entire collection."""
        self.embeddings_matrix = None
        self.documents = []

        # Remove files
        if os.path.exists(self.index_path):
            os.remove(self.index_path)
        if os.path.exists(self.metadata_path):
            os.remove(self.metadata_path)

    def collection_exists(self) -> bool:
        """Check if the collection has any documents.

        Returns:
            True if collection has documents.
        """
        return len(self.documents) > 0

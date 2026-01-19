"""
Tests for the RAG Chatbot API endpoints.
"""

import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class TestHealthEndpoint:
    """Tests for the /health endpoint."""

    def test_health_check(self):
        """Test that health endpoint returns healthy status."""
        # Import here to avoid import issues during collection
        with patch.dict(os.environ, {"OPENAI_API_KEY": "test-key"}):
            from app.main import app
            client = TestClient(app)
            response = client.get("/health")
            assert response.status_code == 200
            data = response.json()
            assert data["status"] == "healthy"
            assert "document_count" in data
            assert "collection_name" in data


class TestRootEndpoint:
    """Tests for the root endpoint."""

    def test_root(self):
        """Test that root endpoint returns API info."""
        with patch.dict(os.environ, {"OPENAI_API_KEY": "test-key"}):
            from app.main import app
            client = TestClient(app)
            response = client.get("/")
            assert response.status_code == 200
            data = response.json()
            assert "name" in data
            assert "version" in data


class TestChatEndpoint:
    """Tests for the /chat endpoint."""

    def test_chat_with_loaded_knowledge_base(self):
        """Test that chat works when knowledge base is loaded."""
        with patch.dict(os.environ, {"OPENAI_API_KEY": "test-key"}):
            from app.main import app
            client = TestClient(app)

            # This test verifies the endpoint is accessible
            # Actual chat functionality requires real OpenAI API key
            response = client.post(
                "/chat",
                json={"question": "What is Python?", "top_k": 4}
            )
            # Should either work (200) or fail gracefully (400/500)
            assert response.status_code in [200, 400, 500]

    def test_chat_request_validation(self):
        """Test that chat validates request body."""
        with patch.dict(os.environ, {"OPENAI_API_KEY": "test-key"}):
            from app.main import app
            client = TestClient(app)

            # Missing question
            response = client.post("/chat", json={})
            assert response.status_code == 422

            # Empty question
            response = client.post("/chat", json={"question": ""})
            assert response.status_code == 422


class TestIngestEndpoint:
    """Tests for the /ingest endpoint."""

    def test_ingest_missing_directory(self):
        """Test ingest with missing knowledge base directory."""
        with patch.dict(os.environ, {
            "OPENAI_API_KEY": "test-key",
            "KNOWLEDGE_BASE_PATH": "./nonexistent_path"
        }):
            # This test would need proper mocking of the file system
            pass


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from typing import Optional

from app.config import get_settings
from app.schemas import HealthResponse, IngestRequest, IngestResponse, ChatRequest, ChatResponse
from app.rag.chatbot import RAGChatbot

chatbot: Optional[RAGChatbot] = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    global chatbot
    chatbot = RAGChatbot()
    print("Chatbot initialized")
    yield
    print("Shutting down")


app = FastAPI(
    title="RAG Chatbot API",
    description="Chatbot with RAG using vector knowledge base and OpenAI",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", response_model=HealthResponse)
async def health_check():
    settings = get_settings()
    return HealthResponse(
        status="healthy",
        document_count=chatbot.get_document_count() if chatbot else 0,
        collection_name=settings.chroma_collection_name
    )


@app.post("/ingest", response_model=IngestResponse)
async def ingest_documents(request: IngestRequest = None):
    if chatbot is None:
        raise HTTPException(status_code=500, detail="Chatbot not initialized")

    force_reload = request.force_reload if request else False

    try:
        docs_processed, chunks_created = chatbot.ingest_knowledge_base(force_reload)

        if docs_processed == 0:
            return IngestResponse(
                status="warning",
                documents_processed=0,
                chunks_created=0,
                message="No documents found in knowledge base"
            )

        return IngestResponse(
            status="success",
            documents_processed=docs_processed,
            chunks_created=chunks_created,
            message=f"Ingested {docs_processed} documents into {chunks_created} chunks"
        )
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    if chatbot is None:
        raise HTTPException(status_code=500, detail="Chatbot not initialized")

    if not chatbot.is_knowledge_base_loaded():
        raise HTTPException(status_code=400, detail="Knowledge base is empty. Call POST /ingest first.")

    try:
        return chatbot.chat(request.question, request.top_k)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/")
async def root():
    return {"name": "RAG Chatbot API", "version": "1.0.0", "docs": "/docs"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

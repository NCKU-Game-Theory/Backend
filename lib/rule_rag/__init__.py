# Backend/lib/rule-rag/__init__.py

# Export the core classes and config for easier access from the package top-level.

from .service import RAGService
from .db_manager import VectorDBManager
from .embedding import EmbeddingModel
from .reranker import CrossEncoderModel
from .llm_client import LLMClient
from .ingestion_service import DataIngestionService
from .config import RAG_DOC_FILENAME
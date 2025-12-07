# lib/rule-rag/config.py

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# --- Model and Service Configuration ---
EMBEDDING_MODEL_NAME = "BAAI/bge-base-en-v1.5"
CROSS_ENCODER_MODEL_NAME = 'cross-encoder/mmarco-mMiniLMv2-L12-H384-v1'
LLM_MODEL_NAME = "gemini-2.5-flash"

# --- RAG Parameters ---
RETRIEVAL_K = 5  # Number of chunks retrieved initially
RERANK_K = 3     # Number of chunks kept after re-ranking

# --- ChromaDB Configuration ---
CHROMA_COLLECTION_NAME = "game_theory_rules"
RAG_DOC_FILENAME = "RAG_RULES.md"
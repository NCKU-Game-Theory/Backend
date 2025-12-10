# lib/rule-rag/embedding.py

from sentence_transformers import SentenceTransformer
from typing import List
from lib.rule_rag.config import EMBEDDING_MODEL_NAME

class EmbeddingModel:
    """Singleton wrapper for the SentenceTransformer model."""
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            print(f"Loading Embedding Model: {EMBEDDING_MODEL_NAME}...")
            cls._instance = super(EmbeddingModel, cls).__new__(cls)
            # Actual model loading
            cls._instance.model = SentenceTransformer(EMBEDDING_MODEL_NAME)
        return cls._instance

    def embed(self, text: str) -> List[float]:
        """Computes the embedding vector for the given text."""
        # Use normalization
        embedding = self.model.encode(text, normalize_embeddings=True)
        return embedding.tolist()
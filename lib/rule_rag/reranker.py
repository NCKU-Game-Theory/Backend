# lib/rule-rag/reranker.py

from sentence_transformers import CrossEncoder
from typing import List, Tuple
from lib.rule_rag.config import CROSS_ENCODER_MODEL_NAME

class CrossEncoderModel:
    """Singleton wrapper for the Cross-Encoder model."""
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            print(f"Loading Cross-Encoder Model: {CROSS_ENCODER_MODEL_NAME}...")
            cls._instance = super(CrossEncoderModel, cls).__new__(cls)
            # Actual model loading
            cls._instance.model = CrossEncoder(CROSS_ENCODER_MODEL_NAME)
        return cls._instance

    def rerank(self, query: str, retrieved_chunks: List[str], top_k: int) -> List[str]:
        """
        Re-ranks retrieved chunks based on their relevance score to the query, 
        returning the top_k most relevant chunks.
        """
        pairs = [(query, chunk) for chunk in retrieved_chunks]
        scores = self.model.predict(pairs)

        # Pair chunks with scores and sort in descending order
        scored_chunks: List[Tuple[str, float]] = list(zip(retrieved_chunks, scores))
        scored_chunks.sort(key=lambda x: x[1], reverse=True)

        return [chunk for chunk, _ in scored_chunks][:top_k]
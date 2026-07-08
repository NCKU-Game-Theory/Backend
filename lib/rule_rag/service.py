# Author : zhenhong
# 2025/12/10 Wed 11:20:03
# lib/rule-rag/service.py

from lib.rule_rag.db_manager import VectorDBManager
from lib.rule_rag.reranker import CrossEncoderModel
from lib.rule_rag.llm_client import LLMClient
from lib.rule_rag.config import RETRIEVAL_K, RERANK_K
from typing import Dict, Any

class RAGService:
    """
    The RAG core service class. Coordinates retrieval, re-ranking, and generation.
    """

    def __init__(self, 
                 db_manager: VectorDBManager, 
                 reranker: CrossEncoderModel, 
                 llm_client: LLMClient):
        
        # Dependency Injection (DI)
        self.db_manager = db_manager
        self.reranker = reranker
        self.llm_client = llm_client
        self.retrieval_k = RETRIEVAL_K
        self.rerank_k = RERANK_K

    def answer_query(self, query: str) -> Dict[str, Any]:
        """
        Executes the full RAG pipeline and returns a structured result.
        """
        
        # 1. Retrieval
        retrieved_chunks = self.db_manager.retrieve(query, self.retrieval_k)
        
        if not retrieved_chunks:
            # Fallback: Generate answer using only LLM's general knowledge
            final_answer = self.llm_client.generate_answer(query, []) 
            return {
                "answer": final_answer,
                "context_chunks": [],
                "success": True,
                "message": "No relevant context found, answered using general knowledge."
            }
        
        # 2. Re-ranking
        reranked_chunks = self.reranker.rerank(query, retrieved_chunks, self.rerank_k)
        
        # 3. Generation
        final_answer = self.llm_client.generate_answer(query, reranked_chunks)
        
        return {
            "answer": final_answer,
            "context_chunks": reranked_chunks, # Return context used for transparency
            "success": True,
            "message": "RAG process completed successfully."
        }
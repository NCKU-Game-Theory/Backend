# lib/rule-rag/db_manager.py

import chromadb
from typing import List
from lib.rule_rag.config import CHROMA_COLLECTION_NAME
from lib.rule_rag.embedding import EmbeddingModel

class VectorDBManager:
    """Manages ChromaDB connection, ingestion, and retrieval operations."""

    def __init__(self, embedding_model: EmbeddingModel):
        # Using EphemeralClient for simple prototype/testing
        self.chromadb_client = chromadb.EphemeralClient()
        self.collection = self.chromadb_client.get_or_create_collection(name=CHROMA_COLLECTION_NAME)
        self.embedding_model = embedding_model

    def save_embeddings(self, chunks: List[str]) -> None:
        """Computes chunk embeddings and stores them in ChromaDB."""
        print(f"Saving {len(chunks)} chunks to ChromaDB...")
        embeddings = [self.embedding_model.embed(chunk) for chunk in chunks]

        # Assign unique IDs
        ids = [str(i) for i in range(len(chunks))]

        self.collection.add(
            documents=chunks,
            embeddings=embeddings,
            ids=ids
        )
        print("Data ingestion complete.")

    def retrieve(self, query: str, n_results: int) -> List[str]:
        """Performs vector similarity search based on the query."""
        query_embedding = self.embedding_model.embed(query)
        
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results
        )
        
        # Returns the list of document strings
        return results["documents"][0] if results["documents"] else []
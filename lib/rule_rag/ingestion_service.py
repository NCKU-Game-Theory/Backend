# lib/rule-rag/ingestion_service.py

from lib.rule_rag.db_manager import VectorDBManager
from lib.rule_rag.chunker import DocChunker
from typing import List

class DataIngestionService:
    """
    Service responsible for the full data ingestion pipeline:
    Reading, chunking, and saving embeddings to the VectorDB.
    """
    def __init__(self, db_manager: VectorDBManager):
        # Dependency Injection of VectorDBManager
        self.db_manager = db_manager

    def ingest_document(self, doc_file_path: str) -> bool:
        """
        Executes the ingestion flow for a single document.
        """
        print(f"--- Starting data ingestion from: {doc_file_path} ---")
        
        # 1. Read and chunk the document
        chunks: List[str] = DocChunker.split_into_chunks(doc_file_path)
        
        if not chunks:
            print("Ingestion FAILED: No chunks found or file error.")
            return False

        # 2. Store embeddings (DB Manager handles embedding using its injected model)
        self.db_manager.save_embeddings(chunks)
        
        print("--- Data ingestion SUCCESSFUL ---")
        return True
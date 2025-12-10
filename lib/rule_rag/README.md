RAG Core Service (rule-rag) Usage Guide This module contains the core business logic for the Retrieval-Augmented Generation (RAG) system, designed to answer game theory queries by retrieving information from the static knowledge base (RAG_RULES.md).

1. Module Structure and Core Interfaces
This section explains the role and interface of each module within the lib/rule-rag directory.
Module: service.py Responsibility: RAG CORE (Facade). Coordinates the entire flow (Retrieve -> Re-rank -> Generate). Interface: RAGService.answer_query(query)
Module: db_manager.py Responsibility: Vector Database Manager. Handles ChromaDB storage and low-level vector search. Interface: VectorDBManager
Module: embedding.py Responsibility: Embedding Model Singleton. Loads the sentence transformer model once. Interface: EmbeddingModel
Module: llm_client.py Responsibility: LLM Generation. Manages Prompt assembly and Local Ollama Model Calls. Interface: LLMClient
Module: ingestion_service.py Responsibility: Data Ingestion. Executes the one-time RAG knowledge base setup. Interface: DataIngestionService
Module: RAG_RULES.md Responsibility: Static Knowledge Source. Interface: N/A

2. Setup and Initialization (The Required Steps)
All services must be initialized and the knowledge base must be ingested once at application startup. This logic should be placed in your main application entry point (e.g., app.py).

A. Prerequisites
Dependencies: Ensure all RAG dependencies (e.g., chromadb, sentence-transformers, ollama client) are installed and the local Ollama service is running with the required model (gemma3:12b).

B. Initialization Code Snippet
The developer must create global instances of the services and inject the dependencies.

# Initialization code snippet for your main application file (app.py or main.py)
# Note: Since lib/rule_rag is not a package, all imports must be absolute.
from lib.rule_rag.service import RAGService
from lib.rule_rag.db_manager import VectorDBManager
from lib.rule_rag.embedding import EmbeddingModel
from lib.rule_rag.reranker import CrossEncoderModel
from lib.rule_rag.llm_client import LLMClient
from lib.rule_rag.ingestion_service import DataIngestionService
from lib.rule_rag.config import RAG_DOC_FILENAME

# --- 1. Initialize Dependency Tools ---
# Singleton models load into memory here, ensure this runs only once.
embed_model = EmbeddingModel()
cross_model = CrossEncoderModel()
llm_client = LLMClient()

# --- 2. Run Data Ingestion (One-time DB setup) ---
db_manager = VectorDBManager(embedding_model=embed_model)
ingestion_service = DataIngestionService(db_manager=db_manager)
# The full path to RAG_RULES.md must be relative to the running file or absolute.
ingestion_service.ingest_document(RAG_DOC_FILENAME)

# --- 3. Create the FINAL Service Instance ---
GLOBAL_RAG_SERVICE: RAGService = RAGService(
	db_manager=db_manager,
	reranker=cross_model,
	llm_client=llm_client
)

3. Runtime Usage (API Routing Example)
Once the GLOBAL_RAG_SERVICE is initialized, it is ready to handle concurrent queries.

A. Method Call
Call the service's single entry point from your API route handler:

# Example usage within a Flask route:

@app.route('/api/query', methods=['POST'])
def handle_query():
	# Assuming GLOBAL_RAG_SERVICE is accessible
	user_query = request.json.get('query')

	# Call the RAG service
	result = GLOBAL_RAG_SERVICE.answer_query(query=user_query)

	# Return the result dictionary (Flask will convert to JSON)
	return jsonify(result)

B. Output Format
The answer_query method returns a standard Python dictionary (Dict[str, Any]) with the following structure:
Key: answer Type: str Description: The final generated text response from the LLM.
Key: context_chunks Type: List[str] Description: The specific chunks used by the LLM to generate the answer.
Key: success Type: bool Description: True if the RAG process completed successfully.
Key: message Type: str Description: Status or error message.
Author : zhenhong
2025/12/08 Mon 01:45:03

RAG Core Service (rule-rag) Usage Guide
This package contains the core business logic for the Retrieval-Augmented Generation (RAG) system, designed to answer game theory queries by retrieving information from the static knowledge base (RAG_RULES.md).

1. 🎯 Package Structure and Core Interfaces
This section explains the role and interface of each module within the lib/rule-rag package.

service.py:
Responsibility: RAG CORE (Facade). Coordinates the entire flow (Retrieve → Re-rank → Generate).
Interface: RAGService.answer_query(query)

db_manager.py:
Responsibility: Vector Database Manager. Handles ChromaDB storage and low-level vector search.
Interface: VectorDBManager

embedding.py:
Responsibility: Embedding Model Singleton. Loads the sentence transformer model once.
Interface: EmbeddingModel

llm_client.py:
Responsibility: LLM Generation. Manages Prompt assembly and Gemini API calls.
Interface: LLMClient

ingestion_service.py:
Responsibility: Data Ingestion. Executes the one-time RAG knowledge base setup.
Interface: DataIngestionService

RAG_RULES.md:
Responsibility: Static Knowledge Source.

2. 🚀 Setup and Initialization (The Required Steps)
All services must be initialized and the knowledge base must be ingested once at application startup. This logic should be placed in your main application entry point (e.g., app.py).

A. Prerequisites
Dependencies: Ensure all RAG dependencies (e.g., chromadb, sentence-transformers, google-genai) are installed.
API Key: Set your Gemini API key in your environment or a .env file:

Bash
export GEMINI_API_KEY="YOUR_API_KEY"


B. Initialization Code Snippet
The developer must create global instances of the services and inject the dependencies.

Python
# Initialization code snippet for your main application file (app.py or main.py)
from lib.rule_rag import (
    RAGService, VectorDBManager, EmbeddingModel, CrossEncoderModel,
    LLMClient, DataIngestionService, RAG_DOC_FILENAME
)

# --- 1. Initialize Dependency Tools ---
# Singleton models load into memory here, ensure this runs only once.
embed_model = EmbeddingModel()        
cross_model = CrossEncoderModel()  
llm_client = LLMClient()                  

# --- 2. Run Data Ingestion (One-time DB setup) ---
db_manager = VectorDBManager(embedding_model=embed_model)
ingestion_service = DataIngestionService(db_manager=db_manager)
ingestion_service.ingest_document(RAG_DOC_FILENAME) 

# --- 3. Create the FINAL Service Instance ---
# Store this object globally (e.g., in a global variable or Flask app config)
GLOBAL_RAG_SERVICE: RAGService = RAGService(
    db_manager=db_manager,
    reranker=cross_model,
    llm_client=llm_client
)


3. 🎯 Runtime Usage (API Routing Example)
Once the GLOBAL_RAG_SERVICE is initialized, it is ready to handle concurrent queries.

A. Method Call
Call the service's single entry point from your API route handler:

Python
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
answer (str): The final generated text response from the LLM.
context_chunks (List[str]): The specific chunks used by the LLM to generate the answer.
success (bool): True if the RAG process completed without crashing.
message (str): Status or error message.
# lib/rule-rag/llm_client.py

from typing import List
from lib.rule_rag.config import LLM_MODEL_NAME
# local LLM
from lib import model as llm_model

class LLMClient:
    """Handles LLM API client, prompt assembly, and answer generation."""
    
    # Prompt template for the RAG generation step
    PROMPT_TEMPLATE = """
    You are a game theory and decision science assistant. 
    First, analyze the user's question using your own background knowledge 
    (you may use your general game theory and mathematics knowledge). 
    Identify what concept, game type, or theory the question refers to.

    Second, consult the retrieved text snippets as supporting evidence.

    Third, produce an answer that:
    - Combines your own reasoning + the RAG snippets,
    - Uses the snippets when they are relevant,
    - But you may extend beyond the snippets when needed,
    - You may perform inference, explanation, or abstraction based on game theory concepts.

    You are NOT required to restrict yourself only to the snippets.

    However:
    - Do NOT hallucinate facts that contradict the snippets.
    - If the snippets contain useful details, incorporate them correctly.
    - If the snippets do NOT contain certain information, you may fill the gap using your own general knowledge.
    - If the RAG snippets are insufficient AND theory demands it, you may still answer using external game-theoretic reasoning.

    ---  

    [User Question Placeholder]
    {query}

    [Retrieved Snippets Placeholder]
    {snippets_text}

    ---  

    ### Answer Requirements
    1. First identify the game type (interpret the query's implicit meaning).
    2. Then combine general knowledge + snippets to construct the explanation.
    3. You may generalize, infer, or reason beyond the snippets.
    4. The answer should be structured, precise, and game-theory-correct.

    Begin your answer below:
    """

    def __init__(self):
        self.llm_model_name = LLM_MODEL_NAME

    def generate_answer(self, query: str, chunks: List[str]) -> str:
        """Generates the final answer using the LLM based on query and context."""
        
        snippets_text = "\n\n".join(chunks)
        
        # 1. SYSTEM PROMPT: Extract all instructions, excluding the placeholders.
        # FIX: 使用正確的 Placeholder 名稱進行替換。
        system_prompt = self.PROMPT_TEMPLATE.replace(
            "[User Question Placeholder]\n{query}", "You will receive the user's question below."
        ).replace(
            "[Retrieved Snippets Placeholder]\n{snippets_text}", "You will receive the retrieved context snippets below."
        )
        
        # 2. USER TEXT: Contains the actual data and the final call to action.
        # FIX: 移除重複的 '### Answer Requirements' 區塊。
        user_text = f"""
[User Question]
{query}

[Retrieved Snippets for Reference]
{snippets_text}

---

Begin your answer below:
"""
        
        try:
            # Call the local Ollama service wrapper (ask_llm)
            response_text = llm_model.ask_llm(
                text=user_text, 
                system=system_prompt # System prompt contains all instructions
            )
            return response_text
        except Exception as e:
            # Handle failure of the local LLM service
            print(f"LLM generation error (Local Ollama): {e}")
            return "Sorry, the local model service is currently unavailable."
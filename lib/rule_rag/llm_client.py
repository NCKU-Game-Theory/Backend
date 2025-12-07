# lib/rule-rag/llm_client.py

from google import genai
from typing import List
from .config import LLM_MODEL_NAME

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

[User Question]
{query}

[Retrieved Snippets for Reference]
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
        # Client automatically loads API Key from environment variables
        self.client = genai.Client()

    def generate_answer(self, query: str, chunks: List[str]) -> str:
        """Generates the final answer using the LLM based on query and context."""
        
        # Assemble the final prompt
        snippets_text = "\n\n".join(chunks)
        final_prompt = self.PROMPT_TEMPLATE.format(
            query=query,
            snippets_text=snippets_text
        )

        try:
            response = self.client.models.generate_content(
                model=LLM_MODEL_NAME,
                contents=final_prompt
            )
            return response.text
        except Exception as e:
            print(f"LLM generation error: {e}")
            return "Sorry, the model service is currently unavailable."
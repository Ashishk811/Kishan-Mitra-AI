from services.qdrant_service import QdrantService

from services.rag_service import RagService

from services.gemini_service import GeminiService

from config.prompts import SYSTEM_PROMPT


class AgricultureAgent:

    @staticmethod
    def ask(question):

        results = QdrantService.search(question)

        context, pages = RagService.build_context(results)

        prompt = f"""

{SYSTEM_PROMPT}

Context

{context}

Question

{question}

Answer

"""

        answer = GeminiService.ask(prompt)

        return {

            "answer": answer,

            "pages": pages

        }
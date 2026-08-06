from google import genai

from config.config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)


class GeminiService:

    @staticmethod
    def ask(prompt):

        response = client.models.generate_content(

            model="gemini-2.5-flash",

            contents=prompt

        )

        return response.text
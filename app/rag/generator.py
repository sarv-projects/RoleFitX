import os 
import google.generativeai as genai
from typing import List, Dict
class LLMGenerator:
    """
    Hosted LLM generator using Gemini API.
    """

    def __init__(self, model_name: str = "gemini-1.5-flash"):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise EnvironmentError("GEMINI_API_KEY not set")

        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(model_name)

    def generate(self, prompt: str) -> str:
        """
        Generate text from a prompt.
        """
        response = self.model.generate_content(
            prompt,
            generation_config={
                "temperature": 0.4,
                "max_output_tokens": 800,
            }
        )

        return response.text.strip()
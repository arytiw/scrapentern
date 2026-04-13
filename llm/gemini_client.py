import google.generativeai as genai
from orchestrator.config import get_config

class GeminiClient:
    def __init__(self):
        config = get_config()
        genai.configure(api_key=config.gemini_api_key)
        self.model = genai.GenerativeModel("gemini-3-flash-preview")

    def generate(self, prompt: str) -> str:
        """Sends prompt to Gemini with a basic retry mechanism (max 2 retries)."""
        attempts = 3
        last_error = None
        
        for _ in range(attempts):
            try:
                response = self.model.generate_content(prompt)
                return response.text
            except Exception as e:
                last_error = e
        
        raise RuntimeError(f"Gemini generation failed after retries. Last error: {last_error}")

_instance = None

def get_llm() -> GeminiClient:
    """Returns a singleton instance of GeminiClient."""
    global _instance
    if _instance is None:
        _instance = GeminiClient()
    return _instance

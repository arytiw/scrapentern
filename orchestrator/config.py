import os
from dotenv import load_dotenv

class Config:
    gemini_api_key: str

    def __init__(self, gemini_api_key: str):
        self.gemini_api_key = gemini_api_key

_config_instance = None

def get_config() -> Config:
    """
    Loads environment variables, validates required keys,
    and returns a singleton Config object.
    """
    global _config_instance
    if _config_instance is not None:
        return _config_instance

    # Load environment variables from .env
    load_dotenv()

    # Validate GEMINI_API_KEY
    gemini_api_key = os.getenv("GEMINI_API_KEY")
    if not gemini_api_key:
        raise ValueError("Critical Error: GEMINI_API_KEY is missing from the environment variables.")

    # Create and store the singleton instance
    _config_instance = Config(gemini_api_key=gemini_api_key)
    
    return _config_instance

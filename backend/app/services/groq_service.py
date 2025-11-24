# Minimal wrapper around a generic HTTP Groq-like API
import requests
from ..config import settings

class GroqService:
    def __init__(self, api_key: str = None):
        self.api_key = api_key or settings.GROQ_API_KEY
        self.base_url = "https://api.groq.com/openai/v1/chat/completions"

    def complete(self, prompt: str, max_tokens: int = 512):
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": "llama3-70b-8192",
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "max_tokens": max_tokens
        }
        resp = requests.post(self.base_url, json=payload, headers=headers, timeout=20)
        resp.raise_for_status()
        return resp.json()["choices"][0]["message"]["content"]


groq_service = GroqService()

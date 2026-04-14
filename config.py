"""
LLM Configuration - Groq using OpenAI Client
"""
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()


class GrokLLM:
    """Groq LLM implementation using OpenAI client"""
    
    def __init__(self):
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY not set in environment variables")
        self.client = OpenAI(
            api_key=api_key, base_url="https://api.groq.com/openai/v1"
        )
    
    def generate(self, prompt: str) -> str:
        """Generate response from Groq"""
        try:
            response = self.client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
                max_tokens=1500
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error: {str(e)}"


# Initialize Groq LLM
def get_llm():
    """Returns configured Groq LLM instance"""
    return GrokLLM()


# LLM Configuration Details
LLM_CONFIG = {
    "provider": "Groq",
    "model": "llama-3.1-8b-instant",
    "temperature": 0.7,
    "max_tokens": 1500
}

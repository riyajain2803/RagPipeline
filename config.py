"""
LLM Configuration - Groq using LangChain (NO OpenAI, LangSmith compatible)
"""

from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()


class GrokLLM:
    """Groq LLM implementation using LangChain (keeps same class name)"""

    def __init__(self):
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError("GROQ_API_KEY not set in environment variables")

        # LangChain Groq LLM
        self.llm = ChatGroq(
            model="llama-3.1-8b-instant",
            temperature=0.7,
            api_key=api_key
        )

    def generate(self, prompt: str) -> str:
        """Generate response (keeps same function name)"""
        try:
            response = self.llm.invoke(prompt)
            return response.content
        except Exception as e:
            return f"Error: {str(e)}"


# Initialize Groq LLM
def get_llm():
    """Returns configured Groq LLM instance (same function name)"""
    return GrokLLM()


# LLM Configuration Details
LLM_CONFIG = {
    "provider": "Groq",
    "model": "llama-3.1-8b-instant",
    "temperature": 0.7,
}
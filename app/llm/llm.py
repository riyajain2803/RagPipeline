from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()


class LLM:
    def __init__(self):
        self.model = ChatGroq(model="llama-3.1-8b-instant", temperature=0.2)

    def generate(self, query: str, context: str) -> str:
        prompt = f"""
You are a helpful assistant.

Answer ONLY from the context below.

Context:
{context}

Question:
{query}

Answer:
"""
        response = self.model.invoke(prompt)
        return response.content

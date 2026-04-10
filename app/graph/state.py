from typing import List, TypedDict
from langchain_core.documents import Document


class RAGState(TypedDict):
    query: str
    retrieved_docs: List[Document]
    ranked_docs: List[Document]
    answer: str
    is_general: bool

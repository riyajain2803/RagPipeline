from app.retrieval.reranker import Reranker
from app.vectorstore.chroma_store import ChromaStore
from app.embeddings.embedder import Embedders
from app.llm.llm import LLM

reranker = Reranker()
embedder = Embedders()
vectorstore = ChromaStore(embedder)
llm = LLM()


# 🔍 Simple classifier
def is_general_query(query: str) -> bool:
    general_keywords = [
        "hi",
        "hello",
        "who are you",
        "how are you",
        "what is your name",
        "tell me a joke",
    ]
    return any(k in query.lower() for k in general_keywords)


# 🧠 Node 1: Reranker (also handles retrieval + classification)
def rerank_node(state):
    query = state["query"]

    if is_general_query(query):
        return {"is_general": True, "ranked_docs": []}

    # Domain query → retrieve + rerank
    retriever = vectorstore.get_retriever()
    docs = retriever.invoke(query)

    ranked = reranker.rerank(query, docs)

    return {"is_general": False, "ranked_docs": ranked[:3]}


# 🤖 Node 2: Answer Generator
def generate_node(state):
    query = state["query"]

    if state["is_general"]:
        context = ""  # no retrieval
    else:
        context = "\n\n".join([doc.page_content for doc in state["ranked_docs"]])

    answer = llm.generate(query, context)

    return {"answer": answer}

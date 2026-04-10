from langchain_community.vectorstores import Chroma

from app.config import CHROMA_PATH, TOP_K


class ChromaStore:
    def __init__(self, embedder):
        self.db = Chroma(
            collection_name="documents",
            embedding_function=embedder.model,
            persist_directory=CHROMA_PATH,
        )

    def add_documents(self, documents):
        self.db.add_documents(documents)
        self.db.persist()

    def get_retriever(self):
        return self.db.as_retriever(search_kwargs={"k": TOP_K})

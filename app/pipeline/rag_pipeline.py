from app.embeddings.embedder import Embedders
from app.ingestion.router import FileRouter
from app.processing.chunker import Chunker
from app.retrieval.reranker import Reranker
from app.utils.logger import get_logger
from app.vectorstore.chroma_store import ChromaStore
from app.llm.llm import LLM


class RAGPipeline:
    def __init__(self):
        self.router = FileRouter()
        self.chunker = Chunker()
        self.embedder = Embedders()
        self.vectorstore = ChromaStore(self.embedder)
        self.llm = LLM()
        self.reranker = Reranker()
        self.logger = get_logger()

    def run(self, file_path: str, query: str):
        # Load file
        loader = self.router.get_loader(file_path)
        documents = loader.load(file_path)
        self.logger.info("File loaded successfully")

        # Chunking
        chunks = self.chunker.split(documents)
        self.logger.info(f"Created {len(chunks)} chunks")

        # Store in ChromaDB
        self.vectorstore.add_documents(chunks)
        self.logger.info("Stored documents in ChromaDB")

        # Retrieval
        retriever = self.vectorstore.get_retriever()
        retrieved_docs = retriever.invoke(query)
        self.logger.info("Documents retrieved")

        # Re-ranking
        ranked_docs = self.reranker.rerank(query, retrieved_docs)
        self.logger.info("Documents re-ranked")

        top_docs = ranked_docs[:3]

        context = "\n\n".join([doc.page_content for doc in top_docs])

        # ✅ Generate answer
        answer = self.llm.generate(query, context)

        return {
            "answer": answer,
            "documents": top_docs,
        }

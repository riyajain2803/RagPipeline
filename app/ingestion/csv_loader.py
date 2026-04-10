from langchain_core.documents import Document
from langchain_community.document_loaders import CSVLoader as LangCSVLoader

from app.ingestion.base_loader import BaseLoader


class CSVLoader(BaseLoader):
    def load(self, file_path: str) -> list[Document]:
        loader = LangCSVLoader(file_path=file_path)
        documents = loader.load()

        return [
            Document(
                page_content=doc.page_content,
                metadata={"source": file_path},
            )
            for doc in documents
        ]

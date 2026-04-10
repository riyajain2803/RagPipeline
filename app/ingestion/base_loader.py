from langchain_core.documents import Document


class BaseLoader:
    def load(self, file_path: str) -> list[Document]:
        raise NotImplementedError

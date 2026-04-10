from langchain_core.documents import Document

from app.ingestion.base_loader import BaseLoader

from marker.converters.pdf import PdfConverter
from marker.models import create_model_dict
from marker.output import text_from_rendered


class PDFLoader(BaseLoader):
    def __init__(self):
        # Initialize Marker converter once (efficient)
        self.converter = PdfConverter(artifact_dict=create_model_dict())

    def load(self, file_path: str) -> list[Document]:
        # Convert PDF → structured output
        rendered = self.converter(file_path)

        # Extract text
        text, _, _ = text_from_rendered(rendered)

        return [
            Document(
                page_content=text,
                metadata={"source": file_path},
            )
        ]

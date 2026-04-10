from app.ingestion.csv_loader import CSVLoader
from app.ingestion.html_loader import HTMLLoader
from app.ingestion.pdf_loader import PDFLoader


class FileRouter:
    def get_loader(self, file_path: str):
        file_path = file_path.lower()

        if file_path.endswith(".pdf"):
            return PDFLoader()

        if file_path.endswith(".csv"):
            return CSVLoader()

        if file_path.endswith(".html") or file_path.endswith(".htm"):
            return HTMLLoader()

        raise ValueError("Unsupported file format")

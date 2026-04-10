from app.pipeline.rag_pipeline import RAGPipeline
from app.utils.logger import get_logger


logger = get_logger(__name__)


def main():
    pipeline = RAGPipeline()

    file_path = "data/sample.pdf"
    query = "What is this document about?"

    result = pipeline.run(file_path, query)

    logger.info("Generated Answer:\n%s", result["answer"])

    for idx, doc in enumerate(result["documents"], start=1):
        logger.info("Supporting Context %s:\n%s", idx, doc.page_content[:500])


if __name__ == "__main__":
    main()

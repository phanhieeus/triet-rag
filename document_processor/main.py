import logging
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document
from .utils import normalize_whitespace, merge_broken_lines
from .parser import parse_structure
from .vector_store import get_embedding_model, init_vector_store

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def process_pdf(file_path):
    loader = PyPDFLoader(file_path)
    raw_docs = loader.load()

    structured_docs = []

    for doc in raw_docs:
        text = normalize_whitespace(doc.page_content)
        text = merge_broken_lines(text)

        blocks = parse_structure(text, doc.metadata.get("page", 0))

        for metadata, content in blocks:
            structured_docs.append(
                Document(
                    page_content=content,
                    metadata=metadata
                )
            )
    return structured_docs

def run_pipeline(file_path):
    logger.info(f"Processing PDF: {file_path}")
    docs = process_pdf(file_path)
    logger.info(f"Created {len(docs)} structured documents.")

    logger.info("Initializing embedding model...")
    embedding_model = get_embedding_model()

    logger.info("Uploading to Qdrant...")
    vectorstore = init_vector_store(docs, embedding_model)
    
    return vectorstore, docs

def main():
    import os
    # Default path for testing
    file_path = r"C:\Users\phann\workspace\Products\triet-rag\pdf_files\triet.pdf"
    
    vectorstore, structured_docs = run_pipeline(file_path)

    # Test query
    logger.info("--- Testing Search ---")
    query = "Triết học là gì?"
    results = vectorstore.similarity_search(query, k=5)

    for doc in results:
        logger.info(f"\n{doc.page_content}")
        logger.info("-" * 50)
        logger.info(f"Metadata: {doc.metadata}")
        logger.info("=" * 50)

if __name__ == "__main__":
    main()

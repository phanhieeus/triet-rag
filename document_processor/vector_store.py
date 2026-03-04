import logging
import os
import dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_qdrant import QdrantVectorStore

dotenv.load_dotenv()
logger = logging.getLogger(__name__)

def get_embedding_model():
    return HuggingFaceEmbeddings(
        model_name="bkai-foundation-models/vietnamese-bi-encoder"
    )

from qdrant_client import QdrantClient

from qdrant_client import QdrantClient, models

def init_vector_store(documents, embedding_model):
    # Initialize client explicitly with a longer timeout
    client = QdrantClient(
        url=os.getenv("QDRANT_MYCLUSTER_ENDPOINT"),
        api_key=os.getenv("QDRANT_MYCLUSTER_API_KEY"),
        timeout=60
    )
    logger.info("Connected to Qdrant")
    
    collection_name = "triet-rag"
    
    # Check if collection exists, if not create it
    if not client.collection_exists(collection_name):
        logger.info(f"Collection {collection_name} does not exist. Creating it...")
        # Get embedding dimension by embedding a dummy text
        dummy_embedding = embedding_model.embed_query("dummy")
        dimension = len(dummy_embedding)
        
        client.create_collection(
            collection_name=collection_name,
            vectors_config=models.VectorParams(
                size=dimension, 
                distance=models.Distance.COSINE
            )
        )
        logger.info(f"Collection {collection_name} created with dimension {dimension}.")

    # Initialize vector store
    vector_store = QdrantVectorStore(
        client=client,
        collection_name=collection_name,
        embedding=embedding_model
    )
    
    # Add documents and return the store object
    vector_store.add_documents(documents)
    return vector_store

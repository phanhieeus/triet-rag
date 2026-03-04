import logging
import os
import dotenv
from qdrant_client import QdrantClient

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
dotenv.load_dotenv()

qdrant_client = QdrantClient(
    url=os.getenv("QDRANT_MYCLUSTER_ENDPOINT"), 
    api_key=os.getenv("QDRANT_MYCLUSTER_API_KEY"),
)

logger.info(f"Collections: {qdrant_client.get_collections()}")
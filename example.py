from qdrant_client import QdrantClient
import os
import dotenv
dotenv.load_dotenv()

qdrant_client = QdrantClient(
    url=os.getenv("QDRANT_MYCLUSTER_ENDPOINT"), 
    api_key=os.getenv("QDRANT_MYCLUSTER_API_KEY"),
)

print(qdrant_client.get_collections())
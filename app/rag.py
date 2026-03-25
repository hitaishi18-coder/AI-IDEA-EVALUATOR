# STEP 5: RAG System (Real-world knowledge se connect karein)
# Retrieval-Augmented Generation using Qdrant.
# Hum duniya bhar ke similar ideas ko database se fetch karte hain.

from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance
from openai import OpenAI
from app.config import OPENAI_API_KEY, OPENAI_BASE_URL

# Initialize Qdrant client (Qdrant Database se connect karein)
# Note: Ensure Qdrant is running on localhost:6333
qdrant = QdrantClient("localhost", port=6333)

# Initialize OpenAI/OpenRouter for embeddings (Text ko numbers/vectors mein badalne ke liye client)
llm_client = OpenAI(
    api_key=OPENAI_API_KEY,
    base_url=OPENAI_BASE_URL
)

COLLECTION_NAME = "ideas"

# Create/Setup Collection (Database mein table ya space banana)
def setup_collection():
    if qdrant.collection_exists(COLLECTION_NAME):
        qdrant.delete_collection(COLLECTION_NAME)

    qdrant.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(size=1536, distance=Distance.COSINE), # OpenAI uses size 1536
    )

# Convert text → vector embedding (Text ko AI ki samajh wale numbers mein convert karna)
def embed(text: str):
    response = llm_client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return response.data[0].embedding

# Seed Data (Shuruati (Seed) data database mein bharne ke liye)
def seed_data():
    # Adding some example startup ideas to the database.
    # Database mein kuch example data add karna comparison ke liye.
    ideas = [
        "Too Good To Go reduces food waste by selling surplus food",
        "OLIO connects neighbors to share excess food",
        "Food Rescue Hero coordinates volunteers for food delivery"
    ]

    for i, idea in enumerate(ideas):
        qdrant.upsert(
            collection_name=COLLECTION_NAME,
            points=[{
                "id": i,
                "vector": embed(idea),
                "payload": {"text": idea}
            }]
        )

# Search Function (Database se match karte hue ideas dhoondhna)
def search_similar(query: str):
    # Find the top 2 matching ideas based on meaning (vector search).
    # AI ke through similar dikhne wale ideas dhoondhein.
    results = qdrant.query_points(
        collection_name=COLLECTION_NAME,
        query=embed(query),
        limit=2
    )

    return [point.payload["text"] for point in results.points]

# Run directly to initialize database (Pehli baar chalane par DB initialize karein)
if __name__ == "__main__":
    setup_collection()
    seed_data()
    print("RAG Pipeline is Ready! (Qdrant setup ho gaya hai)")
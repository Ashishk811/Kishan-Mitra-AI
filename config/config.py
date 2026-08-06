import os
from dotenv import load_dotenv

load_dotenv()

# Gemini
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Qdrant
QDRANT_HOST = os.getenv("QDRANT_HOST", "localhost")
QDRANT_PORT = int(os.getenv("QDRANT_PORT", 6333))

COLLECTION_NAME = os.getenv(
    "COLLECTION_NAME",
    "agriculture_docs"
)

UPLOAD_FOLDER = "uploads"

TOP_K = 5

CHUNK_SIZE = 500

CHUNK_OVERLAP = 100
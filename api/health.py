from fastapi import APIRouter
from database.qdrant_client import client

router = APIRouter(
    prefix="/health",
    tags=["Health"]
)


@router.get("/")
def health():

    try:

        collections = client.get_collections()

        return {

            "status": "healthy",

            "qdrant": "connected",

            "collections": len(collections.collections)

        }

    except Exception as e:

        return {

            "status": "unhealthy",

            "error": str(e)

        }
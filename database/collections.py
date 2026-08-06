from qdrant_client.models import VectorParams
from qdrant_client.models import Distance

from database.qdrant_client import client
from config.config import COLLECTION_NAME


def create_collection():

    collections = client.get_collections().collections

    names = [c.name for c in collections]

    if COLLECTION_NAME not in names:

        client.create_collection(

            collection_name=COLLECTION_NAME,

            vectors_config=VectorParams(

                size=768,

                distance=Distance.COSINE

            )

        )

        print("Collection Created")

    else:

        print("Collection Already Exists")
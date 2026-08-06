import uuid

from qdrant_client.models import PointStruct

from database.qdrant_client import client

from config.config import COLLECTION_NAME

from services.embedding_service import EmbeddingService


class QdrantService:

    @staticmethod
    def store_chunks(chunks, filename):

        points = []

        for chunk in chunks:

            vector = EmbeddingService.get_embedding(
                chunk["text"]
            )

            payload = {

                "text": chunk["text"],

                "page": chunk["page"],

                "chunk_id": chunk["chunk_id"],

                "file_name": filename

            }

            points.append(

                PointStruct(

                    id=str(uuid.uuid4()),

                    vector=vector,

                    payload=payload

                )

            )

        client.upsert(

            collection_name=COLLECTION_NAME,

            points=points

        )

    @staticmethod
    def search(question, limit=5):

        vector = EmbeddingService.get_embedding(question)

        results = client.search(

            collection_name=COLLECTION_NAME,

            query_vector=vector,

            limit=limit

        )

        return results
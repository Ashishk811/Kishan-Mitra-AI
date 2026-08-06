from config.config import CHUNK_SIZE
from config.config import CHUNK_OVERLAP


class ChunkService:

    @staticmethod
    def split_text(pages):

        chunks = []

        chunk_id = 1

        for page in pages:

            text = page["text"]

            page_number = page["page"]

            start = 0

            while start < len(text):

                end = start + CHUNK_SIZE

                chunk = text[start:end]

                if chunk.strip():

                    chunks.append(

                        {

                            "chunk_id": chunk_id,

                            "page": page_number,

                            "text": chunk

                        }

                    )

                    chunk_id += 1

                start += CHUNK_SIZE - CHUNK_OVERLAP

        return chunks
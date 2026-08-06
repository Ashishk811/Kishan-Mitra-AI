import os

from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File
from fastapi import HTTPException

from config.config import UPLOAD_FOLDER

from services.pdf_service import PDFService
from services.chunk_service import ChunkService
from services.qdrant_service import QdrantService

from utils.logger import logger

router = APIRouter(
    prefix="/upload",
    tags=["Upload"]
)

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@router.post("/")
async def upload_pdf(file: UploadFile = File(...)):

    try:

        # Validate file
        if not file.filename.lower().endswith(".pdf"):

            raise HTTPException(
                status_code=400,
                detail="Only PDF files are allowed."
            )

        file_path = os.path.join(
            UPLOAD_FOLDER,
            file.filename
        )

        # Save uploaded PDF
        contents = await file.read()

        with open(file_path, "wb") as f:
            f.write(contents)

        logger.info(f"Uploaded: {file.filename}")

        # Extract text
        pages = PDFService.extract_text(file_path)

        if len(pages) == 0:

            raise HTTPException(
                status_code=400,
                detail="No readable text found in the PDF."
            )

        # Create chunks
        chunks = ChunkService.split_text(pages)

        if len(chunks) == 0:

            raise HTTPException(
                status_code=400,
                detail="Unable to generate text chunks."
            )

        # Store in Qdrant
        QdrantService.store_chunks(
            chunks,
            file.filename
        )

        logger.info("Vector indexing completed.")

        return {

            "status": "success",

            "message": "PDF uploaded and indexed successfully.",

            "file_name": file.filename,

            "pages": len(pages),

            "chunks": len(chunks)

        }

    except HTTPException:

        raise

    except Exception as e:

        logger.error(str(e))

        raise HTTPException(

            status_code=500,

            detail=str(e)

        )
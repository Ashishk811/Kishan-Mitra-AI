from fastapi import APIRouter
from fastapi import HTTPException

from models.request import ChatRequest
from models.response import ChatResponse

from services.agent_service import AgricultureAgent

from utils.logger import logger

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


@router.post(
    "/",
    response_model=ChatResponse
)
async def chat(request: ChatRequest):

    try:

        question = request.question.strip()

        if question == "":

            raise HTTPException(

                status_code=400,

                detail="Question cannot be empty."

            )

        logger.info(f"Question : {question}")

        response = AgricultureAgent.ask(question)

        logger.info("Answer Generated Successfully")

        return ChatResponse(

            answer=response["answer"],

            pages=response["pages"]

        )

    except HTTPException:

        raise

    except Exception as e:

        logger.error(str(e))

        raise HTTPException(

            status_code=500,

            detail=str(e)

        )
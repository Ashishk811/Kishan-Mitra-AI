from pydantic import BaseModel


class ChatResponse(BaseModel):
    answer: str
    pages: list[int]
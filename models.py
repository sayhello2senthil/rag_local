from pydantic import BaseModel

class ChatRequest(BaseModel):
    question: str
    collection: str

class ChatResponse(BaseModel):
    answer: str


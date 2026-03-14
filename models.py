from pydantic import BaseModel
from typing import List

class ChatRequest(BaseModel):
    question: str
    collection: str

class ChatResponse(BaseModel):
    answer: str
    sources: List[str]


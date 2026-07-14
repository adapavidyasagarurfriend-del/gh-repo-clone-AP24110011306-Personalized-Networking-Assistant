from pydantic import BaseModel, Field
from typing import List


class GenerateRequest(BaseModel):
    event_description: str = Field(..., min_length=5)
    user_interests: List[str]


class GenerateResponse(BaseModel):
    themes: List[str]
    conversation_starters: List[str]


class FactCheckRequest(BaseModel):
    topic: str


class FactCheckResponse(BaseModel):
    topic: str
    summary: str
    source: str
    success: bool


class HistoryItem(BaseModel):
    event_description: str
    user_interests: List[str]
    themes: List[str]
    conversation_starters: List[str]


class FeedbackRequest(BaseModel):
    conversation: str
    rating: str

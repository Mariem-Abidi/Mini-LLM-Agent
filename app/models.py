from typing import List, Optional
from pydantic import BaseModel, field_validator

class Message(BaseModel):
    role: str
    content: str

class AgentRequest(BaseModel):
    text: str
    question: str
    model: str = "openai/gpt-4o-mini"
    history: Optional[List[Message]] = []

    @field_validator("text", "question")
    @classmethod
    def not_empty(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("Field cannot be empty")
        return v

class AgentResponse(BaseModel):
    answer: str
    request_id: str

class ModelInfo(BaseModel):
    id: str
    name: str

class ModelsResponse(BaseModel):
    models: List[ModelInfo]
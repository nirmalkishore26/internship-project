
from pydantic import BaseModel, Field
from typing import List


class ChatRequest(BaseModel):
    session_id: str
    message: str = Field(
        ...,
        min_length=1,
        max_length=500
    )


class ChatResponse(BaseModel):
    reply: str
    history: List[str]

from pydantic import BaseModel, Field, EmailStr


class StudentIn(BaseModel):
    name: str = Field(
        ...,
        min_length=2,
        max_length=50
    )

    email: EmailStr

    marks: float = Field(
        ...,
        ge=0,
        le=100
    )

from datetime import datetime
from pydantic import BaseModel, Field


class CommentCreate(BaseModel):
    body: str = Field(..., min_length=1)
    author_id: int


class CommentResponse(BaseModel):
    id: int
    body: str
    author_id: int
    issue_id: int
    created_at: datetime

    class Config:
        from_attributes = True

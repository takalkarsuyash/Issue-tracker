from typing import List
from pydantic import BaseModel, Field


class LabelCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)


class ReplaceLabelsRequest(BaseModel):
    labels: List[str] = Field(..., min_items=0)


class LabelResponse(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True

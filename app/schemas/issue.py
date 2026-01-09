from typing import List, Optional
from datetime import datetime
from pydantic import BaseModel, Field


# ----------- Requests -----------

class IssueCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    status: str = Field(..., min_length=1)
    assignee_id: Optional[int] = None


class IssueUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = None
    status: Optional[str] = None
    assignee_id: Optional[int] = None
    version: int = Field(..., ge=1)  # required for optimistic locking


class BulkStatusUpdate(BaseModel):
    issue_ids: List[int] = Field(..., min_items=1)
    new_status: str = Field(..., min_length=1)


# ----------- Responses -----------

class IssueBaseResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    status: str
    assignee_id: Optional[int]
    version: int
    created_at: datetime
    updated_at: Optional[datetime]
    resolved_at: Optional[datetime]

    class Config:
        from_attributes = True


class IssueListResponse(IssueBaseResponse):
    pass

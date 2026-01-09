from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.schemas.reports import (
    TopAssigneeReport,
    AverageLatencyReport,
)
from app.services import report_service

router = APIRouter()


@router.get("/top-assignees", response_model=List[TopAssigneeReport])
def top_assignees(db: Session = Depends(get_db)):
    rows = report_service.get_top_assignees(db)
    return [
        {"assignee_id": r.assignee_id, "issue_count": r.issue_count}
        for r in rows
    ]


@router.get("/latency", response_model=AverageLatencyReport)
def average_latency(db: Session = Depends(get_db)):
    avg = report_service.get_average_resolution_time(db)
    return {"average_resolution_time_seconds": avg}

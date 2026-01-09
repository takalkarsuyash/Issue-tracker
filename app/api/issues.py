from fastapi import APIRouter, Depends, UploadFile, File, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.core.database import get_db
from app.schemas.issue import (
    IssueCreate,
    IssueUpdate,
    IssueListResponse,
    BulkStatusUpdate,
)
from app.schemas.comment import CommentCreate, CommentResponse
from app.schemas.label import ReplaceLabelsRequest, LabelResponse
from app.services import (
    issue_service,
    comment_service,
    bulk_service,
    import_service,
)
from app.repositories import label_repo

router = APIRouter()


@router.post("/", response_model=IssueListResponse)
def create_issue(
    data: IssueCreate,
    db: Session = Depends(get_db),
):
    return issue_service.create_issue(db, data)


@router.get("/", response_model=List[IssueListResponse])
def list_issues(
    status: Optional[str] = Query(None),
    assignee_id: Optional[int] = Query(None),
    offset: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    return issue_service.list_issues(
        db,
        status=status,
        assignee_id=assignee_id,
        offset=offset,
        limit=limit,
    )


@router.get("/{issue_id}", response_model=IssueListResponse)
def get_issue(
    issue_id: int,
    db: Session = Depends(get_db),
):
    return issue_service.get_issue(db, issue_id)


@router.patch("/{issue_id}", response_model=IssueListResponse)
def update_issue(
    issue_id: int,
    data: IssueUpdate,
    db: Session = Depends(get_db),
):
    return issue_service.update_issue(db, issue_id, data)


@router.post("/{issue_id}/comments", response_model=CommentResponse)
def add_comment(
    issue_id: int,
    data: CommentCreate,
    db: Session = Depends(get_db),
):
    return comment_service.add_comment(
        db,
        issue_id=issue_id,
        body=data.body,
        author_id=data.author_id,
    )


@router.put("/{issue_id}/labels", response_model=List[LabelResponse])
def replace_labels(
    issue_id: int,
    data: ReplaceLabelsRequest,
    db: Session = Depends(get_db),
):
    with db.begin():
        labels = label_repo.get_labels_by_names(db, data.labels)

        existing_names = {l.name for l in labels}
        for name in data.labels:
            if name not in existing_names:
                labels.append(label_repo.create_label(db, name))

        label_repo.clear_issue_labels(db, issue_id)
        label_repo.add_issue_labels(
            db,
            issue_id,
            [label.id for label in labels],
        )

    return labels


@router.post("/bulk-status")
def bulk_status_update(
    data: BulkStatusUpdate,
    db: Session = Depends(get_db),
):
    bulk_service.bulk_update_status(
        db,
        issue_ids=data.issue_ids,
        new_status=data.new_status,
    )
    return {"message": "Bulk status update successful"}


@router.post("/import")
def import_issues(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    return import_service.import_issues_from_csv(db, file)

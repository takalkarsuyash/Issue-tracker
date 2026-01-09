from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.issue import Issue
from app.repositories import issue_repo
from app.schemas.issue import IssueCreate, IssueUpdate


def create_issue(db: Session, data: IssueCreate) -> Issue:
    issue = Issue(
        title=data.title,
        description=data.description,
        status=data.status,
        assignee_id=data.assignee_id,
        version=1,
    )
    result = issue_repo.create_issue(db, issue)
    db.commit()
    return result


def get_issue(db: Session, issue_id: int) -> Issue:
    issue = issue_repo.get_issue_by_id(db, issue_id)
    if not issue:
        raise HTTPException(status_code=404, detail="Issue not found")
    return issue


def list_issues(db: Session, **filters):
    return issue_repo.list_issues(db, **filters)


def update_issue(db: Session, issue_id: int, data: IssueUpdate) -> Issue:
    issue = get_issue(db, issue_id)

    # 🔐 Optimistic concurrency check
    if issue.version != data.version:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Version conflict. Issue was modified by another request.",
        )

    # Apply updates
    for field, value in data.model_dump(exclude={"version"}).items():
        if value is not None:
            setattr(issue, field, value)

    issue.version += 1
    result = issue_repo.update_issue(db, issue)
    db.commit()
    return result

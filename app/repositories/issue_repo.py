from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models.issue import Issue


# ----------- CREATE -----------

def create_issue(db: Session, issue: Issue) -> Issue:
    db.add(issue)
    db.flush()          # get ID without committing
    db.refresh(issue)
    return issue


# ----------- READ -----------

def get_issue_by_id(db: Session, issue_id: int) -> Optional[Issue]:
    return db.get(Issue, issue_id)


def list_issues(
    db: Session,
    status: Optional[str] = None,
    assignee_id: Optional[int] = None,
    offset: int = 0,
    limit: int = 20
) -> List[Issue]:
    stmt = select(Issue)

    if status:
        stmt = stmt.where(Issue.status == status)
    if assignee_id:
        stmt = stmt.where(Issue.assignee_id == assignee_id)

    stmt = stmt.offset(offset).limit(limit)
    return db.execute(stmt).scalars().all()


# ----------- UPDATE -----------

def update_issue(db: Session, issue: Issue) -> Issue:
    db.add(issue)
    db.flush()
    db.refresh(issue)
    return issue


# ----------- DELETE -----------

def delete_issue(db: Session, issue: Issue) -> None:
    db.delete(issue)
    db.flush()

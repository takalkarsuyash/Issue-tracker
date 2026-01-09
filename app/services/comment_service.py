from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.comment import Comment
from app.repositories import comment_repo, issue_repo
from app.models.user import User


def add_comment(
    db: Session,
    issue_id: int,
    body: str,
    author_id: int,
) -> Comment:
    issue = issue_repo.get_issue_by_id(db, issue_id)
    if not issue:
        raise HTTPException(status_code=404, detail="Issue not found")

    author = db.get(User, author_id)
    if not author:
        raise HTTPException(status_code=404, detail="Author not found")

    comment = Comment(
        issue_id=issue_id,
        author_id=author_id,
        body=body,
    )
    result = comment_repo.create_comment(db, comment)
    db.commit()
    return result

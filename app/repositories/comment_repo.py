from sqlalchemy.orm import Session
from app.models.comment import Comment


def create_comment(db: Session, comment: Comment) -> Comment:
    db.add(comment)
    db.flush()
    db.refresh(comment)
    return comment

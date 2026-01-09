from typing import List
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models.label import Label
from app.models.issue_label import IssueLabel


def get_labels_by_names(db: Session, names: List[str]) -> List[Label]:
    if not names:
        return []
    stmt = select(Label).where(Label.name.in_(names))
    return db.execute(stmt).scalars().all()


def create_label(db: Session, name: str) -> Label:
    label = Label(name=name)
    db.add(label)
    db.flush()
    db.refresh(label)
    return label


def clear_issue_labels(db: Session, issue_id: int) -> None:
    db.query(IssueLabel).filter(IssueLabel.issue_id == issue_id).delete()
    db.flush()


def add_issue_labels(db: Session, issue_id: int, label_ids: List[int]) -> None:
    rows = [
        IssueLabel(issue_id=issue_id, label_id=label_id)
        for label_id in label_ids
    ]
    db.bulk_save_objects(rows)
    db.flush()

from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.issue import Issue


def get_top_assignees(db: Session):
    return (
        db.query(
            Issue.assignee_id,
            func.count(Issue.id).label("issue_count"),
        )
        .group_by(Issue.assignee_id)
        .order_by(func.count(Issue.id).desc())
        .all()
    )


def get_average_resolution_time(db: Session):
    result = (
        db.query(
            func.avg(
                func.extract("epoch", Issue.resolved_at - Issue.created_at)
            )
        )
        .filter(Issue.resolved_at.isnot(None))
        .scalar()
    )

    return result or 0.0

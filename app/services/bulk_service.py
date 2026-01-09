from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.repositories import issue_repo


def bulk_update_status(
    db: Session,
    issue_ids: list[int],
    new_status: str,
):
    with db.begin():
        issues = []
        for issue_id in issue_ids:
            issue = issue_repo.get_issue_by_id(db, issue_id)
            if not issue:
                raise HTTPException(
                    status_code=404,
                    detail=f"Issue {issue_id} not found",
                )

            # Example business rule
            if issue.status == "closed" and new_status != "closed":
                raise HTTPException(
                    status_code=400,
                    detail="Closed issues cannot be reopened",
                )

            issue.status = new_status
            issue.version += 1
            issues.append(issue)

        for issue in issues:
            issue_repo.update_issue(db, issue)

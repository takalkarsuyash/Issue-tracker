import csv
from io import TextIOWrapper
from sqlalchemy.orm import Session

from app.models.issue import Issue
from app.repositories import issue_repo


def import_issues_from_csv(db: Session, file) -> dict:
    reader = csv.DictReader(TextIOWrapper(file.file, encoding="utf-8"))

    success = 0
    failed = []
    row_number = 1

    for row in reader:
        row_number += 1
        try:
            title = row.get("title")
            status = row.get("status")

            if not title or not status:
                raise ValueError("title and status are required")

            issue = Issue(
                title=title,
                description=row.get("description"),
                status=status,
                assignee_id=row.get("assignee_id"),
                version=1,
            )
            issue_repo.create_issue(db, issue)
            success += 1

        except Exception as e:
            failed.append(
                {
                    "row": row_number,
                    "reason": str(e),
                }
            )

    db.commit()  # commit valid rows only

    return {
        "total": success + len(failed),
        "success": success,
        "failed": len(failed),
        "errors": failed,
    }

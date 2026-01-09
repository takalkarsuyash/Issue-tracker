import os

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://issue_user:password@localhost:5433/issue_tracker"
)

DEBUG = os.getenv("DEBUG", "true").lower() == "true"

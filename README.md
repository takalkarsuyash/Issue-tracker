# Issue Tracker API

A robust RESTful API for managing issues, users, and labels, built with FastAPI and PostgreSQL.

## Features

-   **User Management**: Create and manage users.
-   **Issue Tracking**: Create, update, and track issues with status, priority, and labels.
-   **Commenting**: Add comments to issues.
-   **Reports**: Generate reports on issue status and metrics.
-   **PostgreSQL Support**: Fully dockerized database setup.

## Tech Stack

-   **Framework**: [FastAPI](https://fastapi.tiangolo.com/) (Python 3.10+)
-   **Database**: PostgreSQL 15 (via Docker)
-   **ORM**: SQLAlchemy
-   **Migrations**: Alembic
-   **Validation**: Pydantic

## Prerequisites

-   [Docker Desktop](https://www.docker.com/products/docker-desktop/)
-   And Python 3.10+ installed locally.

## Setup & Installation

1.  **Clone the repository** (if applicable)

2.  **Create a virtual environment**:
    ```bash
    python -m venv venv
    .\venv\Scripts\activate  # Windows
    # source venv/bin/activate  # Mac/Linux
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Running the Application

### 1. Start the Database
Use Docker Compose to start the PostgreSQL container.
```bash
docker compose up -d
```
*Note: The database runs on port **5433** to miss conflicts with default Postgres installations.*

### 2. Run Database Migrations
Initialize the database schema.
```bash
alembic upgrade head
```

### 3. Start the API Server
Run the FastAPI development server.
```bash
uvicorn app.main:app --reload
```

## API Documentation

Once the server is running, you can access the interactive API docs:

-   **Swagger UI**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
-   **ReDoc**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

## Database Management (pgAdmin)
You can manage the database using the web-based pgAdmin interface.

-   **URL**: [http://localhost:5050](http://localhost:5050)
-   **Email**: `admin@admin.com`
-   **Password**: `root`

### Connecting to the Server in pgAdmin
1.  Login with the credentials above.
2.  Right-click **Servers** > **Register** > **Server...**
3.  **General** Tab: Name it `Issue Tracker DB`
4.  **Connection** Tab:
    -   **Host name/address**: `db`
    -   **Port**: `5432` (internal Docker port)
    -   **Maintenance database**: `issue_tracker`
    -   **Username**: `issue_user`
    -   **Password**: `password`
    -   Click **Save**.


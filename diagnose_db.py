from sqlalchemy import create_engine, text
import os

# Try connecting to the default postgres database with default credentials
# This helps check if the server is up but the specific db/user is missing
TEST_URL = "postgresql://postgres:postgres@localhost:5432/postgres"

def test_connection(url, name):
    print(f"Testing connection to {name}...")
    try:
        engine = create_engine(url)
        with engine.connect() as conn:
            result = conn.execute(text("SELECT 1"))
            print(f"SUCCESS: Connected to {name}!")
            return True
    except Exception as e:
        print(f"FAILED: Could not connect to {name}.")
        print(f"Error: {str(e)}")
        return False

if __name__ == "__main__":
    # 1. Test default postgres
    default_ok = test_connection(TEST_URL, "Default 'postgres' DB")
    
    # 2. Test configured app DB
    from app.core.config import DATABASE_URL
    app_db_ok = test_connection(DATABASE_URL, "App 'issue_tracker' DB")
    
    if default_ok and not app_db_ok:
        print("\nDIAGNOSIS: Postgres is running, but 'issue_tracker' DB or 'issue_user' does not exist.")
    elif not default_ok:
        print("\nDIAGNOSIS: Could not connect to Postgres at all. Check if server is running on port 5432.")

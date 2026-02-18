from fastapi.testclient import TestClient
from app.main import app
from app.database import create_db_and_tables # Import to ensure tables can be created

import pytest

# Use the TestClient for synchronous testing of FastAPI app
client = TestClient(app)

# Fixture to set up and tear down the database for tests
@pytest.fixture(name="session")
def session_fixture():
    create_db_and_tables()
    yield
    # Optionally, drop tables after tests if needed, but in-memory SQLite usually cleans up itself.
    # For PostgreSQL, you'd want to manage transactions or drop tables explicitly.

def test_create_task_api_failing():
    # This test expects the API endpoint /tasks to not exist yet,
    # or to not correctly handle POST requests.
    # We expect a 404 Not Found or 405 Method Not Allowed initially.
    response = client.post("/tasks", json={"title": "Test Task"})
    assert (response.status_code == 404 or response.status_code == 405), \
        f"Expected 404 or 405, but got {response.status_code}"

def test_create_task_invalid_data_failing():
    # This test expects the API endpoint to fail validation if data is invalid.
    # We expect a 422 Unprocessable Entity if implemented, or 404/405 if endpoint is missing.
    response = client.post("/tasks", json={"description": "No title provided"})
    assert (response.status_code == 404 or \
           response.status_code == 405 or \
           response.status_code == 422), \
           f"Expected 404, 405 or 422, but got {response.status_code}"
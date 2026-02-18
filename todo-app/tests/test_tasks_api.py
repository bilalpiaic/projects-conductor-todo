from fastapi.testclient import TestClient
from app.main import app
from app.database import create_db_and_tables, engine # Import engine for drop_all
from sqlmodel import SQLModel, Session, select # Import SQLModel to access metadata for table creation

import pytest
import os
from datetime import datetime
from uuid import UUID

# Use the TestClient for synchronous testing of FastAPI app
client = TestClient(app)

# Fixture to set up and tear down the database for tests
@pytest.fixture(name="session_setup")
def session_setup_fixture():
    # Ensure the test database is used
    os.environ["DATABASE_URL"] = "postgresql://user:password@localhost:5432/test_todoapp"
    SQLModel.metadata.drop_all(engine) # Drop tables for a clean slate
    create_db_and_tables() # Create tables defined by SQLModel
    yield
    SQLModel.metadata.drop_all(engine) # Clean up tables after test

def test_create_task_api_success(session_setup):
    # This test expects the API endpoint /tasks to successfully create a task
    response = client.post("/tasks", json={"title": "Test Task", "description": "This is a test task"})
    assert response.status_code == 201
    task_data = response.json()
    assert task_data["title"] == "Test Task"
    assert task_data["description"] == "This is a test task"
    assert "id" in task_data
    assert "created_at" in task_data
    assert "updated_at" in task_data

def test_create_task_invalid_data_success(session_setup):
    # This test expects the API endpoint to fail validation if data is invalid.
    response = client.post("/tasks", json={"description": "No title provided"})
    assert response.status_code == 422 # Unprocessable Entity
    error_detail = response.json()["detail"]
    assert any(err["loc"] == ["body", "title"] for err in error_detail)

# Helper for GET /tasks endpoints
def get_all_tasks():
    response = client.get("/tasks")
    assert response.status_code == 200
    return response.json()

def test_read_tasks_empty(session_setup):
    # This test expects no tasks to be returned when the database is empty
    tasks = get_all_tasks()
    assert tasks == []

def test_read_tasks_with_data(session_setup):
    # This test expects tasks to be returned when data exists
    client.post("/tasks", json={"title": "Task 1"})
    client.post("/tasks", json={"title": "Task 2"})
    
    tasks = get_all_tasks()
    assert len(tasks) == 2
    assert tasks[0]["title"] == "Task 1"
    assert tasks[1]["title"] == "Task 2"

def test_read_task_by_id(session_setup):
    # Test reading a single task by ID
    post_response = client.post("/tasks", json={"title": "Specific Task"})
    task_id = post_response.json()["id"]

    get_response = client.get(f"/tasks/{task_id}")
    assert get_response.status_code == 200
    retrieved_task = get_response.json()
    assert retrieved_task["title"] == "Specific Task"
    assert retrieved_task["id"] == task_id

def test_read_task_nonexistent_id(session_setup):
    # Test reading a task with a non-existent ID
    non_existent_id = UUID("12345678-1234-5678-1234-567812345678")
    response = client.get(f"/tasks/{non_existent_id}")
    assert response.status_code == 404

def test_update_task_api_success(session_setup):
    # Create a task first
    post_response = client.post("/tasks", json={"title": "Task to Update", "description": "Original description"})
    task_id = post_response.json()["id"]
    original_updated_at = post_response.json()["updated_at"]

    # Attempt to update the task
    update_data = {"title": "Updated Task Title", "completed": True, "description": "New description"}
    response = client.put(f"/tasks/{task_id}", json=update_data)

    assert response.status_code == 200
    updated_task = response.json()
    assert updated_task["id"] == task_id
    assert updated_task["title"] == "Updated Task Title"
    assert updated_task["completed"] is True
    assert updated_task["description"] == "New description"
    assert updated_task["updated_at"] > original_updated_at # Check if updated_at is newer

def test_partial_update_task_api_success(session_setup):
    # Create a task first
    post_response = client.post("/tasks", json={"title": "Partial Update Task", "description": "Old description", "completed": False})
    task_id = post_response.json()["id"]
    original_updated_at = post_response.json()["updated_at"]

    # Attempt a partial update
    partial_update_data = {"completed": True}
    response = client.put(f"/tasks/{task_id}", json=partial_update_data)

    assert response.status_code == 200
    updated_task = response.json()
    assert updated_task["id"] == task_id
    assert updated_task["title"] == "Partial Update Task" # Title should remain unchanged
    assert updated_task["completed"] is True
    assert updated_task["description"] == "Old description" # Description should remain unchanged
    assert updated_task["updated_at"] > original_updated_at

def test_update_task_nonexistent_id_failure(session_setup):
    non_existent_id = UUID("12345678-1234-5678-1234-567812345678")
    update_data = {"title": "Should Not Update"}
    response = client.put(f"/tasks/{non_existent_id}", json=update_data)

    assert response.status_code == 404
    assert response.json()["detail"] == "Task not found"

def test_delete_task_api_failing(session_setup):
    # Create a task first
    post_response = client.post("/tasks", json={"title": "Task to Delete"})
    task_id = post_response.json()["id"]

    # Attempt to delete the task
    response = client.delete(f"/tasks/{task_id}")

    # Expecting 404 Not Found or 405 Method Not Allowed initially
    assert (response.status_code == 404 or response.status_code == 405), \
        f"Expected 404 or 405, but got {response.status_code}"

def test_delete_task_nonexistent_id_failing(session_setup):
    non_existent_id = UUID("12345678-1234-5678-1234-567812345678")
    response = client.delete(f"/tasks/{non_existent_id}")

    # Expecting 404 Not Found or 405 Method Not Allowed initially
    assert (response.status_code == 404 or response.status_code == 405), \
        f"Expected 404 or 405, but got {response.status_code}"

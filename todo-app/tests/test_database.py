import os
import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.exc import OperationalError
from sqlmodel import SQLModel, Session, select
from app.database import engine, get_session
from app.models import Task # Now we can import Task

# This should be a test-specific database URL.
# For now, we'll use a dummy one that will still require a running DB to pass.
TEST_DATABASE_URL = "postgresql://user:password@localhost:5432/test_todoapp"

def test_create_db_and_tables():
    # This test will attempt to create tables.
    # It requires a running PostgreSQL instance at TEST_DATABASE_URL
    # and a valid SQLModel metadata.
    # For now, we just ensure the function can be called without immediate errors.
    os.environ["DATABASE_URL"] = TEST_DATABASE_URL
    try:
        SQLModel.metadata.drop_all(engine) # Clean up existing tables for a fresh start
        SQLModel.metadata.create_all(engine)
        # If no exceptions, consider it a success for now.
        assert True
    except Exception as e:
        pytest.fail(f"Database table creation failed: {e}")

def test_get_session():
    # This test verifies that a session can be obtained.
    # It requires a running PostgreSQL instance at TEST_DATABASE_URL.
    os.environ["DATABASE_URL"] = TEST_DATABASE_URL
    try:
        session = next(get_session())
        assert isinstance(session, Session)
        # Attempt a dummy query to ensure the session is active
        session.execute(text("SELECT 1"))
    except OperationalError as e:
        pytest.fail(f"Could not get a database session: {e}. Is PostgreSQL running at {TEST_DATABASE_URL}?")
    except Exception as e:
        pytest.fail(f"Getting session failed: {e}")

def test_create_task_success():
    os.environ["DATABASE_URL"] = TEST_DATABASE_URL
    SQLModel.metadata.create_all(engine) # Ensure tables are created
    
    with Session(engine) as session:
        task_1 = Task(title="Task 1", description="Description for task 1")
        task_2 = Task(title="Task 2")
        session.add(task_1)
        session.add(task_2)
        session.commit()

        session.refresh(task_1)
        session.refresh(task_2)

        assert task_1.id is not None
        assert task_1.title == "Task 1"
        assert task_2.id is not None
        assert task_2.title == "Task 2"

def test_get_task_by_id():
    os.environ["DATABASE_URL"] = TEST_DATABASE_URL
    SQLModel.metadata.create_all(engine) # Ensure tables are created
    
    with Session(engine) as session:
        task_1 = Task(title="Task to retrieve", description="Description for task to retrieve")
        session.add(task_1)
        session.commit()
        session.refresh(task_1)

        retrieved_task = session.exec(select(Task).where(Task.id == task_1.id)).first()

        assert retrieved_task is not None
        assert retrieved_task.id == task_1.id
        assert retrieved_task.title == "Task to retrieve"

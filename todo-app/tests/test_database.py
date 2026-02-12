import os
import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.exc import OperationalError
from sqlmodel import SQLModel, Session
from app.database import engine, get_session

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

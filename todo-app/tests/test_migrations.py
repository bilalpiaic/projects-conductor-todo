import subprocess
import pytest
import os
from pathlib import Path

# Assuming alembic.ini and the alembic directory are in the project root
ALEMBIC_INI_PATH = "alembic.ini"
ALEMBIC_VERSIONS_PATH = "alembic/versions"

def test_alembic_revision_success():
    # This test assumes Alembic has been initialized and a revision generated.
    # We check for the existence of the migration file.
    migration_files = list(Path(ALEMBIC_VERSIONS_PATH).glob("*.py"))
    assert len(migration_files) > 0, "No Alembic migration file found."

def test_alembic_upgrade_success():
    # This test applies the migrations to the test database.
    # It assumes the test database is running and configured in alembic.ini.
    os.environ["DATABASE_URL"] = "postgresql://user:password@localhost:5432/test_todoapp" # Ensure correct DB for test
    try:
        # Run alembic upgrade head
        result = subprocess.run(
            [".venv/bin/alembic", "upgrade", "head"],
            check=True,  # This will raise CalledProcessError if it fails
            capture_output=True,
            text=True,
            env={**os.environ, "PYTHONPATH": "."} # Ensure alembic can find app modules
        )
        # If check=True, and no CalledProcessError is raised, the command succeeded.
        # We can optionally check for specific output in result.stdout or result.stderr if needed.
        # For now, just ensuring it runs without error is sufficient.
        assert result.returncode == 0, f"Alembic upgrade failed with return code {result.returncode}. Stderr: {result.stderr}"
    except subprocess.CalledProcessError as e:
        pytest.fail(f"Alembic upgrade command failed: {e.stderr}")

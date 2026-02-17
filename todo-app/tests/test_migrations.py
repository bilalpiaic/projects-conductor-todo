import subprocess
import pytest
import os

def test_alembic_revision_failing():
    # This test expects `alembic revision` to fail if Alembic is not initialized.
    assert False, "Forcing a failure to confirm test execution in Red phase"

def test_alembic_upgrade_failing():
    # This test expects `alembic upgrade head` to fail if no migrations exist
    # or if Alembic is not initialized.
    with pytest.raises(subprocess.CalledProcessError):
        subprocess.run(["alembic", "upgrade", "head"], check=True, capture_output=True)
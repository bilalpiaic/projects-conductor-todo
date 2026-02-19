import os

def test_frontend_scaffolded():
    assert os.path.exists("frontend/package.json"), "frontend/package.json does not exist. Frontend project not scaffolded."

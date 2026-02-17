#!/bin/bash

# Exit immediately if a command exits with a non-zero status.
set -e

# Define the virtual environment directory
VENV_DIR=".venv"

# Create a uv virtual environment if it doesn't exist
if [ ! -d "$VENV_DIR" ]; then
    echo "Creating uv virtual environment..."
    uv venv "$VENV_DIR"
fi

# Activate the virtual environment
source "$VENV_DIR/bin/activate"

# Install main dependencies using uv
echo "Installing main dependencies with uv..."
uv pip install fastapi "uvicorn[standard]"

# Install dev dependencies using uv
echo "Installing dev dependencies with uv..."
uv pip install pytest httpx

# Run the FastAPI application using uvicorn
echo "Starting FastAPI application..."
uvicorn app.main:app --host 127.0.0.1 --port 8000
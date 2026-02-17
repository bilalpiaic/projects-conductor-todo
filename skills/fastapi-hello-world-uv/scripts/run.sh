#!/bin/bash

# Create a virtual environment using uv if it doesn't exist
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment with uv..."
    uv venv
fi

# Activate the virtual environment
source .venv/bin/activate

# Install dependencies using uv
echo "Installing dependencies with uv..."
uv pip install -r requirements.txt

# Run the FastAPI application with uvicorn
echo "Running FastAPI application with uvicorn..."
uvicorn main:app --reload --port 8000
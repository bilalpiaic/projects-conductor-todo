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

# Install all project dependencies (main and dev) using uv
echo "Installing all project dependencies with uv..."
uv pip install -e ".[dev]"

# Run pytest
echo "Running pytest tests..."
pytest "$@"

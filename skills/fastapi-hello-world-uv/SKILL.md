---
name: fastapi-hello-world-uv
description: Creates a basic FastAPI 'Hello World' application using the uv package manager and uvicorn server in a Python environment. Use this skill to quickly scaffold a new FastAPI project with a minimal setup.
---

# FastAPI Hello World (uv environment)

## Overview

This skill creates a simple FastAPI "Hello World" application. It sets up a `uv` virtual environment, installs `fastapi` and `uvicorn`, and provides a `main.py` with a basic endpoint and a `run.sh` script to start the application.

## How to use this skill

1.  **Run the skill**: The skill will create a `main.py` file, a `requirements.txt` file, and a `scripts/run.sh` script in your current working directory.
2.  **Make the run script executable**:
    ```bash
    chmod +x ./scripts/run.sh
    ```
3.  **Run the application**:
    ```bash
    ./scripts/run.sh
    ```
    This will:
    *   Create a `.venv` virtual environment using `uv`.
    *   Install `fastapi` and `uvicorn` from `requirements.txt` into the virtual environment.
    *   Start the FastAPI application using `uvicorn` with auto-reload enabled.
4.  **Access the application**: Open your web browser and navigate to `http://127.0.0.1:8000`. You should see `{"message": "Hello World"}`.

## Resources

### scripts/
- `run.sh`: A bash script to set up the `uv` environment, install dependencies, and run the FastAPI application.

### assets/
- `main.py`: The main FastAPI application file with a simple "Hello World" endpoint.
- `requirements.txt`: Specifies the Python dependencies (`fastapi`, `uvicorn`).

---
name: fastapi-uv
description: Scaffolds a minimal, production-ready FastAPI project using the latest Python version and the uv environment. Use this skill when you need to quickly set up a new FastAPI project with best practices, including dependency management with uv, a basic application structure, health-check endpoint, and integrated testing with pytest.
---

# FastAPI uv Project Scaffolding

## Overview

This skill enables rapid creation of a FastAPI project optimized for speed, simplicity, and modern Python best practices. It sets up a new project with `uv` for virtual environment and dependency management, includes FastAPI, uvicorn, and pytest, and provides ready-to-run scripts for starting the application and executing tests.

## Features

This skill provides the following capabilities for a new FastAPI project:

### 1. `uv` Project Initialization
- Sets up a `uv` virtual environment and configures `pyproject.toml` for dependency management.

### 2. Core Dependencies
- Installs `fastapi` for building web APIs.
- Installs `uvicorn[standard]` as the ASGI server.
- Installs `pytest` and `httpx` for testing.

### 3. Clean Project Structure
- Creates a standard project layout with `app/main.py` and `tests/test_main.py`.

### 4. Basic FastAPI Application
- `app/main.py` includes a basic FastAPI app with a root endpoint (`/`) and a health-check endpoint (`/health`).

### 5. Integrated Testing
- `tests/test_main.py` contains example `pytest` tests for the root and health-check endpoints, using `httpx` for asynchronous requests.

### 6. Ready-to-Run Scripts
- `scripts/run.sh`: Activates the `uv` environment, installs dependencies, and starts the FastAPI application using `uvicorn`.
- `scripts/test.sh`: Activates the `uv` environment, installs dependencies, and runs `pytest` tests.

## Usage

To use this skill, the agent will:
1. Initialize the project structure.
2. Populate `pyproject.toml` with project metadata and dependencies.
3. Create `app/main.py` with the basic FastAPI application.
4. Create `tests/test_main.py` with example tests.
5. Create `scripts/run.sh` to start the application.
6. Create `scripts/test.sh` to run the tests.
7. Provide instructions to the user on how to run and test their new FastAPI project.

## Resources

This skill bundles the following resources to facilitate project scaffolding:

### `pyproject.toml`
A minimal `pyproject.toml` file that defines project metadata and specifies `fastapi`, `uvicorn[standard]`, `pytest`, and `httpx` as dependencies. It also configures `pytest`.

### `app/main.py`
The main application file containing a basic FastAPI instance with two endpoints: `/` (Hello World) and `/health` (status check).

### `tests/test_main.py`
Contains asynchronous tests for the `/` and `/health` endpoints using `pytest` and `httpx`.

### `scripts/run.sh`
A shell script to set up the `uv` virtual environment, install all project dependencies, and launch the FastAPI application using `uvicorn`.

### `scripts/test.sh`
A shell script to set up the `uv` virtual environment, install all project dependencies, and execute the `pytest` test suite.
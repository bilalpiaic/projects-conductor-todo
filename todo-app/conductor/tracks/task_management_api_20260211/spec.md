# Specification: Implement core API for task management (add, edit, delete tasks)

## 1. Introduction
This specification outlines the requirements for implementing the core API functionalities for a task management system. The API will allow users to create, retrieve, update, and delete tasks.

## 2. API Endpoints

### 2.1. Create Task
-   **Endpoint:** `POST /tasks`
-   **Description:** Creates a new task.
-   **Request Body:**
    ```json
    {
        "title": "string",
        "description": "string (optional)",
        "due_date": "datetime (optional)",
        "category": "string (optional)"
    }
    ```
-   **Response:**
    -   `201 Created`: Returns the newly created task object.
    -   `400 Bad Request`: If validation fails.

### 2.2. Get All Tasks
-   **Endpoint:** `GET /tasks`
-   **Description:** Retrieves a list of all tasks.
-   **Query Parameters:**
    -   `category`: Filter tasks by category.
    -   `due_date_before`: Filter tasks due before a specific date.
    -   `due_date_after`: Filter tasks due after a specific date.
-   **Response:**
    -   `200 OK`: Returns an array of task objects.

### 2.3. Get Task by ID
-   **Endpoint:** `GET /tasks/{task_id}`
-   **Description:** Retrieves a single task by its ID.
-   **Response:**
    -   `200 OK`: Returns the task object.
    -   `404 Not Found`: If the task does not exist.

### 2.4. Update Task
-   **Endpoint:** `PUT /tasks/{task_id}`
-   **Description:** Updates an existing task.
-   **Request Body:** (Partial updates allowed)
    ```json
    {
        "title": "string (optional)",
        "description": "string (optional)",
        "due_date": "datetime (optional)",
        "category": "string (optional)",
        "completed": "boolean (optional)"
    }
    ```
-   **Response:**
    -   `200 OK`: Returns the updated task object.
    -   `404 Not Found`: If the task does not exist.
    -   `400 Bad Request`: If validation fails.

### 2.5. Delete Task
-   **Endpoint:** `DELETE /tasks/{task_id}`
-   **Description:** Deletes a task by its ID.
-   **Response:**
    -   `204 No Content`: If the task was successfully deleted.
    -   `404 Not Found`: If the task does not exist.

## 3. Data Model
-   **Task Object:**
    -   `id`: Unique identifier (UUID)
    -   `title`: String (required)
    -   `description`: String (optional)
    -   `due_date`: Datetime (optional)
    -   `category`: String (optional)
    -   `completed`: Boolean (default: false)
    -   `created_at`: Datetime
    -   `updated_at`: Datetime

## 4. Technologies
-   **Programming Language:** Python
-   **Web Framework:** FastAPI
-   **Database:** PostgreSQL (using an ORM like SQLAlchemy/SQLModel)

## 5. Security Considerations
-   Input validation on all API endpoints.
-   Authentication and authorization to be considered in future tracks.

## 6. Error Handling
-   Standard HTTP status codes for responses.
-   Clear, descriptive error messages in JSON format.

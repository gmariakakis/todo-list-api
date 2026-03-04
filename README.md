# Todo List REST API

A simple REST API for managing todos, built with FastAPI, SQLAlchemy, SQLite, and Pydantic.

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- pytest

## Project Structure

- `main.py`: App entrypoint used for local development (`uvicorn main:app --reload`)
- `app/routes/todos.py`: Todo API endpoints
- `app/crud/todo.py`: Database CRUD logic
- `app/models/todo.py`: SQLAlchemy model
- `app/schemas/todo.py`: Pydantic request/response schemas
- `tests/test_todos.py`: API tests

## Installation

1. Create and activate a virtual environment (recommended).
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the API

Start the development server:

```bash
uvicorn main:app --reload
```

Default base URL:

```text
http://127.0.0.1:8000
```

Health check:

```bash
curl http://127.0.0.1:8000/health
```

## API Endpoints

When running with `uvicorn main:app --reload`, todo endpoints are prefixed with `/api/todos`.

### 1. Create Todo

- Method: `POST`
- URL: `/api/todos`

Example request:

```bash
curl -X POST "http://127.0.0.1:8000/api/todos" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Buy milk",
    "description": "From the store"
  }'
```

Example request body:

```json
{
  "title": "Buy milk",
  "description": "From the store"
}
```

Example response (`201 Created`):

```json
{
  "title": "Buy milk",
  "description": "From the store",
  "id": 1,
  "completed": false,
  "created_at": "2026-03-04T11:30:00.000000"
}
```

### 2. List Todos

- Method: `GET`
- URL: `/api/todos`
- Query params:
- `skip` (default: `0`)
- `limit` (default: `100`)

Example request:

```bash
curl "http://127.0.0.1:8000/api/todos?skip=0&limit=10"
```

Example response (`200 OK`):

```json
[
  {
    "title": "Buy milk",
    "description": "From the store",
    "id": 1,
    "completed": false,
    "created_at": "2026-03-04T11:30:00.000000"
  }
]
```

### 3. Get Todo by ID

- Method: `GET`
- URL: `/api/todos/{todo_id}`

Example request:

```bash
curl "http://127.0.0.1:8000/api/todos/1"
```

Example response (`200 OK`):

```json
{
  "title": "Buy milk",
  "description": "From the store",
  "id": 1,
  "completed": false,
  "created_at": "2026-03-04T11:30:00.000000"
}
```

Not found response (`404 Not Found`):

```json
{
  "detail": "Todo not found"
}
```

### 4. Update Todo

- Method: `PUT`
- URL: `/api/todos/{todo_id}`

Example request:

```bash
curl -X PUT "http://127.0.0.1:8000/api/todos/1" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Buy oat milk",
    "description": "Unsweetened"
  }'
```

Example request body:

```json
{
  "title": "Buy oat milk",
  "description": "Unsweetened"
}
```

Example response (`200 OK`):

```json
{
  "title": "Buy oat milk",
  "description": "Unsweetened",
  "id": 1,
  "completed": false,
  "created_at": "2026-03-04T11:30:00.000000"
}
```

### 5. Delete Todo

- Method: `DELETE`
- URL: `/api/todos/{todo_id}`

Example request:

```bash
curl -X DELETE "http://127.0.0.1:8000/api/todos/1"
```

Example response:

- Status: `204 No Content`
- Body: empty

## Run Tests

Run the test suite with:

```bash
pytest
```

## Interactive API Docs

Once the app is running, FastAPI docs are available at:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

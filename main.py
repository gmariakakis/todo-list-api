from fastapi import FastAPI

from app.database import create_tables
from app.routes.todos import router as todos_router

app = FastAPI(title="Todo List API")

app.include_router(todos_router, prefix="/api/todos")


@app.on_event("startup")
def on_startup() -> None:
    """Create database tables when the application starts."""
    create_tables()


@app.get("/health")
def health_check():
    """Return a simple health status payload."""
    return {"status": "ok"}

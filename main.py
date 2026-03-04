from fastapi import FastAPI

from app.database import create_tables
from app.routes.todos import router as todos_router

app = FastAPI(title="Todo List API")

app.include_router(todos_router, prefix="/api/todos")


@app.on_event("startup")
def on_startup() -> None:
    create_tables()


@app.get("/health")
def health_check():
    return {"status": "ok"}

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.todo import Todo
from app.schemas.todo import TodoCreate, TodoUpdate


def create_todo(db: Session, todo: TodoCreate) -> Todo:
    """Insert a new todo row and return the created model instance."""
    db_todo = Todo(**todo.model_dump())
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo


def get_todos(db: Session, skip: int = 0, limit: int = 100) -> list[Todo]:
    """Return todos with offset/limit pagination."""
    return db.query(Todo).offset(skip).limit(limit).all()


def get_todo(db: Session, todo_id: int) -> Todo:
    """Return one todo by ID or raise an HTTP 404 error."""
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo


def update_todo(db: Session, todo_id: int, todo_update: TodoUpdate) -> Todo:
    """Apply partial updates to an existing todo and return the updated row."""
    todo = get_todo(db, todo_id)
    update_data = todo_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(todo, key, value)
    db.commit()
    db.refresh(todo)
    return todo


def delete_todo(db: Session, todo_id: int) -> None:
    """Delete a todo by ID; raises 404 when the row does not exist."""
    todo = get_todo(db, todo_id)
    db.delete(todo)
    db.commit()

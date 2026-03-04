from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.crud.todo import create_todo, delete_todo, get_todo, get_todos, update_todo
from app.database.session import get_db
from app.schemas.todo import TodoCreate, TodoResponse, TodoUpdate

router = APIRouter()


@router.post("", response_model=TodoResponse, status_code=status.HTTP_201_CREATED)
def create(todo: TodoCreate, db: Session = Depends(get_db)):
    """Create a new todo and return the persisted record."""
    return create_todo(db, todo)


@router.get("", response_model=list[TodoResponse])
def list_todos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Return a paginated list of todos using skip/limit query parameters."""
    return get_todos(db, skip=skip, limit=limit)


@router.get("/{todo_id}", response_model=TodoResponse)
def get_one(todo_id: int, db: Session = Depends(get_db)):
    """Fetch a single todo by ID or raise 404 if it does not exist."""
    return get_todo(db, todo_id)


@router.put("/{todo_id}", response_model=TodoResponse)
def update(todo_id: int, todo: TodoUpdate, db: Session = Depends(get_db)):
    """Update a todo by ID with the provided fields and return the result."""
    return update_todo(db, todo_id, todo)


@router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(todo_id: int, db: Session = Depends(get_db)):
    """Delete a todo by ID and return no content."""
    delete_todo(db, todo_id)

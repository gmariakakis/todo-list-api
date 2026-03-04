from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class TodoBase(BaseModel):
    title: str
    description: Optional[str] = None


class TodoCreate(TodoBase):
    pass


class TodoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None


class TodoResponse(TodoBase):
    id: int
    completed: bool
    created_at: datetime

    class Config:
        orm_mode = True

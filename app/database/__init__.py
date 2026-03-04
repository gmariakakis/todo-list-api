from app.database.base import Base, engine
from app.models.todo import Todo


def create_tables() -> None:
    Base.metadata.create_all(bind=engine)


__all__ = ["Todo", "create_tables"]

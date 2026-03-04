import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database.base import Base
from app.database.session import get_db
from app.main import app

SQLALCHEMY_TEST_URL = "sqlite:///:memory:"
engine = create_engine(SQLALCHEMY_TEST_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client():
    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


def test_create_todo(client):
    response = client.post("/todos", json={"title": "Buy milk", "description": "From the store"})
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Buy milk"
    assert data["description"] == "From the store"
    assert data["completed"] is False
    assert "id" in data
    assert "created_at" in data


def test_list_todos(client):
    for i in range(3):
        client.post("/todos", json={"title": f"Todo {i}"})

    response = client.get("/todos")
    assert response.status_code == 200
    assert len(response.json()) == 3

    response = client.get("/todos?skip=1&limit=1")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_todo(client):
    todo_id = client.post("/todos", json={"title": "Get me"}).json()["id"]

    response = client.get(f"/todos/{todo_id}")
    assert response.status_code == 200
    assert response.json()["title"] == "Get me"

    response = client.get("/todos/9999")
    assert response.status_code == 404


def test_update_todo(client):
    todo_id = client.post("/todos", json={"title": "Original"}).json()["id"]

    response = client.put(f"/todos/{todo_id}", json={"title": "Updated"})
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated"
    assert data["id"] == todo_id


def test_delete_todo(client):
    todo_id = client.post("/todos", json={"title": "Delete me"}).json()["id"]

    response = client.delete(f"/todos/{todo_id}")
    assert response.status_code == 204

    response = client.get(f"/todos/{todo_id}")
    assert response.status_code == 404


def test_invalid_input(client):
    response = client.post("/todos", json={})
    assert response.status_code == 422

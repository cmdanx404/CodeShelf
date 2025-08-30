from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_task():
    response = client.post("/tasks/", json={"title": "Test Task", "description": "Sample", "category": "daily"})
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test Task"
    assert data["completed"] is False

def test_get_tasks():
    response = client.get("/tasks/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_send_message():
    response = client.post("/messages/", json={"sender_role": "guest", "content": "Hello Admin"})
    assert response.status_code == 200
    data = response.json()
    assert data["sender_role"] == "guest"

def test_get_messages():
    response = client.get("/messages/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

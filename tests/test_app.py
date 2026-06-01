import pytest
from unittest.mock import patch
from datetime import datetime
import app as flask_app


@pytest.fixture
def client():
    flask_app.app.config["TESTING"] = True
    with flask_app.app.test_client() as client:
        yield client


def test_index_returns_200(client):
    mock_tasks = [(1, "Buy milk", "pending", datetime(2026, 6, 1, 10, 0))]
    with patch("app.db.list_tasks", return_value=mock_tasks):
        response = client.get("/")
    assert response.status_code == 200


def test_index_shows_task_title(client):
    mock_tasks = [(1, "Buy milk", "pending", datetime(2026, 6, 1, 10, 0))]
    with patch("app.db.list_tasks", return_value=mock_tasks):
        response = client.get("/")
    assert b"Buy milk" in response.data


def test_add_task_redirects(client):
    with patch("app.db.add_task", return_value=5):
        response = client.post("/add", data={"title": "New task"})
    assert response.status_code == 302
    assert response.headers["Location"] == "/"


def test_complete_task_redirects(client):
    with patch("app.db.complete_task", return_value=1):
        response = client.post("/complete/1")
    assert response.status_code == 302
    assert response.headers["Location"] == "/"


def test_delete_task_redirects(client):
    with patch("app.db.delete_task", return_value=1):
        response = client.post("/delete/1")
    assert response.status_code == 302
    assert response.headers["Location"] == "/"

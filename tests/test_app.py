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

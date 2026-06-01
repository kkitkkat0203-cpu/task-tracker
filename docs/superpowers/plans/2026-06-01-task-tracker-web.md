# Task Tracker Web Frontend Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a Flask web frontend to the existing Task Tracker CLI so tasks can be managed from a browser.

**Architecture:** A single `app.py` imports `db.py` directly and exposes four routes (GET `/` and POST `/add`, `/complete/<id>`, `/delete/<id>`). A single Jinja2 template (`templates/index.html`) renders all UI. No changes to existing files.

**Tech Stack:** Python, Flask, Jinja2, Tailwind CSS (CDN), pytest + unittest.mock for tests

---

## File Map

| Action | Path | Responsibility |
|--------|------|----------------|
| Create | `app.py` | Flask app, all routes |
| Create | `templates/index.html` | Full page UI with Tailwind |
| Create | `tests/test_app.py` | Route tests using Flask test client |
| Modify | `requirements.txt` | Add `flask` |

---

## Task 1: Install Flask and scaffold the app

**Files:**
- Modify: `requirements.txt`
- Create: `app.py`

- [ ] **Step 1: Add Flask to requirements.txt**

File content after edit:
```
mysql-connector-python
flask
```

- [ ] **Step 2: Install dependencies**

Run:
```
pip install -r requirements.txt
```

Expected: Flask installs successfully.

- [ ] **Step 3: Create `app.py` with GET / route**

```python
from flask import Flask, render_template, request, redirect, url_for
import db

app = Flask(__name__)


@app.route("/")
def index():
    tasks = db.list_tasks()
    return render_template("index.html", tasks=tasks)


if __name__ == "__main__":
    app.run(debug=True)
```

- [ ] **Step 4: Create the `tests/` directory**

```
mkdir tests
```

- [ ] **Step 5: Create `tests/test_app.py` with a failing test for GET /**

```python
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
```

- [ ] **Step 6: Run tests to verify they fail**

Run:
```
pytest tests/test_app.py -v
```

Expected: FAIL — `index.html` template not found yet.

- [ ] **Step 7: Commit**

```
git add app.py requirements.txt tests/test_app.py
git commit -m "feat: scaffold Flask app with GET / route"
```

---

## Task 2: Create the HTML template

**Files:**
- Create: `templates/index.html`

- [ ] **Step 1: Create `templates/index.html`**

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Task Tracker</title>
  <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-gray-100 min-h-screen p-8">
  <div class="max-w-2xl mx-auto">
    <h1 class="text-3xl font-bold text-gray-800 mb-6">Task Tracker</h1>

    <!-- Add task form -->
    <form action="/add" method="POST" class="flex gap-2 mb-8">
      <input
        type="text"
        name="title"
        placeholder="New task..."
        required
        class="flex-1 border border-gray-300 rounded px-4 py-2 focus:outline-none focus:ring-2 focus:ring-blue-400"
      />
      <button type="submit" class="bg-blue-500 hover:bg-blue-600 text-white px-4 py-2 rounded">
        Add
      </button>
    </form>

    <!-- Task list -->
    {% if tasks %}
    <ul class="space-y-2">
      {% for task_id, title, status, created_at in tasks %}
      <li class="bg-white rounded shadow px-4 py-3 flex items-center justify-between">
        <div>
          <span class="{% if status == 'done' %}line-through text-gray-400{% else %}text-gray-800{% endif %}">
            {{ title }}
          </span>
          <span class="ml-2 text-xs text-gray-400">{{ created_at.strftime('%Y-%m-%d %H:%M') }}</span>
        </div>
        <div class="flex gap-2">
          {% if status != 'done' %}
          <form action="/complete/{{ task_id }}" method="POST">
            <button type="submit" class="bg-green-500 hover:bg-green-600 text-white text-sm px-3 py-1 rounded">
              Done
            </button>
          </form>
          {% endif %}
          <form action="/delete/{{ task_id }}" method="POST">
            <button type="submit" class="bg-red-500 hover:bg-red-600 text-white text-sm px-3 py-1 rounded">
              Delete
            </button>
          </form>
        </div>
      </li>
      {% endfor %}
    </ul>
    {% else %}
    <p class="text-gray-500">No tasks yet. Add one above.</p>
    {% endif %}
  </div>
</body>
</html>
```

- [ ] **Step 2: Run tests to verify they now pass**

Run:
```
pytest tests/test_app.py -v
```

Expected: PASS for both `test_index_returns_200` and `test_index_shows_task_title`.

- [ ] **Step 3: Verify manually in browser**

Run:
```
python app.py
```

Open `http://127.0.0.1:5000` in a browser. Confirm the page loads with the header, add form, and task list.

- [ ] **Step 4: Commit**

```
git add templates/index.html
git commit -m "feat: add Jinja2 template with Tailwind UI"
```

---

## Task 3: Add POST routes (add, complete, delete)

**Files:**
- Modify: `app.py`
- Modify: `tests/test_app.py`

- [ ] **Step 1: Add failing tests for POST routes**

Append to `tests/test_app.py`:

```python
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
```

- [ ] **Step 2: Run tests to verify they fail**

Run:
```
pytest tests/test_app.py -v
```

Expected: FAIL — routes `/add`, `/complete/1`, `/delete/1` return 404.

- [ ] **Step 3: Add POST routes to `app.py`**

Replace the contents of `app.py` with:

```python
from flask import Flask, render_template, request, redirect, url_for
import db

app = Flask(__name__)


@app.route("/")
def index():
    tasks = db.list_tasks()
    return render_template("index.html", tasks=tasks)


@app.route("/add", methods=["POST"])
def add():
    title = request.form.get("title", "").strip()
    if title:
        db.add_task(title)
    return redirect(url_for("index"))


@app.route("/complete/<int:task_id>", methods=["POST"])
def complete(task_id):
    db.complete_task(task_id)
    return redirect(url_for("index"))


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete(task_id):
    db.delete_task(task_id)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
```

- [ ] **Step 4: Run all tests to verify they pass**

Run:
```
pytest tests/test_app.py -v
```

Expected: PASS for all 5 tests.

- [ ] **Step 5: Verify manually in browser**

Run:
```
python app.py
```

Open `http://127.0.0.1:5000`. Test the full flow:
- Add a new task → appears in list
- Click "Done" → strikethrough, Done button disappears
- Click "Delete" → task removed from list

- [ ] **Step 6: Commit**

```
git add app.py tests/test_app.py
git commit -m "feat: add POST routes for add, complete, delete"
```

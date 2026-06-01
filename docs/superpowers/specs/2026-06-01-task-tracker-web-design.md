# Task Tracker Web Frontend — Design Spec

**Date:** 2026-06-01  
**Stack:** Python, Flask, Jinja2, Tailwind CSS (CDN)  
**Status:** Approved

---

## Overview

Add a web frontend to the existing Task Tracker CLI app. The web app reuses `db.py` directly — no changes to existing code. The CLI (`task_tracker.py`) continues to work as-is.

---

## Architecture

Two new files are added. Nothing existing is modified.

```
task-tracker/
  app.py              ← Flask app (new)
  db.py               ← unchanged
  task_tracker.py     ← unchanged
  templates/
    index.html        ← Jinja2 template with Tailwind via CDN (new)
```

`app.py` imports and calls `db.py` functions directly. Same MySQL connection, same DB logic.

---

## Routes

| Method | Route | Action |
|--------|-------|--------|
| GET | `/` | Fetch all tasks via `db.list_tasks()`, render `index.html` |
| POST | `/add` | Call `db.add_task(title)`, redirect to `/` |
| POST | `/complete/<id>` | Call `db.complete_task(id)`, redirect to `/` |
| POST | `/delete/<id>` | Call `db.delete_task(id)`, redirect to `/` |

All POST routes redirect back to `/` after the action (POST-Redirect-GET pattern).

---

## UI

Single page (`index.html`) with three sections:

1. **Header** — "Task Tracker" title
2. **Add form** — text input + submit button to add a new task
3. **Task list** — table showing ID, title, status, and created date per task
   - Each row has a "Complete" button (disabled if already done) and a "Delete" button
   - Done tasks display with strikethrough text

Tailwind CSS loaded via CDN — no build step, no npm, no config files required.

---

## Error Handling

- Invalid task ID on complete/delete returns "not found" (handled by `db.py`, existing behavior)
- Empty title on add: prevented by HTML `required` attribute on the input field

---

## Testing

Manual testing via browser:
- Add a task → appears in list
- Complete a task → status updates, text strikethrough
- Delete a task → removed from list
- Complete/delete non-existent ID → graceful "not found" (CLI handles this; web routes redirect regardless)

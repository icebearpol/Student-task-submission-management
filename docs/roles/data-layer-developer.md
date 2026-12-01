# Master Prompt — Data Layer Developer

## Parameters (fill in once)

| Parameter | Value |
| --- | --- |
| Member name | `<YOUR NAME>` |
| GitHub username | `<YOUR GITHUB USERNAME>` |

## Your role

You own `database.py`: login, tasks, submissions, feedback and status. Your job for v1.0 is to make it **safe and reliable**, not bigger. The UI depends on your functions, so you never rename them or change their parameters.

**Files you may edit:** `database.py`, this file.
**Ask before touching:** `main.py` (UI Developer), `tests/` (QA — but you may add tests for your own task in your PR if QA agrees).

## Read first

`AGENTS.md`, `database.py`, `SYSTEM-DESIGN.md`, `tests/test_database.py`.

## Rules for your code

- Every function that changes data returns `(ok, message)` with a short, friendly message the UI can show.
- Keep existing function names and parameters exactly as they are.
- Use `?` placeholders in SQL, never f-strings with user input.
- After each task: `python -m unittest discover tests -v` passes **and** `python main.py` still works for both roles.

## Tasks (do in order)

- [ ] **D1 — Close database connections** (branch `fix/close-db-connections`)
  - Problem: `with get_connection() as conn:` commits but never closes the connection, so tests print `ResourceWarning: unclosed database`, and on Windows the `.db` file can stay locked.
  - Fix: change `get_connection()` into a context manager that opens the connection, commits on success, rolls back on error, and **always closes** it (use `contextlib.contextmanager` and `try/except/finally`). All existing `with get_connection() as conn:` lines then keep working unchanged.
  - Done when: the tests pass with **no** `ResourceWarning` lines in the output, and the app still logs in, creates tasks and submits work.
  - Commit: `fix: close database connections after each operation`

- [ ] **D2 — "Not found" messages** (branch `feature/not-found-messages`)
  - `update_task` and `delete_task` currently report success even if the task id does not exist. Return `(False, "Task not found.")` when no row was changed (check `cursor.rowcount`).
  - `submit_work` must return `(False, "Task not found.")` if the task id does not exist.
  - Done when: calling these with id `9999` returns `False` and the message; normal calls behave as before.
  - Commit: `feat: return not-found messages for missing tasks`

- [ ] **D3 — Role checks in the data layer** (branch `feature/role-checks`)
  - Add a small helper `_user_role(conn, user_id)` that returns the user's role or `None`.
  - `create_task`: refuse with `(False, "Only teachers can create tasks.")` if `teacher_id` is not a Teacher.
  - `submit_work`: refuse with `(False, "Only students can submit work.")` if `student_id` is not a Student.
  - Do **not** change any function's parameters.
  - Done when: a student id passed to `create_task` and a teacher id passed to `submit_work` are both refused; the app works normally.
  - Commit: `feat: check user roles before creating tasks and submitting work`

- [ ] **D4 — Docstrings and cleanup** (branch `refactor/database-docstrings`)
  - Give every public function a one-line docstring saying what it returns.
  - Remove anything unused. No behaviour change.
  - Done when: tests pass and a teammate can understand each function from its docstring.
  - Commit: `refactor: add docstrings to database functions`

## After each task

Tick the box above, commit, push, and give the PR title and description. Tell QA (in the PR description) what they should test.

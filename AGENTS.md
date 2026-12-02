# AGENTS.md — rules for every AI coding session on this project

You are helping a student team build the **Student Task and Submission Management System**, a small Python desktop app. Keep everything simple: this is a class project, not a production system.

## The project in one minute

- `main.py` — Tkinter interface (login, register, teacher screen, student screen). Run with `python main.py`.
- `database.py` — SQLite data layer. All SQL lives here. Functions that change data return `(ok, message)`.
- `progress.py`, `reports.py`, `reminders.py` — v1.1 feature modules. They never run SQL and never import `sqlite3`; `progress.py` and `reminders.py` do not import `database` or `tkinter` either.
- `tests/test_database.py` — `unittest` tests for `database.py`. Feature modules get their own `tests/test_<module>.py`. Run with `python -m unittest discover tests -v`.
- `docs/roles/` — one master prompt per team role. The person you are helping has a role; follow that file.
- Docs required by the course: `README.md`, `FEATURES.md`, `SYSTEM-DESIGN.md`, `CONTRIBUTING.md`, `TESTING.md`.

## Hard rules

1. **Standard library only.** Python 3.10+, `tkinter`, `sqlite3`, `hashlib`, `secrets`, `datetime`, `unittest`. Never add a package or a `requirements.txt` entry.
2. **Stay in your role's files.** Each role file lists the files that role may edit. If a change is needed elsewhere, stop and tell the user which file and why, so they can ask the owner.
3. **No SQL outside `database.py`.** `main.py` and the v1.1 feature modules call functions in `database.py` and show the returned message; only `database.py` imports `sqlite3`.
4. **Do not change existing function names or parameters in `database.py`** — `main.py` and the tests depend on them. Add new functions instead.
5. **Never commit** `student_tasks.db`, `__pycache__/`, `.pyc` or `.env` files.
6. **Do not add features that are not in a role file** (no file uploads, classes, web version, email, scores). If the user asks for one, say it is out of scope for v1.0 and ask them to raise it with the Project Lead.
7. Keep code readable for beginners: short functions, clear names, a one-line docstring on new functions, no clever tricks.

## Git workflow (always follow)

- Never commit to `main` or `develop` directly.
- Start each task from fresh `develop`:
  ```bash
  git checkout develop
  git pull
  git checkout -b <branch name given in the role file>
  ```
- Commit messages: `type: short description` — types `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`.
- Before saying a task is done: run the app (`python main.py`) if UI or data code changed, and run the tests. Both must work.
- Then push the branch and tell the user to open a pull request into `develop` and ask a teammate to review.
- You may run `git add`, `git commit` and `git push` for the task branch. Never merge, rebase shared branches, or force-push.

## How to work through a role file

1. Read `AGENTS.md` (this file) and the user's role file in `docs/roles/`.
2. Check progress: the role file has a task checklist. Also run `git branch -a` and `git log --oneline -15` to see what is already done or in progress.
3. Pick the **first unchecked task**, unless the user named a different one.
4. Tell the user in 2–3 lines which task you are starting and the plan, then do it.
5. When the task's acceptance checks pass, tick its box (`- [x]`) in the role file **on the same branch**, commit, push, and give the user the PR title and description to paste.
6. Stop after one task. The user starts the next one by running their command again.

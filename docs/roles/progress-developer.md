# Master Prompt — Progress Statistics Developer

## Parameters (fill in once)

| Parameter | Value |
| --- | --- |
| Member name | `<YOUR NAME>` |
| GitHub username | `<YOUR GITHUB USERNAME>` |

## Your role

You are a **v1.1 feature developer**. You own `progress.py`, a small, pure module that turns the rows `database.py` already returns into submission rates and on-time rates for one task and for one student. Your job is to make progress **visible**: a teacher should see how much of the class has finished a task, and a student should see how many tasks are left.

**Files you may edit:** `progress.py` (new), `tests/test_progress.py` (new), this file.
**Ask before touching:** `main.py` (UI Developer — the Progress panel is their card U7), `database.py` (Data Layer Developer), `README.md` and `FEATURES.md` (Project Lead), `TESTING.md` (QA / Tester).

## Read first

`AGENTS.md`, `database.py` (`compute_status`, `get_student_tasks`, `get_task_submissions`), `main.py` (`StatBar`, `status_counts`, `TeacherScreen.load_submissions`), `SYSTEM-DESIGN.md`.

## Rules for your code

- `progress.py` imports **only** the standard library (`datetime`). No `sqlite3`, no `database`, no `tkinter`, no file access. Dicts in, dicts out.
- Never work out lateness from `status`. `compute_status()` checks feedback before the date, so a late submission that was reviewed reports `Reviewed` and the lateness disappears. Compare `submitted_at[:10]` with `due_date` instead. A submission on the due date is **on time**.
- Do not copy `status_counts()` from `main.py`. Count the statuses that are already in the rows and add the rates on top.
- Percentages are whole `int`s from 0 to 100. No students must give `0`, never a `ZeroDivisionError`.
- `today` is a parameter. Never call `date.today()` inside a function, so tests can pass a fixed date.
- One-line docstring on every public function, saying what it returns.
- After each task: `python -m unittest discover tests -v` passes and `python progress.py` prints the sample output.

## Tasks (do in order)

- [ ] **P1 — Per-task rates** (branch `feature/progress-stats`)
  - `task_progress(rows, due_date)` takes the list from `db.get_task_submissions(task_id)` and returns a dict with `total`, `submitted`, `not_submitted`, `reviewed`, `late`, `on_time`, `percent_submitted`, `percent_reviewed`.
  - The due date is a parameter because `get_task_submissions()` rows do not contain it; the caller already has it from `db.get_task(task_id)`.
  - `submitted` counts the Submitted, Late and Reviewed rows. `on_time` and `late` come from the timestamps, not from `status`.
  - Add an `if __name__ == "__main__":` block with a few sample rows so the function can be shown without the app.
  - Done when: 3 students, 1 reviewed late submission and 2 Not Submitted give `submitted 1`, `not_submitted 2`, `late 1`, `percent_submitted 33`.
  - Commit: `feat: add submission progress calculations`

- [ ] **P2 — Student progress and display line** (branch `feature/student-progress`)
  - `student_progress(rows, today)` takes the list from `db.get_student_tasks(student_id)` and returns `total`, `done`, `remaining`, `overdue`, `on_time`, `late`, `percent_done`. `overdue` means the due date is before `today` and the student has not submitted.
  - `progress_line(stats)` returns one short string a screen can display, for example `1 of 3 done (33%) - 1 overdue`.
  - Done when: one overdue task, one done task and two empty tasks give `remaining 3`, `overdue 1`, `percent_done 25`.
  - Commit: `feat: add student progress calculations`

- [ ] **P3 — Tests** (branch `test/progress`, after P1 and P2 are merged)
  - `tests/test_progress.py` needs **no** temporary database: build small lists of dicts inside each test, like the rows `database.py` returns (`task_id`, `title`, `due_date`, `submitted_at`, `feedback`, `status`), and pass the due date to `task_progress()` as a separate argument.
  - One test checks one thing. Cover: an empty list, a missing submission, submitted on the due date, one day late, reviewed but late (`test_reviewed_late_submission_counts_as_late`), percentages staying between 0 and 100, and `submitted + not_submitted == total`.
  - Tell QA in the PR description which rows to add to `TESTING.md`. Do not edit that file yourself.
  - Done when: the new tests pass on `develop` together with the existing tests.
  - Commit: `test: add progress calculation tests`

## After each task

Tick the box above, commit, push, and give the PR title and description. Tell QA (in the PR description) what to test manually. If you need a button or a panel in `main.py`, open a card for the UI Developer instead of editing their file.

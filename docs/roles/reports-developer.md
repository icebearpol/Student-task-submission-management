# Master Prompt — Reporting Developer

## Parameters (fill in once)

| Parameter | Value |
| --- | --- |
| Member name | `<YOUR NAME>` |
| GitHub username | `<YOUR GITHUB USERNAME>` |

## Your role

You are a **v1.1 feature developer**. You own `reports.py`: it writes the data the app already shows into a CSV file a teacher or a student can open in Excel. Your job is to make the data **leave the window**, without changing anything in the database.

**Files you may edit:** `reports.py` (new), `tests/test_reports.py` (new), this file.
**Ask before touching:** `main.py` (UI Developer — the export buttons are their card U5), `database.py` (Data Layer Developer), `README.md` and `FEATURES.md` (Project Lead), `TESTING.md` (QA / Tester).

## Read first

`AGENTS.md`, `database.py` (`get_task`, `get_task_submissions`, `get_student_tasks`), `main.py` (`TeacherScreen.load_submissions`, `StudentScreen.refresh_tasks`), `tests/test_database.py`.

## Rules for your code

- Standard library only: `csv`, `os`, `sys`, `argparse`. **No SQL and no `sqlite3`**: call functions in `database.py` instead.
- Do not change or rename anything in `database.py`. If you need data the app cannot get, ask the Data Layer Developer for a **new** function (a new card, not an edit).
- Functions that write a file return `(ok, message)` with a short, friendly message, the same way `database.py` does.
- Write CSV with `csv.writer`, `newline=""` and `encoding="utf-8-sig"` so Excel on Windows shows accents correctly.
- A blank path returns `(False, "Choose a file name first.")`. Create the parent folder only if it is missing, and never delete an existing file silently.
- One-line docstring on every public function, saying what it returns.
- After each task: `python -m unittest discover tests -v` passes and the command-line mode runs.

## Tasks (do in order)

- [ ] **R1 — Task report export** (branch `feature/csv-export`)
  - `export_task_report(task_id, path)` uses `db.get_task()` and `db.get_task_submissions()` and writes one row per student: `Student, Username, Status, Submitted at, Feedback`.
  - Students who have not submitted still get a row, with `Not Submitted` and empty work. An unknown task id returns `(False, "Task not found.")`.
  - Done when: exporting a task with three students opens in Excel with every column filled, one row per student, and the Not Submitted student is included.
  - Commit: `feat: export task submissions to csv`

- [ ] **R2 — Student report and command line** (branch `feature/student-report`)
  - `export_student_report(student_id, student_name, path)` uses `db.get_student_tasks()` and writes `Task, Due date, Status, Submitted at, Feedback` for that student.
  - The name is a parameter because `database.py` has no `get_user()` function. Do not add one yourself.
  - Add an `if __name__ == "__main__":` block with `argparse`: `python reports.py --task 1 --out report.csv` and `python reports.py --student 2 --name "Ana Demo" --out ana.csv`. Print the returned message and exit with code 1 when `ok` is False.
  - Done when: both commands write a file and print `Report written to ...`; a wrong task id prints `Task not found.` and exits with 1.
  - Commit: `feat: add student report export and cli`

- [ ] **R3 — Tests** (branch `test/reports`, after R1 and R2 are merged)
  - `tests/test_reports.py` copies the 15-line temporary-database `setUp`/`tearDown` from `tests/test_database.py`, so the real `student_tasks.db` is never touched.
  - Cover: task not found, blank path, a description or feedback containing a comma and a quote, a non-ASCII name (for example `Ana Núñez`), and the Not Submitted row. Read the written file back with `csv.reader` and check the rows, not the raw text.
  - Tell QA in the PR description which rows to add to `TESTING.md`. Do not edit that file yourself.
  - Done when: all tests pass and a temporary folder is cleaned up after each test.
  - Commit: `test: add report export tests`

## After each task

Tick the box above, commit, push, and give the PR title and description. Tell QA (in the PR description) what to test manually. If you need a button or a file dialog in `main.py`, open a card for the UI Developer instead of editing their file.

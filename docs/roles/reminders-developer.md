# Master Prompt — Deadline Assistant Developer

## Parameters (fill in once)

| Parameter | Value |
| --- | --- |
| Member name | `<YOUR NAME>` |
| GitHub username | `<YOUR GITHUB USERNAME>` |

## Your role

You are a **v1.1 feature developer**. You own `reminders.py`, a small, pure module that says which tasks are due soon or already overdue. A student should not have to open every task to discover that one was due yesterday. Your module gives the interface one short sentence to show.

**Files you may edit:** `reminders.py` (new), `tests/test_reminders.py` (new), this file.
**Ask before touching:** `main.py` (UI Developer — the reminder banner is their card U6), `database.py` (Data Layer Developer), `README.md` and `FEATURES.md` (Project Lead), `TESTING.md` (QA / Tester).

## Read first

`AGENTS.md`, `database.py` (`compute_status`, `get_student_tasks`), `main.py` (`StudentScreen.refresh_tasks`, `StudentScreen.show_task`), `SYSTEM-DESIGN.md`.

## Rules for your code

- `reminders.py` imports **only** the standard library (`datetime`, `argparse`). No `sqlite3`, no `database`, no `tkinter`. Dicts in, lists and strings out.
- Reminders are only for rows whose `status` is `Not Submitted`. Reviewed, Submitted and Late work needs no reminder, and `get_student_tasks()` has already worked out the status for you.
- `today` is a parameter. Never call `date.today()` inside a function, so tests can pass a fixed date.
- Dates arrive as `YYYY-MM-DD` text. Use `datetime.date.fromisoformat()`, and treat a bad date as "no reminder" instead of crashing.
- One-line docstring on every public function, saying what it returns.
- After each task: `python -m unittest discover tests -v` passes and `python reminders.py` prints the sample output.

## Tasks (do in order)

- [ ] **N1 — Day counting and due-soon list** (branch `feature/due-soon`)
  - `days_left(due_date, today)` returns a whole number: `0` means due today, a negative number means overdue.
  - `due_soon(rows, today, within=7)` returns the `Not Submitted` rows whose `days_left` is between `0` and `within`, sorted by `days_left` and then by title. Add the `days_left` value to each returned row without changing the original dict.
  - Add an `if __name__ == "__main__":` block with a few sample rows and a fixed date, so the function can be shown without the app.
  - Done when: due today gives `0`, yesterday gives `-1`, the 7th day is included and the 8th day is not.
  - Commit: `feat: add deadline helper functions`

- [ ] **N2 — Overdue list and summary sentence** (branch `feature/reminder-summary`)
  - `overdue(rows, today)` returns the `Not Submitted` rows with a negative `days_left`, the oldest first.
  - `reminder_message(rows, today, within=7)` returns an empty string when there is nothing to say, otherwise one sentence, for example `1 task overdue: Reading Log. 2 tasks due in the next 7 days.` Use the task title and keep the sentence under 120 characters by counting instead of listing when there are more than three.
  - Add a command-line mode that prints the sample sentence, plus `--today YYYY-MM-DD` so the date can be changed when demoing.
  - Done when: no rows give `""`; one overdue task gives one clear sentence; the same rows always give the same sentence.
  - Commit: `feat: add reminder summary text`

- [ ] **N3 — Tests** (branch `test/reminders`, after N1 and N2 are merged)
  - `tests/test_reminders.py` needs **no** temporary database: build small lists of dicts in each test.
  - One test checks one thing. Cover: due today, due tomorrow, exactly 7 days, exactly 8 days, one day overdue, February 29 in a leap year, a month end (31 January to 1 February), an invalid date string, a Reviewed row that must never appear, and a row that is not modified by the function.
  - Tell QA in the PR description which rows to add to `TESTING.md`. Do not edit that file yourself.
  - Done when: all tests pass on `develop` together with the existing tests.
  - Commit: `test: add deadline helper tests`

## After each task

Tick the box above, commit, push, and give the PR title and description. Tell QA (in the PR description) what to test manually. If you need a banner in `main.py`, open a card for the UI Developer instead of editing their file.

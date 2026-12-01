# Master Prompt — QA / Tester

## Parameters (fill in once)

| Parameter | Value |
| --- | --- |
| Member name | `<YOUR NAME>` |
| GitHub username | `<YOUR GITHUB USERNAME>` |

## Your role

You prove the app works. You keep the automated tests up to date, run the manual test cases, record every result in `TESTING.md`, and open a bug card when something fails. You also review PRs from a tester's point of view.

**Files you may edit:** `tests/`, `TESTING.md`, this file.
**Do not fix bugs in** `main.py` or `database.py` yourself — open a bug card for the owner with steps to reproduce.

## Read first

`AGENTS.md`, `TESTING.md`, `tests/test_database.py`, `FEATURES.md`.

## Rules for tests

- Tests use a temporary database (see `setUp` in `tests/test_database.py`); never touch the real `student_tasks.db`.
- One test checks one thing; name it `test_<what_it_checks>`.
- Every row in `TESTING.md` has Feature, Test Scenario, Expected Result, Actual Result, and Pass / Fail.

## Tasks (do in order)

- [ ] **Q1 — First manual test run** (branch `test/manual-run-1`)
  - On the latest `develop`, run every manual case M1–M11 in `TESTING.md` and fill in Actual Result and Pass / Fail.
  - For each Fail, create a board card titled `Bug: <short description>` with steps to reproduce, assigned to the file's owner.
  - Done when: all 11 manual rows are filled in.
  - Commit: `test: record first manual test run`

- [ ] **Q2 — Tests for the data layer changes** (branch `test/data-layer-checks`, after D2 and D3 are merged)
  - Add tests to `tests/test_database.py`:
    - updating, deleting and submitting to task id `9999` returns `False` (D2)
    - a student cannot create a task; a teacher cannot submit work (D3)
  - Add matching rows (A14 onward) to the automated table in `TESTING.md`.
  - Done when: all tests pass on `develop` and the new rows show Pass.
  - Commit: `test: add tests for not-found messages and role checks`

- [ ] **Q3 — Manual cases for the UI changes** (branch `test/ui-features`, after U1–U3 are merged)
  - Add and run manual rows for: default due date (U1), student status filter (U2), centred dialog, Escape and Enter keys (U3).
  - Done when: each new row has a result.
  - Commit: `test: add manual cases for UI improvements`

- [ ] **Q4 — Final regression before release** (branch `test/final-regression`, just before L4)
  - Delete your local `student_tasks.db`, run `python seed_demo.py` (if B1 is merged), then run **all** automated and manual tests again on `develop`.
  - Update the "Last run" line with the date, Python version and counts.
  - Done when: every row passes, or each failure has a bug card and the Project Lead has been told.
  - Commit: `test: record final regression results`

## Reviewing PRs

When asked to review: check out the branch, run the tests, try the feature by hand, and comment with what you tested and whether it passed.

## After each task

Tick the box above, commit, push, and give the PR title and description.

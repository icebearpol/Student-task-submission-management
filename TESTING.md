# Testing

Two kinds of tests:

- **Automated** (`tests/test_database.py`): checks `database.py`. Run `python -m unittest discover tests -v`.
- **Manual**: QA clicks through `main.py` as a Teacher and as a Student.

## Automated Test Results

Last run: 2026-12-02, Python 3.14 — 18 tests, 18 passed.

| # | Feature | Test Scenario | Expected Result | Actual Result | Pass / Fail |
| --- | --- | --- | --- | --- | --- |
| A1 | Login | Log in with the correct password | User returned with role Student | User returned with role Student | Pass |
| A2 | Login | Log in with a wrong password | Login refused | Login refused | Pass |
| A3 | Registration | Register a username that already exists | Refused: "username is already taken" | Refused | Pass |
| A4 | Registration | Register with a 3-character password | Refused: at least 6 characters | Refused | Pass |
| A5 | Task Management | Teacher creates a task | 1 task in the list | 1 task in the list | Pass |
| A6 | Task Management | Create a task with due date `12/31/2026` | Refused: use YYYY-MM-DD | Refused | Pass |
| A7 | Task Management | Delete a task that has a submission | Task and its submission removed | Removed | Pass |
| A8 | Status Tracking | Student has not submitted | Status Not Submitted | Not Submitted | Pass |
| A9 | Submission | Submit before the due date | Status Submitted | Submitted | Pass |
| A10 | Submission | Submit after the due date | Status Late | Late | Pass |
| A11 | Submission | Submit only spaces | Refused: submission is empty | Refused | Pass |
| A12 | Feedback | Teacher saves feedback, student tries to resubmit | Status Reviewed; resubmit refused | Reviewed; refused | Pass |
| A13 | Submission Monitoring | Teacher opens a task nobody submitted | Every student listed as Not Submitted | Listed as Not Submitted | Pass |
| A14 | Task Management | Update a task id that does not exist | Refused: "Task not found." | Refused: "Task not found." | Pass |
| A15 | Task Management | Delete a task id that does not exist | Refused: "Task not found." | Refused: "Task not found." | Pass |
| A16 | Submission | Submit work for a task id that does not exist | Refused: "Task not found." | Refused: "Task not found." | Pass |
| A17 | Role Checks | Student tries to create a task | Refused: "Only teachers can create tasks." | Refused: "Only teachers can create tasks." | Pass |
| A18 | Role Checks | Teacher tries to submit work | Refused: "Only students can submit work." | Refused: "Only students can submit work." | Pass |

## Manual Test Cases

| # | Feature | Test Scenario | Expected Result | Actual Result | Pass / Fail |
| --- | --- | --- | --- | --- | --- |
| M1 | Registration | Register with passwords that do not match | Error: "Passwords do not match" | Error: "Passwords do not match" | Pass |
| M2 | Login and Roles | Teacher logs in | Teacher dashboard opens | Teacher dashboard opened | Pass |
| M3 | Login and Roles | Student logs in | Student dashboard opens | Student dashboard opened | Pass |
| M4 | Login and Roles | Click Logout | Returns to login screen | Returned to login screen | Pass |
| M5 | Task Management | Click Edit with no task selected | Warning: select a task first | Warning: select a task first | Pass |
| M6 | Task Management | Delete a task and confirm | Task disappears from both dashboards | Task disappeared from both dashboards | Pass |
| M7 | Task View | Student opens a task | Title, due date, status and description shown | Title, due date, status and description shown | Pass |
| M8 | Submission | Student resubmits before review | Message "Submission updated" | Message "Submission updated" | Pass |
| M9 | Submission Monitoring | Teacher selects a task | Stat cards show counts per status | Stat cards showed counts per status | Pass |
| M10 | Feedback | Save feedback for a student who did not submit | Warning: student has not submitted yet | Warning: student has not submitted yet | Pass |
| M11 | Feedback | Student opens a reviewed task | Feedback shown; work box and Submit button locked | Feedback shown; work box and Submit button locked | Pass |
| M12 | Task Management | Teacher clicks "+ New task" | Due date pre-filled with today + 7 days (`YYYY-MM-DD`) | Due date pre-filled with 2026-12-09 | Pass |
| M13 | Task Management | Teacher edits an existing task | Saved due date is kept, not replaced | Saved due date 2030-01-02 kept | Pass |
| M14 | Task View | Student selects each status filter | Only tasks with that status are listed; All shows every task | Each filter showed only matching tasks; All restored all 4 | Pass |
| M15 | Task View | Student filters the task list | Stat cards still count all tasks | Total stayed 4 and per-status counts unchanged | Pass |
| M16 | Task Management | Teacher opens the task dialog | Dialog appears centred over the main window | Dialog opened centred over the main window | Pass |
| M17 | Task Management | Teacher presses Escape in the task dialog | Dialog closes without saving | Dialog closed | Pass |
| M18 | Registration | User presses Enter on the register screen | Registration is submitted | Register action ran and submitted the form | Pass |

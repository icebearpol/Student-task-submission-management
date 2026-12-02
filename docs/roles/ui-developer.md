# Master Prompt — UI Developer

## Parameters (fill in once)

| Parameter | Value |
| --- | --- |
| Member name | `<YOUR NAME>` |
| GitHub username | `<YOUR GITHUB USERNAME>` |

## Your role

You own `main.py`, the Tkinter interface. The screens already work. Your job for v1.0 is to make them **easier and friendlier to use** with small, visible improvements. Keep the current look (colours, fonts, card layout in `apply_theme`).

**Files you may edit:** `main.py`, this file.
**Ask before touching:** `database.py` (Data Layer Developer). If you need data the UI cannot get, ask them for a new function.

## Read first

`AGENTS.md`, `main.py`, `FEATURES.md`.

## Rules for your code

- No SQL and no `sqlite3` in `main.py`. Call `database.py` functions and show their message with `messagebox`.
- Reuse the existing helpers (`make_card`, `make_tree`, `make_text`, `set_text`, styles like `Primary.TButton`). Do not add new colours or fonts.
- The window must still look right at its minimum size (1000 × 700).
- After each task: run `python main.py` and click through the changed screen as a Teacher and as a Student. Add a screenshot to the PR.

## Tasks (do in order)

- [ ] **U1 — Default due date** (branch `feature/default-due-date`)
  - In `TaskDialog`, when creating a **new** task, pre-fill the due date with the date 7 days from today in `YYYY-MM-DD`. Editing a task keeps its saved date.
  - Done when: "+ New task" opens with next week's date filled in, and saving it works.
  - Commit: `feat: pre-fill due date for new tasks`

- [ ] **U2 — Status filter for students** (branch `feature/student-status-filter`)
  - On `StudentScreen`, add a read-only `ttk.Combobox` above the "My Tasks" list with: All, Not Submitted, Submitted, Late, Reviewed. Default All.
  - Choosing a value shows only tasks with that status (filter the rows already returned by `db.get_student_tasks`; no new database function).
  - The stat cards still count **all** tasks.
  - Done when: each filter shows the right tasks and switching back to All shows everything.
  - Commit: `feat: add status filter to student task list`

- [ ] **U3 — Dialog and keyboard polish** (branch `style/dialog-polish`)
  - Centre `TaskDialog` over the main window when it opens.
  - Press `Escape` to close the dialog; press `Enter` on the register screen to submit.
  - Done when: the dialog opens centred, Escape closes it, Enter registers.
  - Commit: `style: centre task dialog and add keyboard shortcuts`

- [ ] **U4 — Final UI check** (branch `style/ui-final-check`)
  - Walk through every screen and fix small issues only: text that is cut off, unclear labels, missing empty-state hints, buttons that do nothing without a selection and give no message.
  - List what you fixed in the PR description.
  - Done when: a teammate who has never used the app can register, create a task, submit and give feedback without help.
  - Commit: `style: polish labels and empty states`

## After each task

Tick the box above, commit, push, and give the PR title and description. Tell QA (in the PR description) what to test manually.

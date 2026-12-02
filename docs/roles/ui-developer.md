# Master Prompt — UI Developer

## Parameters (fill in once)

| Parameter | Value |
| --- | --- |
| Member name | ONG |
| GitHub username | ItsMeKenji20 |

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

- [x] **U1 — Default due date** (branch `feature/default-due-date`)
  - In `TaskDialog`, when creating a **new** task, pre-fill the due date with the date 7 days from today in `YYYY-MM-DD`. Editing a task keeps its saved date.
  - Done when: "+ New task" opens with next week's date filled in, and saving it works.
  - Commit: `feat: pre-fill due date for new tasks`

- [x] **U2 — Status filter for students** (branch `feature/student-status-filter`)
  - On `StudentScreen`, add a read-only `ttk.Combobox` above the "My Tasks" list with: All, Not Submitted, Submitted, Late, Reviewed. Default All.
  - Choosing a value shows only tasks with that status (filter the rows already returned by `db.get_student_tasks`; no new database function).
  - The stat cards still count **all** tasks.
  - Done when: each filter shows the right tasks and switching back to All shows everything.
  - Commit: `feat: add status filter to student task list`

- [x] **U3 - Dialog and keyboard polish** (branch `style/dialog-polish`)
  - Centre `TaskDialog` over the main window when it opens.
  - Press `Escape` to close the dialog; press `Enter` on the register screen to submit.
  - Done when: the dialog opens centred, Escape closes it, Enter registers.
  - Commit: `style: centre task dialog and add keyboard shortcuts`

- [x] **U4 — Final UI check** (branch `style/ui-final-check`)
  - Walk through every screen and fix small issues only: text that is cut off, unclear labels, missing empty-state hints, buttons that do nothing without a selection and give no message.
  - List what you fixed in the PR description.
  - Done when: a teammate who has never used the app can register, create a task, submit and give feedback without help.
  - Commit: `style: polish labels and empty states`

- [x] **U5 — Progress panel** (branch `feature/progress-panel`)
  - In the teacher's "Tasks" card, under the list, show the selected task's progress with `progress.task_progress()`: a `ttk.Progressbar` plus a line like "6 of 10 students submitted (60%)".
  - The bar stays empty with a short hint when no task is selected. No new database function.
  - Done when: the bar and the line match the status cards for the same task, and the window still looks right at 1000 × 700.
  - Commit: `feat: show task progress for teachers`

- [x] **U6 — Export a task report** (branch `feature/export-csv`)
  - Add an "Export CSV" button to the teacher's Tasks card. Ask for a file name with `tkinter.filedialog`, then call `reports.export_task_report()` and show the returned message.
  - Done when: exporting writes one row per student, cancelling does nothing, and the button row still fits at 1000 × 700.
  - Commit: `feat: add csv export button for teachers`

- [x] **U7 — Due-soon reminders for students** (branch `feature/due-soon-panel`)
  - On `StudentScreen`, list the tasks that are still Not Submitted and due in the next 7 days, using `reminders.due_soon()` on the rows already returned by `db.get_student_tasks`. Each line shows the title and the days left, with a short hint when the list is empty.
  - Done when: only Not Submitted tasks inside the window appear, sorted by days left, and the window still looks right at 1000 × 700.
  - Commit: `feat: show due soon tasks to students`

## After each task

Tick the box above, commit, push, and give the PR title and description. Tell QA (in the PR description) what to test manually.

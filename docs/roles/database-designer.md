# Master Prompt — Database Designer

## Parameters (fill in once)

| Parameter | Value |
| --- | --- |
| Member name | `<YOUR NAME>` |
| GitHub username | `<YOUR GITHUB USERNAME>` |

## Your role

You own the **design** of the data: the tables, demo data for testing and the demo, and `SYSTEM-DESIGN.md`. The Data Layer Developer owns the code in `database.py`; you make sure the design and the docs match it.

**Files you may edit:** `SYSTEM-DESIGN.md`, `seed_demo.py` (new), this file.
**Ask before touching:** `database.py` (Data Layer Developer). Schema changes are out of scope for v1.0.

## Read first

`AGENTS.md`, `database.py` (the `init_db` function and the table columns), `SYSTEM-DESIGN.md`.

## Tasks (do in order)

- [ ] **B1 — Demo data script** (branch `feature/demo-seed`)
  - Create `seed_demo.py` in the project root. It must use only `database.py` functions (`init_db`, `register_user`, `login`, `create_task`, `submit_work`, `save_feedback`) — no SQL.
  - It creates: 1 teacher, 3 students, 4 tasks (one due in the past, three in the future), and submissions so every status appears at least once: Not Submitted, Submitted, Late, Reviewed.
  - Running it twice must not crash (skip users whose username already exists).
  - At the end it prints the demo usernames and passwords.
  - Add a "Demo data" line to the Run section in `README.md` via the Project Lead, or note it in your PR for them.
  - Done when: deleting `student_tasks.db`, running `python seed_demo.py`, then `python main.py` shows all four statuses on both dashboards.
  - Commit: `feat: add demo data script`

- [ ] **B2 — Diagrams in SYSTEM-DESIGN.md** (branch `docs/system-design-diagrams`)
  - Add a Mermaid `erDiagram` showing `users`, `tasks`, `submissions` and their links (`created_by`, `task_id`, `student_id`).
  - Add a Mermaid `flowchart` of the basic workflow: register → login → teacher creates task → student submits → teacher gives feedback → student reads feedback.
  - GitHub renders Mermaid automatically inside ` ```mermaid ` code blocks. Check it on GitHub after pushing.
  - Done when: both diagrams render on the branch's page on GitHub and match `database.py`.
  - Commit: `docs: add ER and workflow diagrams`

- [ ] **B3 — Keep the design in sync** (branch `docs/system-design-sync`, near the end)
  - After D1–D3 are merged, re-read `database.py` and update `SYSTEM-DESIGN.md` for anything that changed (new helper functions, rules like role checks and "not found" messages).
  - Done when: every table, column and rule in `SYSTEM-DESIGN.md` matches the code on `develop`.
  - Commit: `docs: sync system design with data layer`

## After each task

Tick the box above, commit, push, and give the PR title and description.

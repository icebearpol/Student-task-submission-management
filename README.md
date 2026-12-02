# Student Task and Submission Management System

A desktop app that helps teachers manage classroom activities and helps students keep track of their assigned tasks. Teachers post tasks, monitor submissions and give feedback; students view their tasks, submit their work and read the feedback.

## Objectives

- Give teachers one place to create, edit and delete learning activities.
- Let students see every assigned task, its due date and their own status.
- Make submission status (Not Submitted, Submitted, Late, Reviewed) visible to both roles.
- Let teachers give written feedback that students can read.
- Keep the interface simple and easy to use.

## Features

- Account registration with a role (Teacher or Student)
- Login with role-based dashboards
- Task management for teachers (create, edit, delete)
- Task list for students with due dates and status
- Submit and resubmit work (until it is reviewed)
- Submission monitoring per task, with status counts
- Teacher feedback on submissions

See [FEATURES.md](FEATURES.md) for details and assigned developers.

## Project Direction

**Where we are:** all core features work (login, roles, tasks, submissions, status, feedback). The app runs with `python main.py`.

**Goal for v1.0:** make what exists reliable, easier to use, tested and documented. No big new features.

| Area | v1.0 work | Owner |
| --- | --- | --- |
| Reliability | Close database connections, "not found" messages, role checks (D1–D4) | Data Layer Developer |
| Usability | Default due date, student status filter, dialog and keyboard polish (U1–U4) | UI Developer |
| Design and demo | Demo data script, ER and workflow diagrams (B1–B3) | Database Designer |
| Quality | Manual test runs, new tests, final regression (Q1–Q4) | QA / Tester |
| Coordination | Repo, board, merge order, release (L1–L4) | Project Lead |

**Out of scope for v1.0** (keep it simple): file uploads, classes or sections, scores and grades, email notifications, a web version, extra Python packages.

**Merge order:** D1 → D2 → D3 first (other work depends on them), then U1 → U4. B and Q tasks run alongside; Q2 and Q3 come after the work they test. L4 (release) is last.

### Next: v1.1 feature roles

Three more developers can join here **after v1.0 is tagged**, so the release stays small. Each one owns a single new module and its tests; the UI Developer adds the matching buttons and panels in `main.py` (cards U5–U7).

| Area | v1.1 work | Owner | Role file |
| --- | --- | --- | --- |
| Progress | Submission and on-time rates per task and per student (`progress.py`) | Progress Statistics Developer | [progress-developer.md](docs/roles/progress-developer.md) |
| Reporting | CSV export of a task report and a student report (`reports.py`) | Reporting Developer | [reports-developer.md](docs/roles/reports-developer.md) |
| Deadlines | "Due soon" and overdue summary (`reminders.py`) | Deadline Assistant Developer | [reminders-developer.md](docs/roles/reminders-developer.md) |

**v1.1 merge order:** P1, R1 and N1 in parallel, then P2/R2/N2, then P3/R3/N3, then U5–U7, then Q5 and the docs, then tag `v1.1`.

## Team

| Role | Member | Role file | OpenCode command |
| --- | --- | --- | --- |
| Project Lead / Git Manager | `MAN-AO` | [project-lead.md](docs/roles/project-lead.md) | `/lead` |
| UI Developer | `ONG` | [ui-developer.md](docs/roles/ui-developer.md) | `/ui` |
| Data Layer Developer | `SAGRADO` | [data-layer-developer.md](docs/roles/data-layer-developer.md) | `/data` |
| Database Designer | `SAGRADO` | [database-designer.md](docs/roles/database-designer.md) | `/db` |
| QA / Tester | `SEPRADO` | [qa-tester.md](docs/roles/qa-tester.md) | `/qa` |
| Progress Statistics Developer | `CABATUAN` | [progress-developer.md](docs/roles/progress-developer.md) | `/progress` |
| Reporting Developer | `<name>` | [reports-developer.md](docs/roles/reports-developer.md) | `/reports` |
| Deadline Assistant Developer | `<name>` | [reminders-developer.md](docs/roles/reminders-developer.md) | `/remind` |

Fewer than five members? Combine Database Designer with QA, and Project Lead with Data Layer Developer. More than five? The three v1.1 feature roles each own one new module and its tests.

## Working with OpenCode

Every role has a **master prompt** in `docs/roles/`: your files, your tasks in order, branch names, commit messages and how to check each task is done. `AGENTS.md` holds the rules every AI session must follow; OpenCode loads it automatically.

1. Open your role file and fill in the **Parameters** table (your name and GitHub username). Commit that on your first task branch.
2. In the project folder, start OpenCode and type your command, e.g. `/ui`.
3. The AI reads your role file, checks which tasks are ticked, and starts the **next unticked task**. It works on one task, then stops.
4. Review the changes, run the app yourself, and open the pull request it prepares.
5. To continue later, run the same command again. To pick a specific task: `/ui U3` or `/data D2 only fix delete_task first`.

The AI only edits your role's files. If it says a change is needed in someone else's file, tell that person.

## Technologies Used

| Layer | Technology |
| --- | --- |
| Language | Python 3.10 or newer |
| User interface | Tkinter and ttk (included with Python) |
| Database | SQLite via `sqlite3` (included with Python) |
| Password security | PBKDF2-SHA256 with a random salt (`hashlib`, `secrets`) |
| Testing | `unittest` (included with Python) |
| Version control | Git and GitHub |

No third-party packages are needed: everything is in the Python standard library.

## Project Structure

```
student-task-system/
├── main.py              # Tkinter interface: login, register, teacher and student screens
├── database.py          # Data layer: tables, login, tasks, submissions, feedback
├── progress.py          # v1.1: submission and on-time rates (no SQL, no Tkinter)
├── reports.py           # v1.1: CSV export of task and student reports
├── reminders.py         # v1.1: due-soon and overdue summary
├── tests/
│   ├── test_database.py # Automated tests for database.py
│   ├── test_progress.py # v1.1: tests for progress.py
│   ├── test_reports.py  # v1.1: tests for reports.py
│   └── test_reminders.py # v1.1: tests for reminders.py
├── docs/roles/          # Master prompt for each team role
├── .opencode/commands/  # OpenCode slash commands (/lead, /ui, /data, /db, /qa, /progress, /reports, /remind)
├── .github/             # Pull request template
├── AGENTS.md            # Rules for AI coding sessions
├── opencode.jsonc       # OpenCode project config
├── README.md
├── FEATURES.md
├── SYSTEM-DESIGN.md
├── CONTRIBUTING.md
└── TESTING.md
```

`student_tasks.db` is created automatically the first time the app runs. It is not stored in Git.

## How to Run the System

### Requirements

- Python 3.10 or newer ([python.org](https://www.python.org/downloads/)). On Windows, tick "Add Python to PATH" during install.
- Git

On Linux, Tkinter may need a separate package: `sudo apt install python3-tk`.

### Steps

```bash
git clone <repo-url>
cd student-task-system
python main.py
```

Use `python3` instead of `python` on macOS and Linux.

1. Click **Create an account** and register one Teacher and one Student.
2. Log in as the Teacher and create a task.
3. Log in as the Student to view the task and submit work.

### Run the tests

```bash
python -m unittest discover tests -v
```

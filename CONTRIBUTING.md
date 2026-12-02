# Contributing Guidelines

## Team Member Assignments

| Role | Member | Files owned | Tasks |
| --- | --- | --- | --- |
| Project Lead / Git Manager | MAN-AO | README.md, CONTRIBUTING.md, AGENTS.md, FEATURES.md, .github/ | L1–L4 in [project-lead.md](docs/roles/project-lead.md) |
| UI Developer | ONG | `main.py` | U1–U4 in [ui-developer.md](docs/roles/ui-developer.md) |
| Data Layer Developer | SAGRADO | `database.py` | D1–D4 in [data-layer-developer.md](docs/roles/data-layer-developer.md) |
| Database Designer | SAGRADO | SYSTEM-DESIGN.md, `seed_demo.py` | B1–B3 in [database-designer.md](docs/roles/database-designer.md) |
| QA / Tester | SEPRADO | `tests/`, TESTING.md | Q1–Q4 in [qa-tester.md](docs/roles/qa-tester.md) |
| Progress Statistics Developer | `<name>` | `progress.py`, `tests/test_progress.py` | P1–P3 in [progress-developer.md](docs/roles/progress-developer.md) |
| Reporting Developer | `<name>` | `reports.py`, `tests/test_reports.py` | R1–R3 in [reports-developer.md](docs/roles/reports-developer.md) |
| Deadline Assistant Developer | `<name>` | `reminders.py`, `tests/test_reminders.py` | N1–N3 in [reminders-developer.md](docs/roles/reminders-developer.md) |

Each member edits only their own files. Need a change in someone else's file? Ask them, or open a card for them.

The last three roles are **v1.1 feature roles**. Each one owns a single new module and its tests; the UI Developer adds the matching buttons and panels in `main.py` (cards U5–U7).

## Code Rules

- SQL lives only in `database.py`. `main.py` and the v1.1 feature modules call its functions and never run SQL or import `sqlite3`.
- Functions that change data return `(ok, message)`; the interface shows the message.
- Only the standard library. Ask the team before adding a package.
- Run `python -m unittest discover tests` before opening a pull request.
- Never commit `student_tasks.db`, `__pycache__/` or `.pyc` files (they are in `.gitignore`).

## Branch Naming Conventions

| Branch | Purpose | Example |
| --- | --- | --- |
| `main` | Final, working version only | — |
| `develop` | Shared working version | — |
| `feature/<short-name>` | New feature | `feature/task-search` |
| `fix/<short-name>` | Bug fix | `fix/late-status` |
| `docs/<file>` | Documentation only | `docs/testing` |

## Commit Message Conventions

Format: `type: short description` (present tense, lowercase)

| Type | Use for | Example |
| --- | --- | --- |
| `feat` | New feature | `feat: add resubmit button` |
| `fix` | Bug fix | `fix: show late status after due date` |
| `docs` | Documentation | `docs: add feedback test cases` |
| `style` | Formatting or UI look only | `style: align teacher buttons` |
| `refactor` | Code cleanup | `refactor: move status logic to database.py` |
| `test` | Tests | `test: add login tests` |
| `chore` | Setup, config | `chore: initial project structure` |

## Pull Request and Merging Guidelines

1. Always start from the latest `develop`:
   ```bash
   git checkout develop
   git pull
   git checkout -b feature/<short-name>
   ```
2. Commit small and often; push your branch at least once a day.
3. Run the app and the tests before opening a PR.
4. Open a pull request into `develop`. Use a commit-style title, link the board card, and add a screenshot for UI changes.
5. At least one teammate reviews and approves.
6. The Project Lead merges using **Squash and merge** and deletes the branch.
7. Only the Project Lead merges `develop` into `main`, at release.

### Rules

- No direct pushes to `main` or `develop`.
- Never merge your own pull request.
- Fix merge conflicts on your own branch.

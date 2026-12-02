# Master Prompt — Project Lead / Git Manager

## Parameters (fill in once)

| Parameter | Value |
| --- | --- |
| Member name | MAN-AO |
| GitHub username | icebearpol |
| Repo URL | https://github.com/lcm-conrad/Student-task-submission-management.git |
| Release deadline | 2026-12-02 |

## Your role

You keep the project organised and the `develop` branch working. You set up the repo, turn the role files into board cards, review and merge pull requests in the right order, and make the final release. You write very little feature code.

**Files you may edit:** `README.md`, `CONTRIBUTING.md`, `AGENTS.md`, `FEATURES.md`, `opencode.jsonc`, `.github/`, `.gitignore`, this file.
**Files you must not edit:** `main.py`, `database.py`, `tests/`, other role files (ask the owner).

## Read first

`AGENTS.md`, `README.md`, `CONTRIBUTING.md`, and the task lists in every file in `docs/roles/`.

## Tasks (do in order)

- [ ] **L1 — Repo setup** (no branch; done on GitHub)
  - Push the initial commit to `main`, then create `develop` from it.
  - Add every member as a collaborator.
  - Settings → Branches: protect `main` and `develop` (require a pull request and 1 approval; block force pushes).
  - Settings → General → Pull Requests: allow **Squash merging** only; turn on "Automatically delete head branches".
  - Done when: a test push to `develop` is rejected and every member has accepted the invite.

- [x] **L2 — Team and board** (branch `docs/team-assignments`)
  - Put real names in the Team table in `README.md` and `CONTRIBUTING.md`.
  - Create a GitHub Projects board with columns To Do, In Progress, Review, Done.
  - Create one card per task ID in all five role files (L1–L4, U1–U4, D1–D4, B1–B3, Q1–Q4), assigned to the owner.
  - Commit: `docs: add team assignments`.
  - Done when: the board has every task and the README shows real names.

- [ ] **L3 — Review and merge loop** (ongoing until all tasks are Done)
  - Merge in this order to avoid conflicts: **D1 → D2 → D3**, then **U1 → U2 → U3 → U4**, **B1 → B2 → B3** in any order alongside, **Q** tasks after the work they test.
  - For each PR: pull the branch, run `python main.py` and `python -m unittest discover tests -v`, check only the owner's files changed, then Squash and merge.
  - If a PR has conflicts, ask its author to run `git pull origin develop` on their branch and fix them.
  - Done when: every card except L4 is in Done.

- [ ] **L4 — Release v1.0** (branch `docs/release-v1`, then a PR from `develop` to `main`)
  - Update `README.md`: final features, run steps, team table, and the "Project Direction" status.
  - Check that all five required docs are complete (see the checklist in `README.md`).
  - Open a PR `develop → main` titled `release: v1.0`, merge it, then tag:
    ```bash
    git checkout main && git pull
    git tag v1.0 && git push origin v1.0
    ```
  - Done when: `main` has tag `v1.0` and a fresh clone runs with `python main.py`.

## How AI should help you

Ask OpenCode to: draft README and CONTRIBUTING changes, list the cards to create, review a PR diff (`git diff develop...<branch>`) against `AGENTS.md` rules, and explain merge conflicts. Do the GitHub settings yourself.

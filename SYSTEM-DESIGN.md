# System Design

## Architecture

The app has two layers in two files:

| File | Layer | Responsibility |
| --- | --- | --- |
| `main.py` | Interface | Tkinter screens. Calls `database.py` and shows its messages. No SQL here. |
| `database.py` | Data | SQLite tables, validation, password hashing. Every change returns `(ok, message)`. |

## User Roles

| Role | Can do |
| --- | --- |
| Teacher | Create, edit and delete tasks; see each student's status per task; give feedback |
| Student | See all tasks and own status; submit and resubmit work; read feedback |

The role is chosen at registration. After login, the app opens the matching dashboard.

## Basic Workflow

1. A user registers as Teacher or Student, then logs in.
2. The Teacher creates a task with a title, description and due date (YYYY-MM-DD).
3. The Student opens the task, types their work and clicks **Submit work**.
4. The Student may resubmit until the Teacher reviews it.
5. The Teacher selects the task, picks a student and writes feedback.
6. The Student sees the feedback; the submission is now locked.

### Workflow diagram

```mermaid
flowchart TD
    A([Start]) --> B[Register as Teacher or Student]
    B --> C[Log in]
    C --> D{Role?}
    D -->|Teacher| E[Create a task<br/>title, description, due date]
    E --> F[See each student's status]
    F --> G[Write feedback on a submission]
    D -->|Student| H[See the tasks<br/>with due date and own status]
    H --> I[Submit work]
    I --> J{Feedback written?}
    J -->|No, may resubmit| I
    J -->|Yes| K[Read feedback]
    G --> K
    K --> L([End of the task])
```

### Submission status

Status is not stored. `compute_status()` works it out each time:

| Status | Rule |
| --- | --- |
| Not Submitted | No submission row for this student and task |
| Reviewed | The submission has feedback (checked before Late) |
| Late | Submitted after the due date |
| Submitted | Submitted on or before the due date |

## Main Modules

| Module | Description | Used by |
| --- | --- | --- |
| Authentication | Register, login, logout, role-based dashboard | Both |
| Task Management | Create, edit, delete tasks | Teacher |
| Task View | List of tasks with due date and status | Student |
| Submission | Submit and resubmit work | Student |
| Submission Monitoring | Status per student and status counts per task | Teacher |
| Feedback | Write and read feedback | Teacher, Student |

## Database Tables (SQLite)

**users**

| Column | Type | Notes |
| --- | --- | --- |
| id | INTEGER | Primary key |
| full_name | TEXT | Required |
| username | TEXT | Required, unique |
| password_hash | TEXT | PBKDF2-SHA256 hash |
| salt | TEXT | Random salt per user |
| role | TEXT | 'Teacher' or 'Student' |

**tasks**

| Column | Type | Notes |
| --- | --- | --- |
| id | INTEGER | Primary key |
| title | TEXT | Required |
| description | TEXT | Optional |
| due_date | TEXT | YYYY-MM-DD |
| created_by | INTEGER | → users.id (the teacher) |
| created_at | TEXT | Date and time created |

**submissions**

| Column | Type | Notes |
| --- | --- | --- |
| id | INTEGER | Primary key |
| task_id | INTEGER | → tasks.id, deleted with the task |
| student_id | INTEGER | → users.id |
| content | TEXT | The student's work |
| submitted_at | TEXT | Date and time of the latest submission |
| feedback | TEXT | Empty until reviewed |
| reviewed_at | TEXT | Date and time feedback was saved |

One submission per student per task (`UNIQUE (task_id, student_id)`). Feedback is stored on the submission, so there is no separate feedback table.

### Entity-relationship diagram

```mermaid
erDiagram
    users ||--o{ tasks : created_by
    users ||--o{ submissions : student_id
    tasks ||--o{ submissions : task_id

    users {
        INTEGER id PK
        TEXT full_name
        TEXT username
        TEXT password_hash
        TEXT salt
        TEXT role
    }

    tasks {
        INTEGER id PK
        TEXT title
        TEXT description
        TEXT due_date
        INTEGER created_by FK
        TEXT created_at
    }

    submissions {
        INTEGER id PK
        INTEGER task_id FK
        INTEGER student_id FK
        TEXT content
        TEXT submitted_at
        TEXT feedback
        TEXT reviewed_at
    }
```

A teacher (`users.role = 'Teacher'`) creates many tasks; a task belongs to one teacher. A student submits at most once per task, so `tasks` and `submissions` are one-to-many and `users` and `submissions` are one-to-many. Deleting a task deletes its submissions (`ON DELETE CASCADE`).

# System Design

## Architecture

The app has two layers in two files:

| File | Layer | Responsibility |
| --- | --- | --- |
| `main.py` | Interface | Tkinter screens. Calls `database.py` and shows its messages. No SQL here. |
| `database.py` | Data | SQLite tables, validation, password hashing. Every change returns `(ok, message)`. |

`get_connection()` is a context manager: it opens the connection, commits when the block succeeds, rolls back on error and always closes the connection. `init_db()` creates the tables below the first time the app runs.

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

The Late check compares the first 10 characters of `submitted_at` (the `YYYY-MM-DD` part) with `due_date`, so both values are plain date strings.

## Main Modules

| Module | Description | Used by |
| --- | --- | --- |
| Authentication | Register, login, logout, role-based dashboard | Both |
| Task Management | Create, edit, delete tasks | Teacher |
| Task View | List of tasks with due date and status | Student |
| Submission | Submit and resubmit work | Student |
| Submission Monitoring | Status per student and status counts per task | Teacher |
| Feedback | Write and read feedback | Teacher, Student |

## Rules Enforced by the Data Layer

The interface hides actions that do not apply to a role, and `database.py` checks again before it writes. Each check returns `(False, message)` and the interface shows that message:

| Function | Refuses with | When |
| --- | --- | --- |
| `register_user` | Please fill in all fields. | Name, username or password is blank |
| `register_user` | Please choose a role (Teacher or Student). | Role is not Teacher or Student |
| `register_user` | Password must be at least 6 characters. | Password is too short |
| `register_user` | That username is already taken. | The username exists |
| `create_task` | Title is required. | Title is blank |
| `create_task` | Due date must be a valid date in YYYY-MM-DD format. | Date does not parse |
| `create_task` | Only teachers can create tasks. | `teacher_id` is not a Teacher |
| `update_task`, `delete_task` | Task not found. | No task has that id |
| `submit_work` | Only students can submit work. | `student_id` is not a Student |
| `submit_work` | Task not found. | No task has that id |
| `submit_work` | Your submission is empty. Please type your work first. | Work is blank |
| `submit_work` | This submission was already reviewed and can no longer be changed. | Feedback already exists |
| `save_feedback` | Please type some feedback first. | Feedback is blank |
| `save_feedback` | Submission not found. | No submission has that id |

The private helper `_user_role(conn, user_id)` returns a user's role, or `None` when the user does not exist. `create_task` and `submit_work` use it for the role checks above.

## Database Tables (SQLite)

**users**

| Column | Type | Notes |
| --- | --- | --- |
| id | INTEGER | Primary key |
| full_name | TEXT | Required |
| username | TEXT | Required, unique |
| password_hash | TEXT | PBKDF2-SHA256 hash |
| salt | TEXT | Random salt per user |
| role | TEXT | 'Teacher' or 'Student' (CHECK constraint) |

**tasks**

| Column | Type | Notes |
| --- | --- | --- |
| id | INTEGER | Primary key |
| title | TEXT | Required |
| description | TEXT | Required column; stored as an empty string when left blank |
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

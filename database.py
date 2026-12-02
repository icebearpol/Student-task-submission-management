"""Data layer for the Student Task and Submission Management System.

Uses only the Python standard library (sqlite3, hashlib, secrets, datetime).
Every function that changes data returns (ok, message) so the interface
can show a clear message to the user.
"""

import contextlib
import hashlib
import os
import secrets
import sqlite3
from datetime import datetime

DB_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "student_tasks.db")

ROLES = ("Teacher", "Student")
DATE_FORMAT = "%Y-%m-%d"


# ---------------------------------------------------------------- database
@contextlib.contextmanager
def get_connection():
    """Open the database, commit on success, roll back on error, always close it."""
    conn = sqlite3.connect(DB_FILE)
    try:
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db():
    """Create the tables if they do not exist yet."""
    with get_connection() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS users (
                id            INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name     TEXT NOT NULL,
                username      TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL,
                salt          TEXT NOT NULL,
                role          TEXT NOT NULL CHECK (role IN ('Teacher', 'Student'))
            );
            CREATE TABLE IF NOT EXISTS tasks (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                title       TEXT NOT NULL,
                description TEXT NOT NULL DEFAULT '',
                due_date    TEXT NOT NULL,
                created_by  INTEGER NOT NULL REFERENCES users(id),
                created_at  TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS submissions (
                id           INTEGER PRIMARY KEY AUTOINCREMENT,
                task_id      INTEGER NOT NULL REFERENCES tasks(id) ON DELETE CASCADE,
                student_id   INTEGER NOT NULL REFERENCES users(id),
                content      TEXT NOT NULL,
                submitted_at TEXT NOT NULL,
                feedback     TEXT,
                reviewed_at  TEXT,
                UNIQUE (task_id, student_id)
            );
            """
        )


def _now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# ------------------------------------------------------------ authentication
def _hash_password(password, salt_hex):
    return hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), bytes.fromhex(salt_hex), 100_000
    ).hex()


def register_user(full_name, username, password, role):
    full_name, username = full_name.strip(), username.strip()
    if not full_name or not username or not password:
        return False, "Please fill in all fields."
    if role not in ROLES:
        return False, "Please choose a role (Teacher or Student)."
    if len(password) < 6:
        return False, "Password must be at least 6 characters."
    salt = secrets.token_hex(16)
    try:
        with get_connection() as conn:
            conn.execute(
                "INSERT INTO users (full_name, username, password_hash, salt, role) "
                "VALUES (?, ?, ?, ?, ?)",
                (full_name, username, _hash_password(password, salt), salt, role),
            )
    except sqlite3.IntegrityError:
        return False, "That username is already taken."
    return True, "Account created. You can now log in."


def login(username, password):
    """Return the user as a dict if the credentials are correct, else None."""
    with get_connection() as conn:
        row = conn.execute(
            "SELECT * FROM users WHERE username = ?", (username.strip(),)
        ).fetchone()
    if row is None:
        return None
    expected = _hash_password(password, row["salt"])
    if not secrets.compare_digest(expected, row["password_hash"]):
        return None
    return {"id": row["id"], "full_name": row["full_name"],
            "username": row["username"], "role": row["role"]}


def _user_role(conn, user_id):
    """Return the user's role, or None if the user does not exist."""
    row = conn.execute(
        "SELECT role FROM users WHERE id = ?", (user_id,)
    ).fetchone()
    return row["role"] if row else None


# --------------------------------------------------------------------- tasks
def _validate_task(title, due_date):
    if not title.strip():
        return "Title is required."
    try:
        datetime.strptime(due_date.strip(), DATE_FORMAT)
    except ValueError:
        return "Due date must be a valid date in YYYY-MM-DD format."
    return None


def create_task(title, description, due_date, teacher_id):
    error = _validate_task(title, due_date)
    if error:
        return False, error
    with get_connection() as conn:
        if _user_role(conn, teacher_id) != "Teacher":
            return False, "Only teachers can create tasks."
        conn.execute(
            "INSERT INTO tasks (title, description, due_date, created_by, created_at) "
            "VALUES (?, ?, ?, ?, ?)",
            (title.strip(), description.strip(), due_date.strip(), teacher_id, _now()),
        )
    return True, "Task created."


def update_task(task_id, title, description, due_date):
    error = _validate_task(title, due_date)
    if error:
        return False, error
    with get_connection() as conn:
        cur = conn.execute(
            "UPDATE tasks SET title = ?, description = ?, due_date = ? WHERE id = ?",
            (title.strip(), description.strip(), due_date.strip(), task_id),
        )
        changed = cur.rowcount
    if changed == 0:
        return False, "Task not found."
    return True, "Task updated."


def delete_task(task_id):
    with get_connection() as conn:
        cur = conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        deleted = cur.rowcount
    if deleted == 0:
        return False, "Task not found."
    return True, "Task deleted."


def get_tasks():
    with get_connection() as conn:
        rows = conn.execute("SELECT * FROM tasks ORDER BY due_date, id").fetchall()
    return [dict(r) for r in rows]


def get_task(task_id):
    with get_connection() as conn:
        row = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
    return dict(row) if row else None


# ------------------------------------------------------------------- statuses
def compute_status(due_date, submitted_at, feedback):
    """Not Submitted / Submitted / Late / Reviewed."""
    if not submitted_at:
        return "Not Submitted"
    if feedback:
        return "Reviewed"
    if submitted_at[:10] > due_date:
        return "Late"
    return "Submitted"


# --------------------------------------------------------------- submissions
def get_student_tasks(student_id):
    """Every task together with this student's submission (if any)."""
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT t.id AS task_id, t.title, t.description, t.due_date, "
            "       s.id AS submission_id, s.content, s.submitted_at, s.feedback "
            "FROM tasks t LEFT JOIN submissions s "
            "  ON s.task_id = t.id AND s.student_id = ? "
            "ORDER BY t.due_date, t.id",
            (student_id,),
        ).fetchall()
    result = []
    for r in rows:
        d = dict(r)
        d["status"] = compute_status(d["due_date"], d["submitted_at"], d["feedback"])
        result.append(d)
    return result


def submit_work(task_id, student_id, content):
    content = content.strip()
    if not content:
        return False, "Your submission is empty. Please type your work first."
    with get_connection() as conn:
        if _user_role(conn, student_id) != "Student":
            return False, "Only students can submit work."
        task = conn.execute(
            "SELECT id FROM tasks WHERE id = ?", (task_id,)
        ).fetchone()
        if task is None:
            return False, "Task not found."
        existing = conn.execute(
            "SELECT id, feedback FROM submissions WHERE task_id = ? AND student_id = ?",
            (task_id, student_id),
        ).fetchone()
        if existing is None:
            conn.execute(
                "INSERT INTO submissions (task_id, student_id, content, submitted_at) "
                "VALUES (?, ?, ?, ?)",
                (task_id, student_id, content, _now()),
            )
            return True, "Work submitted."
        if existing["feedback"]:
            return False, "This submission was already reviewed and can no longer be changed."
        conn.execute(
            "UPDATE submissions SET content = ?, submitted_at = ? WHERE id = ?",
            (content, _now(), existing["id"]),
        )
    return True, "Submission updated."


def get_task_submissions(task_id):
    """One row per student for a task, including students who have not submitted."""
    task = get_task(task_id)
    if task is None:
        return []
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT u.id AS student_id, u.full_name, u.username, "
            "       s.id AS submission_id, s.content, s.submitted_at, s.feedback "
            "FROM users u LEFT JOIN submissions s "
            "  ON s.student_id = u.id AND s.task_id = ? "
            "WHERE u.role = 'Student' ORDER BY u.full_name",
            (task_id,),
        ).fetchall()
    result = []
    for r in rows:
        d = dict(r)
        d["status"] = compute_status(task["due_date"], d["submitted_at"], d["feedback"])
        result.append(d)
    return result


def save_feedback(submission_id, feedback):
    feedback = feedback.strip()
    if not feedback:
        return False, "Please type some feedback first."
    with get_connection() as conn:
        cur = conn.execute(
            "UPDATE submissions SET feedback = ?, reviewed_at = ? WHERE id = ?",
            (feedback, _now(), submission_id),
        )
    if cur.rowcount == 0:
        return False, "Submission not found."
    return True, "Feedback saved."
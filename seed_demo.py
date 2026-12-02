"""Fill the database with demo users, tasks and submissions.

Run it with:  python seed_demo.py

It is safe to run more than once: demo users, tasks and submissions that
already exist are reused, so nothing is created twice.  The script uses only
the standard library and the functions in database.py (no SQL).

Due dates are counted from today, so the statuses age with the database:
the past task stays Late or Reviewed, and the future tasks turn Late after
their due date.
"""

from datetime import date, timedelta

import database as db

PASSWORD = "demo123"

TEACHER = ("Ms. Demo Teacher", "teacher", "Teacher")
STUDENTS = [
    ("Ana Demo", "ana", "Student"),
    ("Ben Demo", "ben", "Student"),
    ("Cara Demo", "cara", "Student"),
]

# (title, description, days from today)
TASKS = [
    ("Essay: My Favourite Book", "Write a short essay about a book you like.", -10),
    ("Math Worksheet 1", "Answer questions 1 to 10 and show your work.", 5),
    ("Science Poster", "Draw a poster about the water cycle.", 12),
    ("Reading Log", "List the books you read this month.", 20),
]

# Who submits which task.  Students who are not listed stay Not Submitted.
WORK = {
    "Essay: My Favourite Book": {
        "ben": "I wrote about The Hobbit and why the adventure is exciting.",
        "cara": "My favourite book is Charlotte's Web because of the friendship.",
    },
    "Math Worksheet 1": {
        "ana": "1) 12   2) 8   3) 15   4) 20",
        "ben": "1) 12   2) 9   3) 15   4) 20",
    },
    "Science Poster": {
        "ben": "Drew the water cycle with evaporation, clouds and rain.",
    },
    "Reading Log": {
        "cara": "January: The Hobbit. February: Matilda.",
    },
}

# A submission with feedback is Reviewed.
FEEDBACK = {
    ("Essay: My Favourite Book", "cara"):
        "Lovely choice. Add one more example from the story.",
    ("Math Worksheet 1", "ben"):
        "Good work. Please check question 7 again.",
}

ALL_STATUSES = ("Not Submitted", "Submitted", "Late", "Reviewed")


# ------------------------------------------------------------------ helpers
def ensure_user(full_name, username, role):
    """Create the demo user, or reuse it if the username already exists."""
    created, _ = db.register_user(full_name, username, PASSWORD, role)
    user = db.login(username, PASSWORD)
    if user is None:
        raise SystemExit(f"Could not create or log in the demo user '{username}'.")
    print(("Created user: " if created else "Reused user:  ") + username)
    return user


def due_date(days_from_today):
    """Return a YYYY-MM-DD date relative to today."""
    return (date.today() + timedelta(days=days_from_today)).isoformat()


def ensure_task(title, description, days_from_today, teacher_id):
    """Create the task, or reuse an existing task with the same title."""
    for task in db.get_tasks():
        if task["title"] == title:
            print(f"Reused task:  {title}")
            return task["id"]
    ok, message = db.create_task(
        title, description, due_date(days_from_today), teacher_id
    )
    if not ok:
        raise SystemExit(f"Could not create the task '{title}': {message}")
    print(f"Created task: {title}")
    # create_task does not return the new id, so read it back.
    for task in db.get_tasks():
        if task["title"] == title:
            return task["id"]
    raise SystemExit(f"Could not find the task '{title}' after creating it.")


def find_submission(task_id, student_id):
    """Return this student's row for the task, or None."""
    for row in db.get_task_submissions(task_id):
        if row["student_id"] == student_id:
            return row
    return None


def ensure_submission(task_id, student, content):
    """Submit the student's work once and return the submission id."""
    row = find_submission(task_id, student["id"])
    if row and row["submission_id"]:
        return row["submission_id"]
    ok, message = db.submit_work(task_id, student["id"], content)
    if not ok:
        username = student["username"]
        raise SystemExit(f"Could not submit work for '{username}': {message}")
    return find_submission(task_id, student["id"])["submission_id"]


def ensure_feedback(task_id, student_id, submission_id, feedback):
    """Save the feedback once, so a second run changes nothing."""
    row = find_submission(task_id, student_id)
    if row and row["feedback"]:
        return
    ok, message = db.save_feedback(submission_id, feedback)
    if not ok:
        raise SystemExit(f"Could not save feedback: {message}")


def count_statuses(rows):
    """Count how many tasks have each status."""
    counts = {}
    for row in rows:
        counts[row["status"]] = counts.get(row["status"], 0) + 1
    return counts


def print_summary(students):
    """Print the demo logins and the statuses each student can see."""
    print("\nDemo logins (every account uses the same password)\n")
    print(f"  {'Role':<8} {'Username':<10} Password")
    print(f"  {'Teacher':<8} {TEACHER[1]:<10} {PASSWORD}")
    for full_name, username, role in STUDENTS:
        print(f"  {role:<8} {username:<10} {PASSWORD}")

    print("\nStatuses on each student dashboard")
    seen = set()
    for full_name, username, role in STUDENTS:
        rows = db.get_student_tasks(students[username]["id"])
        counts = count_statuses(rows)
        seen.update(counts)
        summary = ", ".join(f"{status}: {count}" for status, count in counts.items())
        print(f"  {full_name}: {summary}")

    missing = [status for status in ALL_STATUSES if status not in seen]
    if missing:
        print("\nWARNING: these statuses are missing: " + ", ".join(missing))
    else:
        print("\nAll four statuses are present. Next step: python main.py")


# --------------------------------------------------------------------- main
def main():
    db.init_db()
    print("Adding demo data for the Student Task and Submission Management System\n")

    teacher = ensure_user(*TEACHER)
    students = {}
    for full_name, username, role in STUDENTS:
        students[username] = ensure_user(full_name, username, role)

    task_ids = {}
    for title, description, days_from_today in TASKS:
        task_ids[title] = ensure_task(
            title, description, days_from_today, teacher["id"]
        )

    for title, submissions in WORK.items():
        for username, content in submissions.items():
            submission_id = ensure_submission(
                task_ids[title], students[username], content
            )
            feedback = FEEDBACK.get((title, username))
            if feedback:
                ensure_feedback(
                    task_ids[title], students[username]["id"],
                    submission_id, feedback,
                )

    print_summary(students)


if __name__ == "__main__":
    main()

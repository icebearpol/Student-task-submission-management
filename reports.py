"""CSV report exports for the Student Task and Submission Management System.

The data already shown in the app is written to a CSV file that a teacher
or a student can open in Excel.  This module never runs SQL and never
imports sqlite3: it calls the functions in database.py.
"""

import csv
import os

import database as db

TASK_HEADER = ["Student", "Username", "Status", "Submitted at", "Feedback"]


def _write_csv(path, header, rows):
    """Write the header and rows to path and return (ok, message)."""
    if not path or not str(path).strip():
        return False, "Choose a file name first."
    path = str(path).strip()
    folder = os.path.dirname(os.path.abspath(path))
    try:
        if not os.path.isdir(folder):
            os.makedirs(folder)
        with open(path, "w", newline="", encoding="utf-8-sig") as csv_file:
            writer = csv.writer(csv_file)
            writer.writerow(header)
            writer.writerows(rows)
    except OSError as exc:
        return False, f"Could not write the file: {exc}"
    return True, f"Report written to {path}"


def export_task_report(task_id, path):
    """Write one row per student for a task and return (ok, message)."""
    task = db.get_task(task_id)
    if task is None:
        return False, "Task not found."
    rows = []
    for student in db.get_task_submissions(task_id):
        rows.append([
            student["full_name"],
            student["username"],
            student["status"],
            student["submitted_at"] or "",
            student["feedback"] or "",
        ])
    return _write_csv(path, TASK_HEADER, rows)

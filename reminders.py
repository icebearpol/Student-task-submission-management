"""Deadline helpers: how many days are left, and which tasks are due soon.

This module holds no database code and no interface code. It takes the rows that
`database.get_student_tasks()` returns and works with plain dates. `today` is
always a parameter, so the sample below and the tests can use a fixed date.
"""
from datetime import date


def days_left(due_date, today):
    """Whole days until due_date; 0 means today, negative means overdue.

    Returns None when either date cannot be read, so a bad date gives no
    reminder instead of an error. Compare the result with ``is None`` and with
    ``< 0``: the number 0 is a real answer (due today), never "no answer".
    """
    try:
        return (date.fromisoformat(due_date) - date.fromisoformat(today)).days
    except (TypeError, ValueError):
        return None


def due_soon(rows, today, within=7):
    """Not Submitted rows due in 0..within days, sorted by days_left then title.

    Each returned row is a copy with an extra ``days_left`` key, so the dicts
    passed in are never changed.
    """
    found = []
    for row in rows:
        if row.get("status") != "Not Submitted":
            continue
        left = days_left(row["due_date"], today)
        if left is None or left < 0 or left > within:
            continue
        copy = dict(row)
        copy["days_left"] = left
        found.append(copy)
    return sorted(found, key=lambda r: (r["days_left"], r["title"]))


# A few made-up rows in the shape get_student_tasks() returns, for the demo.
SAMPLE_TODAY = "2026-12-02"
SAMPLE_ROWS = [
    {"task_id": 1, "title": "Reading Log", "due_date": "2026-12-02", "status": "Not Submitted"},
    {"task_id": 2, "title": "Chapter 3 Quiz", "due_date": "2026-12-03", "status": "Not Submitted"},
    {"task_id": 3, "title": "Math Drill", "due_date": "2026-12-05", "status": "Not Submitted"},
    {"task_id": 4, "title": "Book Report", "due_date": "2026-12-05", "status": "Not Submitted"},
    {"task_id": 5, "title": "Essay Draft", "due_date": "2026-12-09", "status": "Not Submitted"},
    {"task_id": 6, "title": "Lab Report", "due_date": "2026-12-10", "status": "Not Submitted"},
    {"task_id": 7, "title": "Old Worksheet", "due_date": "2026-12-01", "status": "Not Submitted"},
    {"task_id": 8, "title": "Typed Notes", "due_date": "2026-12-04", "status": "Reviewed"},
]


if __name__ == "__main__":
    print(f"Today is {SAMPLE_TODAY}. Tasks due in the next 7 days:")
    soon = due_soon(SAMPLE_ROWS, SAMPLE_TODAY)
    if not soon:
        print("  (none)")
    for row in soon:
        days = row["days_left"]
        word = "day" if days == 1 else "days"
        print(f"  {row['title']} - due {row['due_date']} ({days} {word} left)")

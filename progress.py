"""Progress calculations for tasks and students (no database access)."""

SUBMITTED_STATUSES = ("Submitted", "Late", "Reviewed")


def _percent(part, total):
    """Return part as a whole-number percentage of total, or 0 when total is 0."""
    if total == 0:
        return 0
    return round(part * 100 / total)


def task_progress(rows, due_date):
    """Return submission counts and whole-number rates for one task's rows."""
    total = len(rows)
    submitted = 0
    reviewed = 0
    late = 0
    on_time = 0
    for row in rows:
        if row["status"] in SUBMITTED_STATUSES:
            submitted += 1
        if row["status"] == "Reviewed":
            reviewed += 1
        submitted_at = row["submitted_at"]
        if submitted_at:
            if submitted_at[:10] > due_date:
                late += 1
            else:
                on_time += 1
    return {
        "total": total,
        "submitted": submitted,
        "not_submitted": total - submitted,
        "reviewed": reviewed,
        "late": late,
        "on_time": on_time,
        "percent_submitted": _percent(submitted, total),
        "percent_reviewed": _percent(reviewed, total),
    }


if __name__ == "__main__":
    sample_rows = [
        {
            "student_id": 1,
            "full_name": "Ana Cruz",
            "submitted_at": "2026-11-20 09:15:00",
            "feedback": "Good work",
            "status": "Reviewed",
        },
        {
            "student_id": 2,
            "full_name": "Ben Reyes",
            "submitted_at": None,
            "feedback": None,
            "status": "Not Submitted",
        },
        {
            "student_id": 3,
            "full_name": "Cara Lim",
            "submitted_at": None,
            "feedback": None,
            "status": "Not Submitted",
        },
    ]
    print("Task due 2026-11-18:", task_progress(sample_rows, "2026-11-18"))

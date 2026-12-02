"""Tests for database.py. Run from the project folder:

    python -m unittest discover tests -v

Each test uses a fresh temporary database, so the real student_tasks.db is never touched.
"""

import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import database as db  # noqa: E402


class DatabaseTestCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.original_db = db.DB_FILE
        db.DB_FILE = os.path.join(self.tmp.name, "test.db")
        db.init_db()
        db.register_user("Teacher One", "teacher", "secret1", "Teacher")
        db.register_user("Student One", "student", "secret1", "Student")
        self.teacher = db.login("teacher", "secret1")
        self.student = db.login("student", "secret1")

    def tearDown(self):
        db.DB_FILE = self.original_db
        self.tmp.cleanup()

    def make_task(self, due="2999-12-31"):
        db.create_task("Activity 1", "Answer the questions.", due, self.teacher["id"])
        return db.get_tasks()[-1]["id"]


class TestAuthentication(DatabaseTestCase):
    def test_login_correct_password(self):
        self.assertEqual(self.student["role"], "Student")

    def test_login_wrong_password(self):
        self.assertIsNone(db.login("student", "wrong"))

    def test_duplicate_username(self):
        ok, _ = db.register_user("Other", "student", "secret1", "Student")
        self.assertFalse(ok)

    def test_short_password(self):
        ok, _ = db.register_user("Other", "other", "123", "Student")
        self.assertFalse(ok)


class TestTasks(DatabaseTestCase):
    def test_create_task(self):
        self.make_task()
        self.assertEqual(len(db.get_tasks()), 1)

    def test_invalid_due_date(self):
        ok, _ = db.create_task("Bad", "", "12/31/2026", self.teacher["id"])
        self.assertFalse(ok)

    def test_delete_task_removes_submissions(self):
        task_id = self.make_task()
        db.submit_work(task_id, self.student["id"], "My work")
        db.delete_task(task_id)
        self.assertEqual(db.get_student_tasks(self.student["id"]), [])


class TestSubmissionsAndFeedback(DatabaseTestCase):
    def status(self, task_id):
        rows = db.get_student_tasks(self.student["id"])
        return next(r["status"] for r in rows if r["task_id"] == task_id)

    def test_not_submitted(self):
        self.assertEqual(self.status(self.make_task()), "Not Submitted")

    def test_submit_on_time(self):
        task_id = self.make_task()
        db.submit_work(task_id, self.student["id"], "My work")
        self.assertEqual(self.status(task_id), "Submitted")

    def test_submit_late(self):
        task_id = self.make_task(due="2000-01-01")
        db.submit_work(task_id, self.student["id"], "My work")
        self.assertEqual(self.status(task_id), "Late")

    def test_empty_submission(self):
        ok, _ = db.submit_work(self.make_task(), self.student["id"], "   ")
        self.assertFalse(ok)

    def test_feedback_marks_reviewed_and_locks(self):
        task_id = self.make_task()
        db.submit_work(task_id, self.student["id"], "My work")
        sub = db.get_task_submissions(task_id)[0]
        ok, _ = db.save_feedback(sub["submission_id"], "Good job")
        self.assertTrue(ok)
        self.assertEqual(self.status(task_id), "Reviewed")
        ok, _ = db.submit_work(task_id, self.student["id"], "Changed")
        self.assertFalse(ok)

    def test_teacher_sees_students_who_did_not_submit(self):
        task_id = self.make_task()
        rows = db.get_task_submissions(task_id)
        self.assertEqual([r["status"] for r in rows], ["Not Submitted"])


class TestNotFoundMessages(DatabaseTestCase):
    def test_update_missing_task(self):
        ok, msg = db.update_task(9999, "Title", "Desc", "2999-12-31")
        self.assertFalse(ok)
        self.assertEqual(msg, "Task not found.")

    def test_delete_missing_task(self):
        ok, msg = db.delete_task(9999)
        self.assertFalse(ok)
        self.assertEqual(msg, "Task not found.")

    def test_submit_missing_task(self):
        ok, msg = db.submit_work(9999, self.student["id"], "My work")
        self.assertFalse(ok)
        self.assertEqual(msg, "Task not found.")


class TestRoleChecks(DatabaseTestCase):
    def test_student_cannot_create_task(self):
        ok, msg = db.create_task("Title", "Desc", "2999-12-31", self.student["id"])
        self.assertFalse(ok)
        self.assertEqual(msg, "Only teachers can create tasks.")

    def test_teacher_cannot_submit_work(self):
        task_id = self.make_task()
        ok, msg = db.submit_work(task_id, self.teacher["id"], "My work")
        self.assertFalse(ok)
        self.assertEqual(msg, "Only students can submit work.")


if __name__ == "__main__":
    unittest.main()

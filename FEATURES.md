# Features

| # | Feature Name | Short Description | Where in the code | Assigned Developer |
| --- | --- | --- | --- | --- |
| 1 | Registration | Create an account with full name, username, password (6+ characters) and role | `RegisterScreen`, `register_user()` | UI Developer + Data Layer Developer |
| 2 | Login and Roles | Log in and open the Teacher or Student dashboard; logout returns to login | `LoginScreen`, `login()` | UI Developer + Data Layer Developer |
| 3 | Task Management | Teacher creates, edits and deletes tasks with a title, description and due date | `TeacherScreen`, `TaskDialog`, `create_task()`, `update_task()`, `delete_task()` | UI Developer (U1, U3) |
| 4 | Task View | Student sees all tasks with due date and own status | `StudentScreen`, `get_student_tasks()` | UI Developer (U2) |
| 5 | Submission | Student types and submits work; can resubmit until it is reviewed | `StudentScreen.submit()`, `submit_work()` | Data Layer Developer (D2, D3) |
| 6 | Submission Monitoring | Teacher sees every student's status for a task, plus status counts | `TeacherScreen.load_submissions()`, `get_task_submissions()` | UI Developer |
| 7 | Feedback | Teacher writes feedback on a submission; student reads it and the work is locked | `TeacherScreen.save_feedback()`, `save_feedback()` | Data Layer Developer |
| 8 | Status Tracking | Status is worked out as Not Submitted, Submitted, Late or Reviewed | `compute_status()` | Data Layer Developer |

Replace each role with the member's name once the Project Lead finishes task L2. QA / Tester tests every feature (see TESTING.md).

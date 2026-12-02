"""Student Task and Submission Management System - run this file to start.

    python main.py

The interface uses Tkinter (included with Python). All data operations are
in database.py.
"""

from datetime import date, timedelta
import tkinter as tk
from tkinter import ttk, messagebox, filedialog

import database as db
import progress
import reminders
import reports

# ------------------------------------------------------------------- design
BG = "#f1f5f9"        # page background
CARD = "#ffffff"      # white panels
DARK = "#1e293b"      # header bar
PRIMARY = "#2563eb"
PRIMARY_DARK = "#1d4ed8"
TEXT = "#0f172a"
MUTED = "#64748b"
BORDER = "#cbd5e1"
READONLY_BG = "#f8fafc"

FONT = ("Segoe UI", 10)
FONT_BOLD = ("Segoe UI", 10, "bold")
FONT_SMALL = ("Segoe UI", 9)
FONT_TITLE = ("Segoe UI", 20, "bold")
FONT_HEADING = ("Segoe UI", 12, "bold")

STATUS_COLORS = {
    "Not Submitted": "#64748b",
    "Submitted": "#2563eb",
    "Late": "#dc2626",
    "Reviewed": "#16a34a",
}
STATUS_TAGS = {"Not Submitted": "notsub", "Submitted": "sub",
               "Late": "late", "Reviewed": "rev"}
# Choices in the student's status filter. "All" means no filtering.
STATUS_FILTERS = ["All"] + list(STATUS_COLORS)
# Hints for the teacher's empty right-hand panel.
NO_TASK_HINT = ("Select a task on the left, then a student, to read their work "
                "and give feedback.")
NO_STUDENT_HINT = "Select a student above to read their work and write feedback."


def apply_theme(root):
    style = ttk.Style(root)
    style.theme_use("clam")
    root.configure(bg=BG)
    style.configure(".", font=FONT, background=BG, foreground=TEXT)
    style.configure("TFrame", background=BG)
    style.configure("Card.TFrame", background=CARD)
    style.configure("Header.TFrame", background=DARK)
    style.configure("TLabel", background=BG, foreground=TEXT)
    style.configure("Card.TLabel", background=CARD, foreground=TEXT)
    style.configure("Muted.TLabel", background=BG, foreground=MUTED)
    style.configure("CardMuted.TLabel", background=CARD, foreground=MUTED, font=FONT_SMALL)
    style.configure("CardTitle.TLabel", background=CARD, foreground=TEXT, font=FONT_HEADING)
    style.configure("CardField.TLabel", background=CARD, foreground=MUTED, font=FONT_BOLD)
    style.configure("Header.TLabel", background=DARK, foreground="white", font=FONT_HEADING)
    style.configure("Title.TLabel", background=BG, foreground=TEXT, font=FONT_TITLE)

    style.configure("TEntry", padding=7, fieldbackground="white", bordercolor=BORDER)
    style.configure("TCombobox", padding=7, fieldbackground="white")

    style.configure("Primary.TButton", background=PRIMARY, foreground="white",
                    font=FONT_BOLD, padding=(16, 8), borderwidth=0, focusthickness=0)
    style.map("Primary.TButton",
              background=[("disabled", "#cbd5e1"), ("active", PRIMARY_DARK)],
              foreground=[("disabled", "#f1f5f9")])
    style.configure("Secondary.TButton", background="#e2e8f0", foreground=TEXT,
                    font=FONT, padding=(14, 7), borderwidth=0, focusthickness=0)
    style.map("Secondary.TButton", background=[("active", "#cbd5e1")])
    style.configure("Danger.TButton", background="#fee2e2", foreground="#b91c1c",
                    font=FONT, padding=(14, 7), borderwidth=0, focusthickness=0)
    style.map("Danger.TButton", background=[("active", "#fecaca")])

    style.configure("Treeview", background=CARD, fieldbackground=CARD, rowheight=32,
                    borderwidth=0, font=FONT)
    style.configure("Treeview.Heading", background="#e2e8f0", foreground=TEXT,
                    font=FONT_BOLD, padding=8, relief="flat")
    style.map("Treeview", background=[("selected", "#dbeafe")],
              foreground=[("selected", TEXT)])
    style.map("Treeview.Heading", background=[("active", "#cbd5e1")])
    style.configure("Vertical.TScrollbar", background="#cbd5e1", troughcolor=BG,
                    bordercolor=BG, arrowcolor=MUTED, relief="flat")
    style.configure("Primary.Horizontal.TProgressbar", background=PRIMARY,
                    troughcolor="#e2e8f0", bordercolor=CARD, lightcolor=PRIMARY,
                    darkcolor=PRIMARY)


def set_text(widget, text, editable=False):
    """Replace the contents of a Text widget (grey background = read-only)."""
    widget.config(state="normal")
    widget.delete("1.0", "end")
    widget.insert("1.0", text)
    widget.config(state="normal" if editable else "disabled",
                  bg=CARD if editable else READONLY_BG)


def make_text(parent, height=4):
    return tk.Text(parent, height=height, wrap="word", font=FONT, bg=CARD, fg=TEXT,
                   relief="flat", padx=10, pady=8, highlightthickness=1,
                   highlightbackground=BORDER, highlightcolor=PRIMARY,
                   insertbackground=TEXT)


def default_due_date():
    """Return the date 7 days from today as YYYY-MM-DD."""
    return (date.today() + timedelta(days=7)).isoformat()


def make_card(parent, title=None):
    """A white panel. Returns (card, body); put your widgets in body."""
    card = ttk.Frame(parent, style="Card.TFrame", padding=16)
    if title:
        ttk.Label(card, text=title, style="CardTitle.TLabel").pack(anchor="w", pady=(0, 10))
    body = ttk.Frame(card, style="Card.TFrame")
    body.pack(fill="both", expand=True)
    return card, body


def make_tree(parent, columns, height, expand=True):
    """columns = [(id, heading, width), ...]. Packs itself into parent."""
    holder = ttk.Frame(parent, style="Card.TFrame")
    holder.pack(fill="both" if expand else "x", expand=expand)
    tree = ttk.Treeview(holder, columns=[c[0] for c in columns], show="headings",
                        selectmode="browse", height=height)
    for col_id, heading, width in columns:
        tree.heading(col_id, text=heading, anchor="w")
        tree.column(col_id, width=width, anchor="w")
    scroll = ttk.Scrollbar(holder, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=scroll.set)
    tree.pack(side="left", fill="both", expand=True)
    scroll.pack(side="right", fill="y")
    for status, tag in STATUS_TAGS.items():
        tree.tag_configure(tag, foreground=STATUS_COLORS[status])
    return tree


def centre_window(win, parent):
    """Place a popup window in the middle of the main window."""
    win.update_idletasks()
    top = parent.winfo_toplevel()
    width, height = win.winfo_reqwidth(), win.winfo_reqheight()
    x = top.winfo_rootx() + (top.winfo_width() - width) // 2
    y = top.winfo_rooty() + (top.winfo_height() - height) // 2
    win.geometry(f"+{max(x, 0)}+{max(y, 0)}")


class StatBar(ttk.Frame):
    """A row of small number cards, e.g. 'Late: 2'."""

    def __init__(self, parent, items):
        super().__init__(parent)
        self.values = {}
        for i, (key, caption, color) in enumerate(items):
            self.columnconfigure(i, weight=1, uniform="stat")
            card = ttk.Frame(self, style="Card.TFrame", padding=(16, 6))
            card.grid(row=0, column=i, sticky="ew", padx=(0 if i == 0 else 10, 0))
            value = tk.Label(card, text="0", font=("Segoe UI", 18, "bold"), fg=color, bg=CARD)
            value.pack(anchor="w")
            tk.Label(card, text=caption, font=FONT_SMALL, fg=MUTED, bg=CARD).pack(anchor="w")
            self.values[key] = value

    def set_counts(self, counts):
        for key, label in self.values.items():
            label.config(text=str(counts.get(key, 0)))


def build_header(screen, app, role):
    bar = ttk.Frame(screen, style="Header.TFrame", padding=(24, 14))
    bar.pack(fill="x")
    ttk.Label(bar, text="Student Task and Submission Management",
              style="Header.TLabel").pack(side="left")
    ttk.Button(bar, text="Logout", style="Secondary.TButton",
               command=app.show_login).pack(side="right")
    tk.Label(bar, text=role.upper(), font=("Segoe UI", 8, "bold"), bg=PRIMARY,
             fg="white", padx=10, pady=3).pack(side="right", padx=14)
    ttk.Label(bar, text=app.user["full_name"], style="Header.TLabel").pack(side="right")


def status_counts(statuses):
    counts = {s: 0 for s in STATUS_COLORS}
    for s in statuses:
        counts[s] += 1
    counts["total"] = len(statuses)
    return counts


# ------------------------------------------------------------------ main app
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Student Task and Submission Management System")
        self.geometry("1150x760")
        self.minsize(1000, 700)
        apply_theme(self)
        self.user = None
        self.frame = None
        self.show_login()

    def _switch(self, frame_class):
        if self.frame is not None:
            self.frame.destroy()
        self.frame = frame_class(self)
        self.frame.pack(fill="both", expand=True)

    def show_login(self):
        self.user = None
        self._switch(LoginScreen)

    def show_register(self):
        self._switch(RegisterScreen)

    def show_dashboard(self, user):
        self.user = user
        self._switch(TeacherScreen if user["role"] == "Teacher" else StudentScreen)


# ------------------------------------------------------------ login/register
class LoginScreen(ttk.Frame):
    def __init__(self, app):
        super().__init__(app)
        self.app = app
        card = ttk.Frame(self, style="Card.TFrame", padding=36)
        card.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(card, text="Welcome back", font=FONT_TITLE, bg=CARD, fg=TEXT).pack(anchor="w")
        ttk.Label(card, text="Student Task and Submission Management System",
                  style="CardMuted.TLabel").pack(anchor="w", pady=(2, 22))

        ttk.Label(card, text="Username", style="CardField.TLabel").pack(anchor="w")
        self.username = ttk.Entry(card, width=36)
        self.username.pack(fill="x", pady=(4, 14))
        ttk.Label(card, text="Password", style="CardField.TLabel").pack(anchor="w")
        self.password = ttk.Entry(card, width=36, show="*")
        self.password.pack(fill="x", pady=(4, 22))

        ttk.Button(card, text="Log in", style="Primary.TButton",
                   command=self.login).pack(fill="x")
        ttk.Label(card, text="New here?", style="CardMuted.TLabel").pack(pady=(18, 4))
        ttk.Button(card, text="Create an account", style="Secondary.TButton",
                   command=app.show_register).pack(fill="x")

        self.password.bind("<Return>", lambda e: self.login())
        self.username.bind("<Return>", lambda e: self.password.focus())
        self.username.focus()

    def login(self):
        user = db.login(self.username.get(), self.password.get())
        if user is None:
            messagebox.showerror("Login failed", "Incorrect username or password.")
            return
        self.app.show_dashboard(user)


class RegisterScreen(ttk.Frame):
    def __init__(self, app):
        super().__init__(app)
        self.app = app
        card = ttk.Frame(self, style="Card.TFrame", padding=36)
        card.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(card, text="Create an account", font=FONT_TITLE, bg=CARD, fg=TEXT).pack(anchor="w")
        ttk.Label(card, text="Choose Teacher or Student to get the right dashboard.",
                  style="CardMuted.TLabel").pack(anchor="w", pady=(2, 20))

        def field(label, **kwargs):
            ttk.Label(card, text=label, style="CardField.TLabel").pack(anchor="w")
            widget = ttk.Entry(card, width=36, **kwargs)
            widget.pack(fill="x", pady=(4, 12))
            return widget

        self.full_name = field("Full name")
        self.username = field("Username")
        self.password = field("Password (at least 6 characters)", show="*")
        self.confirm = field("Confirm password", show="*")
        ttk.Label(card, text="Role", style="CardField.TLabel").pack(anchor="w")
        self.role = ttk.Combobox(card, values=db.ROLES, state="readonly", width=34)
        self.role.set("Student")
        self.role.pack(fill="x", pady=(4, 20))

        ttk.Button(card, text="Register", style="Primary.TButton",
                   command=self.register).pack(fill="x")
        ttk.Button(card, text="Back to login", style="Secondary.TButton",
                   command=app.show_login).pack(fill="x", pady=(10, 0))
        self.full_name.focus()
        for widget in (self.full_name, self.username, self.password, self.confirm):
            widget.bind("<Return>", lambda e: self.register())

    def register(self):
        if self.password.get() != self.confirm.get():
            messagebox.showerror("Registration failed", "Passwords do not match.")
            return
        ok, msg = db.register_user(self.full_name.get(), self.username.get(),
                                   self.password.get(), self.role.get())
        if ok:
            messagebox.showinfo("Success", msg)
            self.app.show_login()
        else:
            messagebox.showerror("Registration failed", msg)


# ------------------------------------------------------------- task dialog
class TaskDialog(tk.Toplevel):
    """Used by teachers to create or edit a task."""

    def __init__(self, parent, task, on_save, on_done):
        super().__init__(parent)
        self.on_save, self.on_done = on_save, on_done
        self.title("Edit Task" if task else "New Task")
        self.configure(bg=CARD)
        self.resizable(False, False)

        frm = ttk.Frame(self, style="Card.TFrame", padding=24)
        frm.pack()
        ttk.Label(frm, text="Edit task" if task else "New task",
                  style="CardTitle.TLabel").pack(anchor="w", pady=(0, 14))
        ttk.Label(frm, text="Title", style="CardField.TLabel").pack(anchor="w")
        self.title_entry = ttk.Entry(frm, width=52)
        self.title_entry.pack(fill="x", pady=(4, 12))
        ttk.Label(frm, text="Due date (YYYY-MM-DD)", style="CardField.TLabel").pack(anchor="w")
        self.due_entry = ttk.Entry(frm, width=20)
        self.due_entry.pack(anchor="w", pady=(4, 12))
        ttk.Label(frm, text="Description (optional)",
                  style="CardField.TLabel").pack(anchor="w")
        self.desc_text = make_text(frm, height=7)
        self.desc_text.pack(fill="x", pady=(4, 16))

        btns = ttk.Frame(frm, style="Card.TFrame")
        btns.pack(anchor="e")
        ttk.Button(btns, text="Cancel", style="Secondary.TButton",
                   command=self.destroy).pack(side="left", padx=(0, 8))
        ttk.Button(btns, text="Save task", style="Primary.TButton",
                   command=self.save).pack(side="left")

        if task:
            self.title_entry.insert(0, task["title"])
            self.due_entry.insert(0, task["due_date"])
            self.desc_text.insert("1.0", task["description"])
        else:
            self.due_entry.insert(0, default_due_date())
        self.title_entry.focus()
        self.transient(parent)
        self.grab_set()
        centre_window(self, parent)
        self.bind("<Escape>", lambda e: self.destroy())

    def save(self):
        ok, msg = self.on_save(self.title_entry.get(),
                               self.desc_text.get("1.0", "end"),
                               self.due_entry.get())
        if not ok:
            messagebox.showerror("Cannot save task", msg, parent=self)
            return
        self.destroy()
        self.on_done()


# ------------------------------------------------------------ teacher screen
class TeacherScreen(ttk.Frame):
    def __init__(self, app):
        super().__init__(app)
        self.app = app
        self.sub_rows = {}
        build_header(self, app, "Teacher")

        page = ttk.Frame(self, padding=(24, 18))
        page.pack(fill="both", expand=True)
        ttk.Label(page, text=f"Hello, {app.user['full_name']}", style="Title.TLabel").pack(anchor="w")
        ttk.Label(page, text="Create tasks, then select one to see your students' work "
                             "and give feedback.", style="Muted.TLabel").pack(anchor="w", pady=(0, 14))

        self.stats = StatBar(page, [("tasks", "Total tasks", DARK),
                                    ("Not Submitted", "Not submitted", STATUS_COLORS["Not Submitted"]),
                                    ("Submitted", "Submitted", STATUS_COLORS["Submitted"]),
                                    ("Late", "Late", STATUS_COLORS["Late"]),
                                    ("Reviewed", "Reviewed", STATUS_COLORS["Reviewed"])])
        self.stats.pack(fill="x", pady=(0, 14))

        body = ttk.Frame(page)
        body.pack(fill="both", expand=True)
        body.columnconfigure(0, weight=2, uniform="cols")
        body.columnconfigure(1, weight=3, uniform="cols")
        body.rowconfigure(0, weight=1)

        # left: tasks
        left, lbody = make_card(body, "Tasks")
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 12))
        btns = ttk.Frame(lbody, style="Card.TFrame")
        btns.pack(side="bottom", fill="x", pady=(12, 0))
        ttk.Button(btns, text="+ New task", style="Primary.TButton",
                   command=self.new_task).grid(row=0, column=0, sticky="w", padx=(0, 8))
        ttk.Button(btns, text="Edit", style="Secondary.TButton",
                   command=self.edit_task).grid(row=0, column=1, sticky="w", padx=(0, 8))
        ttk.Button(btns, text="Delete", style="Danger.TButton",
                   command=self.delete_task).grid(row=0, column=2, sticky="w")
        ttk.Button(btns, text="Export CSV", style="Secondary.TButton",
                   command=self.export_csv).grid(row=1, column=0, columnspan=3,
                                                 sticky="w", pady=(8, 0))
        self.task_hint = ttk.Label(lbody, text="", style="CardMuted.TLabel",
                                   wraplength=300, justify="left")
        self.task_hint.pack(side="bottom", pady=(8, 0))
        self.progress_row = ttk.Frame(lbody, style="Card.TFrame")
        self.progress_row.pack(side="bottom", fill="x", pady=(10, 0))
        self.progress_shown = True
        self.progress_label = ttk.Label(self.progress_row, text="",
                                        style="CardMuted.TLabel",
                                        wraplength=300, justify="left")
        self.progress_label.pack(anchor="w", pady=(0, 4))
        self.progress_bar = ttk.Progressbar(self.progress_row, maximum=100,
                                            style="Primary.Horizontal.TProgressbar")
        self.progress_bar.pack(fill="x")
        self.task_tree = make_tree(lbody, [("title", "Title", 190), ("due", "Due date", 100)], 12)
        self.task_tree.bind("<<TreeviewSelect>>", lambda e: self.load_submissions())

        # right: submissions and feedback
        right, rbody = make_card(body)
        right.grid(row=0, column=1, sticky="nsew")
        self.feedback_text = make_text(rbody, height=2)
        self.feedback_text.pack(side="bottom", fill="x")
        feedback_bar = ttk.Frame(rbody, style="Card.TFrame")
        feedback_bar.pack(side="bottom", fill="x", pady=(8, 4))
        ttk.Label(feedback_bar, text="Your feedback",
                  style="CardField.TLabel").pack(side="left")
        ttk.Button(feedback_bar, text="Save feedback", style="Primary.TButton",
                   command=self.save_feedback).pack(side="right")
        self.right_title = ttk.Label(rbody, text="Select a task on the left",
                                     style="CardTitle.TLabel", wraplength=480, justify="left")
        self.right_title.pack(anchor="w")
        self.right_desc = ttk.Label(rbody, text="", style="CardMuted.TLabel", wraplength=480,
                                    justify="left")
        self.right_desc.pack(anchor="w", pady=(2, 6))
        ttk.Label(rbody, text="Students and status",
                  style="CardField.TLabel").pack(anchor="w", pady=(0, 2))
        self.sub_tree = make_tree(rbody, [("student", "Student", 190),
                                          ("status", "Status", 120),
                                          ("when", "Submitted at", 150)], 3, expand=False)
        self.sub_tree.bind("<<TreeviewSelect>>", lambda e: self.show_submission())
        ttk.Label(rbody, text="Student's work",
                  style="CardField.TLabel").pack(anchor="w", pady=(6, 4))
        self.work_text = make_text(rbody, height=4)
        self.work_text.pack(fill="both", expand=True)
        set_text(self.work_text, NO_TASK_HINT)

        self.refresh_tasks()

    # --- helpers
    def selected_task_id(self):
        sel = self.task_tree.selection()
        return int(sel[0]) if sel else None

    def refresh_tasks(self, select_id=None):
        self.task_tree.delete(*self.task_tree.get_children())
        tasks = db.get_tasks()
        for t in tasks:
            self.task_tree.insert("", "end", iid=str(t["id"]),
                                  values=(t["title"], t["due_date"]))
        self.task_hint.config(text="" if tasks else
                              "No tasks yet. Click \"+ New task\" to create one.")
        if select_id is not None and self.task_tree.exists(str(select_id)):
            self.task_tree.selection_set(str(select_id))
        else:
            self.load_submissions()

    def load_submissions(self, select_student=None):
        self.sub_tree.delete(*self.sub_tree.get_children())
        self.sub_rows = {}
        set_text(self.work_text, NO_TASK_HINT)
        self.feedback_text.delete("1.0", "end")
        task_id = self.selected_task_id()
        counts = {"tasks": len(self.task_tree.get_children())}
        if task_id is None:
            self.right_title.config(text="Select a task on the left")
            self.right_desc.config(text="")
            self.show_progress([], None)
            self.stats.set_counts(counts)
            return
        task = db.get_task(task_id)
        self.right_title.config(text=task["title"])
        self.right_desc.config(text=f"Due {task['due_date']}.  " +
                               (task["description"] or "No description."))
        rows = db.get_task_submissions(task_id)
        if not rows:
            set_text(self.work_text, "No students have registered yet.")
        else:
            set_text(self.work_text, NO_STUDENT_HINT)
        for r in rows:
            iid = str(r["student_id"])
            self.sub_rows[iid] = r
            self.sub_tree.insert("", "end", iid=iid, tags=(STATUS_TAGS[r["status"]],),
                                 values=(r["full_name"], r["status"], r["submitted_at"] or "-"))
        counts.update(status_counts([r["status"] for r in rows]))
        self.stats.set_counts(counts)
        self.show_progress(rows, task["due_date"])
        if select_student and self.sub_tree.exists(select_student):
            self.sub_tree.selection_set(select_student)

    def show_progress(self, rows, due_date):
        """Update the progress line and bar under the task list."""
        if due_date is None:
            self.progress_label.config(text="")
            self.progress_bar.config(value=0)
            if self.progress_shown:
                self.progress_row.pack_forget()
                self.progress_shown = False
            return
        if not self.progress_shown:
            self.progress_row.pack(side="bottom", fill="x", pady=(10, 0))
            self.progress_shown = True
        info = progress.task_progress(rows, due_date)
        if info["total"] == 0:
            self.progress_label.config(text="No students to count yet.")
        else:
            self.progress_label.config(
                text=f"{info['submitted']} of {info['total']} students submitted "
                     f"({info['percent_submitted']}%)")
        self.progress_bar.config(value=info["percent_submitted"])

    def show_submission(self):
        sel = self.sub_tree.selection()
        if not sel:
            if self.selected_task_id() is None:
                set_text(self.work_text, NO_TASK_HINT)
            else:
                set_text(self.work_text, NO_STUDENT_HINT)
            return
        row = self.sub_rows[sel[0]]
        set_text(self.work_text, row["content"] or "(This student has not submitted yet.)")
        self.feedback_text.delete("1.0", "end")
        if row["feedback"]:
            self.feedback_text.insert("1.0", row["feedback"])

    # --- actions
    def new_task(self):
        TaskDialog(self, None,
                   lambda t, d, due: db.create_task(t, d, due, self.app.user["id"]),
                   self.refresh_tasks)

    def edit_task(self):
        task_id = self.selected_task_id()
        if task_id is None:
            messagebox.showwarning("Edit task", "Please select a task first.")
            return
        TaskDialog(self, db.get_task(task_id),
                   lambda t, d, due: db.update_task(task_id, t, d, due),
                   lambda: self.refresh_tasks(task_id))

    def delete_task(self):
        task_id = self.selected_task_id()
        if task_id is None:
            messagebox.showwarning("Delete task", "Please select a task first.")
            return
        if messagebox.askyesno("Delete task",
                               "Delete this task and all of its submissions?\n"
                               "This cannot be undone."):
            ok, msg = db.delete_task(task_id)
            if not ok:
                messagebox.showerror("Delete task", msg)
            self.refresh_tasks()

    def export_csv(self):
        """Ask for a file name and write the selected task's report."""
        task_id = self.selected_task_id()
        if task_id is None:
            messagebox.showwarning("Export CSV", "Please select a task first.")
            return
        path = filedialog.asksaveasfilename(
            parent=self, title="Export task report", defaultextension=".csv",
            filetypes=[("CSV file", "*.csv")],
            initialfile=f"task-{task_id}-report.csv")
        if not path:
            return
        ok, msg = reports.export_task_report(task_id, path)
        if ok:
            messagebox.showinfo("Export CSV", msg)
        else:
            messagebox.showerror("Export CSV", msg)

    def save_feedback(self):
        sel = self.sub_tree.selection()
        if not sel:
            messagebox.showwarning("Feedback", "Please select a student first.")
            return
        row = self.sub_rows[sel[0]]
        if row["submission_id"] is None:
            messagebox.showwarning("Feedback", "This student has not submitted yet.")
            return
        ok, msg = db.save_feedback(row["submission_id"],
                                   self.feedback_text.get("1.0", "end"))
        if ok:
            messagebox.showinfo("Feedback", msg)
            self.load_submissions(select_student=sel[0])
        else:
            messagebox.showerror("Feedback", msg)


# ------------------------------------------------------------ student screen
class StudentScreen(ttk.Frame):
    def __init__(self, app):
        super().__init__(app)
        self.app = app
        self.all_rows = []
        self.rows = {}
        build_header(self, app, "Student")

        page = ttk.Frame(self, padding=(24, 18))
        page.pack(fill="both", expand=True)
        ttk.Label(page, text=f"Hello, {app.user['full_name']}", style="Title.TLabel").pack(anchor="w")
        ttk.Label(page, text="Select a task to read it, submit your work, and see your teacher's "
                             "feedback.", style="Muted.TLabel").pack(anchor="w", pady=(0, 14))

        self.stats = StatBar(page, [("total", "Total tasks", DARK),
                                    ("Not Submitted", "Not submitted", STATUS_COLORS["Not Submitted"]),
                                    ("Submitted", "Submitted", STATUS_COLORS["Submitted"]),
                                    ("Late", "Late", STATUS_COLORS["Late"]),
                                    ("Reviewed", "Reviewed", STATUS_COLORS["Reviewed"])])
        self.stats.pack(fill="x", pady=(0, 14))

        body = ttk.Frame(page)
        body.pack(fill="both", expand=True)
        # The task list needs a little more room than the teacher's list so
        # that the Status column is not cut off at the minimum window size.
        body.columnconfigure(0, weight=5, uniform="cols")
        body.columnconfigure(1, weight=7, uniform="cols")
        body.rowconfigure(0, weight=1)

        left, lbody = make_card(body, "My Tasks")
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 12))
        filter_row = ttk.Frame(lbody, style="Card.TFrame")
        filter_row.pack(fill="x", pady=(0, 8))
        ttk.Label(filter_row, text="Filter by status",
                  style="CardMuted.TLabel").pack(side="left")
        self.status_filter = ttk.Combobox(filter_row, values=STATUS_FILTERS,
                                          state="readonly", width=14)
        self.status_filter.set("All")
        self.status_filter.pack(side="left", padx=(8, 0))
        self.status_filter.bind("<<ComboboxSelected>>", lambda e: self.fill_tasks())
        self.task_hint = ttk.Label(lbody, text="", style="CardMuted.TLabel",
                                   wraplength=320, justify="left")
        self.task_hint.pack(side="bottom", pady=(8, 0))
        self.soon_label = ttk.Label(lbody, text="", style="CardMuted.TLabel",
                                    wraplength=320, justify="left")
        self.soon_label.pack(side="bottom", anchor="w", pady=(0, 4))
        ttk.Label(lbody, text="Due soon", style="CardField.TLabel").pack(
            side="bottom", anchor="w", pady=(12, 4))
        self.task_tree = make_tree(lbody, [("title", "Title", 160),
                                           ("due", "Due date", 85),
                                           ("status", "Status", 100)], 12)
        self.task_tree.bind("<<TreeviewSelect>>", lambda e: self.show_task())

        right, rbody = make_card(body)
        right.grid(row=0, column=1, sticky="nsew")
        self.title_label = ttk.Label(rbody, text="No task selected", style="CardTitle.TLabel",
                                     wraplength=480, justify="left")
        self.title_label.pack(anchor="w")
        meta = ttk.Frame(rbody, style="Card.TFrame")
        meta.pack(anchor="w", pady=(2, 10))
        self.due_label = ttk.Label(meta, text="", style="CardMuted.TLabel")
        self.due_label.pack(side="left")
        self.status_label = tk.Label(meta, text="", font=FONT_BOLD, bg=CARD, fg=MUTED)
        self.status_label.pack(side="left", padx=(10, 0))

        self.feedback_text = make_text(rbody, height=3)
        self.feedback_text.pack(side="bottom", fill="x")
        ttk.Label(rbody, text="Teacher's feedback", style="CardField.TLabel").pack(
            side="bottom", anchor="w", pady=(12, 4))
        self.submit_btn = ttk.Button(rbody, text="Submit work", style="Primary.TButton",
                                     command=self.submit, state="disabled")
        self.submit_btn.pack(side="bottom", anchor="e", pady=(10, 0))
        ttk.Label(rbody, text="Description", style="CardField.TLabel").pack(anchor="w", pady=(0, 4))
        self.desc_text = make_text(rbody, height=3)
        self.desc_text.pack(fill="x")
        ttk.Label(rbody, text="Your work", style="CardField.TLabel").pack(anchor="w", pady=(12, 4))
        self.work_text = make_text(rbody, height=5)
        self.work_text.pack(fill="both", expand=True)

        self.refresh_tasks()

    def selected_task_id(self):
        sel = self.task_tree.selection()
        return int(sel[0]) if sel else None

    def refresh_tasks(self, select_id=None):
        self.all_rows = db.get_student_tasks(self.app.user["id"])
        self.rows = {str(r["task_id"]): r for r in self.all_rows}
        self.fill_tasks(select_id)
        self.show_due_soon()

    def show_due_soon(self):
        """List the tasks still to do that are due in the next 7 days."""
        soon = reminders.due_soon(self.all_rows, date.today().isoformat())
        if not soon:
            self.soon_label.config(text="Nothing due in the next 7 days.")
            return
        lines = []
        for row in soon[:3]:
            left = row["days_left"]
            if left == 0:
                when = "due today"
            elif left == 1:
                when = "due in 1 day"
            else:
                when = f"due in {left} days"
            lines.append(f"{row['title']} - {when}")
        if len(soon) > 3:
            lines.append(f"+{len(soon) - 3} more")
        self.soon_label.config(text="\n".join(lines))

    def fill_tasks(self, select_id=None):
        """Redraw the list with only the tasks that match the status filter."""
        self.task_tree.delete(*self.task_tree.get_children())
        chosen = self.status_filter.get()
        shown = 0
        for r in self.all_rows:
            if chosen != "All" and r["status"] != chosen:
                continue
            self.task_tree.insert("", "end", iid=str(r["task_id"]),
                                  tags=(STATUS_TAGS[r["status"]],),
                                  values=(r["title"], r["due_date"], r["status"]))
            shown += 1
        self.task_hint.config(text=self.empty_hint(chosen, shown))
        self.stats.set_counts(status_counts([r["status"] for r in self.all_rows]))
        if select_id is not None and self.task_tree.exists(str(select_id)):
            self.task_tree.selection_set(str(select_id))
        else:
            self.show_task()

    def empty_hint(self, chosen, shown):
        """Text shown under the task list when nothing is listed."""
        if shown:
            return ""
        if not self.all_rows:
            return "No tasks yet. Your teacher has not posted any activities."
        return f"No tasks marked {chosen}."

    def show_task(self):
        task_id = self.selected_task_id()
        if task_id is None:
            self.title_label.config(text="No task selected")
            self.due_label.config(text="")
            self.status_label.config(text="")
            set_text(self.desc_text, "Select a task from the list to see its details.")
            set_text(self.work_text, "")
            set_text(self.feedback_text, "")
            self.submit_btn.config(text="Submit work", state="disabled")
            return
        row = self.rows[str(task_id)]
        locked = row["status"] == "Reviewed"
        self.title_label.config(text=row["title"])
        self.due_label.config(text=f"Due {row['due_date']}")
        self.status_label.config(text=row["status"], fg=STATUS_COLORS[row["status"]])
        set_text(self.desc_text, row["description"] or "(No description)")
        set_text(self.work_text, row["content"] or "", editable=not locked)
        set_text(self.feedback_text, row["feedback"] or "(No feedback yet)")
        if locked:
            self.submit_btn.config(text="Work locked (reviewed)", state="disabled")
        else:
            self.submit_btn.config(text="Resubmit work" if row["content"] else "Submit work",
                                   state="normal")

    def submit(self):
        task_id = self.selected_task_id()
        if task_id is None:
            messagebox.showwarning("Submit", "Please select a task first.")
            return
        ok, msg = db.submit_work(task_id, self.app.user["id"],
                                 self.work_text.get("1.0", "end"))
        if ok:
            messagebox.showinfo("Submit", msg)
            self.refresh_tasks(task_id)
        else:
            messagebox.showerror("Submit", msg)


if __name__ == "__main__":
    db.init_db()
    App().mainloop()

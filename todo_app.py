import tkinter as tk
from tkinter import messagebox, simpledialog
from tkinter import ttk
import json
import os

FILE_NAME = "todo_data.json"


class ToDoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List App")
        self.root.geometry("820x650")
        self.root.resizable(False, False)
        self.root.configure(bg="#f3f6fb")

        self.tasks = []
        self.load_tasks()

        self.setup_style()
        self.build_ui()
        self.refresh_list()
        self.update_status("Ready")

    def setup_style(self):
        self.style = ttk.Style()
        self.style.theme_use("clam")

        self.style.configure("TFrame", background="#f3f6fb")
        self.style.configure("Header.TFrame", background="#2563eb")
        self.style.configure("TLabel", background="#f3f6fb", foreground="#111827", font=("Segoe UI", 10))
        self.style.configure(
            "Header.TLabel",
            background="#2563eb",
            foreground="white",
            font=("Segoe UI", 18, "bold"),
        )
        self.style.configure(
            "SubHeader.TLabel",
            background="#2563eb",
            foreground="#dbeafe",
            font=("Segoe UI", 10),
        )

    def build_ui(self):
        header = ttk.Frame(self.root, style="Header.TFrame")
        header.pack(fill="x", padx=16, pady=16)

        title_frame = ttk.Frame(header, style="Header.TFrame")
        title_frame.pack(fill="x", padx=20, pady=18)

        ttk.Label(title_frame, text="To-Do List Application", style="Header.TLabel").pack(anchor="w")
        ttk.Label(
            title_frame,
            text="Organize your daily tasks with a clean and simple dashboard",
            style="SubHeader.TLabel",
        ).pack(anchor="w", pady=(4, 0))

        main = ttk.Frame(self.root)
        main.pack(fill="both", expand=True, padx=16, pady=(0, 10))

        # Left panel
        left_card = tk.Frame(
            main,
            bg="white",
            bd=0,
            highlightthickness=1,
            highlightbackground="#dbe3f0",
        )
        left_card.place(x=0, y=0, width=310, height=500)

        tk.Label(
            left_card,
            text="Add New Task",
            bg="white",
            fg="#111827",
            font=("Segoe UI", 14, "bold"),
        ).pack(anchor="w", padx=18, pady=(16, 8))

        tk.Label(
            left_card,
            text="Task Title",
            bg="white",
            fg="#334155",
            font=("Segoe UI", 10, "bold"),
        ).pack(anchor="w", padx=18, pady=(8, 4))
        self.task_entry = tk.Entry(left_card, font=("Segoe UI", 11), bd=1, relief="solid")
        self.task_entry.pack(fill="x", padx=18, ipady=8)

        tk.Label(
            left_card,
            text="Optional Note",
            bg="white",
            fg="#334155",
            font=("Segoe UI", 10, "bold"),
        ).pack(anchor="w", padx=18, pady=(14, 4))
        self.note_entry = tk.Entry(left_card, font=("Segoe UI", 11), bd=1, relief="solid")
        self.note_entry.pack(fill="x", padx=18, ipady=8)

        tk.Label(
            left_card,
            text="Priority",
            bg="white",
            fg="#334155",
            font=("Segoe UI", 10, "bold"),
        ).pack(anchor="w", padx=18, pady=(14, 4))
        self.priority_var = tk.StringVar(value="Medium")
        self.priority_box = ttk.Combobox(
            left_card,
            textvariable=self.priority_var,
            values=["Low", "Medium", "High"],
            state="readonly",
            font=("Segoe UI", 10),
        )
        self.priority_box.pack(fill="x", padx=18, ipady=4)

        btn_frame = tk.Frame(left_card, bg="white")
        btn_frame.pack(fill="x", padx=18, pady=18)

        tk.Button(
            btn_frame,
            text="Add Task",
            command=self.add_task,
            bg="#2563eb",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            activebackground="#1d4ed8",
            activeforeground="white",
            relief="flat",
            height=1,
        ).pack(fill="x", pady=(0, 8))

        tk.Button(
            btn_frame,
            text="Edit Task",
            command=self.update_task,
            bg="#f59e0b",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            activebackground="#d97706",
            activeforeground="white",
            relief="flat",
            height=1,
        ).pack(fill="x", pady=(0, 8))

        tk.Button(
            btn_frame,
            text="Mark Completed",
            command=self.complete_task,
            bg="#16a34a",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            activebackground="#15803d",
            activeforeground="white",
            relief="flat",
            height=1,
        ).pack(fill="x", pady=(0, 8))

        tk.Button(
            btn_frame,
            text="Delete Task",
            command=self.delete_task,
            bg="#dc2626",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            activebackground="#b91c1c",
            activeforeground="white",
            relief="flat",
            height=1,
        ).pack(fill="x")

        # Right panel
        right_card = tk.Frame(
            main,
            bg="white",
            bd=0,
            highlightthickness=1,
            highlightbackground="#dbe3f0",
        )
        right_card.place(x=330, y=0, width=474, height=500)

        top_row = tk.Frame(right_card, bg="white")
        top_row.pack(fill="x", padx=18, pady=(16, 8))

        tk.Label(
            top_row,
            text="Your Tasks",
            bg="white",
            fg="#111827",
            font=("Segoe UI", 14, "bold"),
        ).pack(side="left")

        self.count_label = tk.Label(
            top_row,
            text="0 tasks",
            bg="white",
            fg="#2563eb",
            font=("Segoe UI", 10, "bold"),
        )
        self.count_label.pack(side="right")

        search_row = tk.Frame(right_card, bg="white")
        search_row.pack(fill="x", padx=18, pady=(2, 10))

        tk.Label(
            search_row,
            text="Search",
            bg="white",
            fg="#334155",
            font=("Segoe UI", 10, "bold"),
        ).pack(anchor="w")
        self.search_entry = tk.Entry(search_row, font=("Segoe UI", 11), bd=1, relief="solid")
        self.search_entry.pack(fill="x", ipady=8)
        self.search_entry.bind("<KeyRelease>", lambda e: self.refresh_list())

        list_frame = tk.Frame(right_card, bg="white")
        list_frame.pack(fill="both", expand=True, padx=18, pady=(0, 12))

        self.listbox = tk.Listbox(
            list_frame,
            font=("Segoe UI", 11),
            height=15,
            bd=0,
            highlightthickness=1,
            highlightbackground="#dbe3f0",
            selectbackground="#dbeafe",
            selectforeground="#111827",
            activestyle="none",
        )
        scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.listbox.yview)
        self.listbox.configure(yscrollcommand=scrollbar.set)

        self.listbox.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Bottom bar
        bottom = tk.Frame(self.root, bg="#eaf1ff", height=40)
        bottom.pack(fill="x", padx=16, pady=(0, 14))
        bottom.pack_propagate(False)

        self.status_label = tk.Label(
            bottom,
            text="Ready",
            bg="#eaf1ff",
            fg="#1e3a8a",
            font=("Segoe UI", 10, "bold"),
        )
        self.status_label.pack(side="left", padx=14)

        tk.Button(
            bottom,
            text="Save Tasks",
            command=self.save_tasks,
            bg="#64748b",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            activebackground="#475569",
            activeforeground="white",
            relief="flat",
            width=12,
        ).pack(side="right", padx=10, pady=4)

        tk.Button(
            bottom,
            text="Refresh",
            command=self.refresh_list,
            bg="#64748b",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            activebackground="#475569",
            activeforeground="white",
            relief="flat",
            width=12,
        ).pack(side="right", pady=4)

        self.root.bind("<Return>", lambda event: self.add_task())

    def update_status(self, message="Ready"):
        total = len(self.tasks)
        completed = sum(1 for task in self.tasks if task.get("completed", False))
        pending = total - completed
        self.count_label.config(text=f"{total} tasks")
        self.status_label.config(text=f"{message} | Pending: {pending} | Completed: {completed}")

    def add_task(self):
        task = self.task_entry.get().strip()
        note = self.note_entry.get().strip()
        priority = self.priority_var.get()

        if not task:
            messagebox.showwarning("Warning", "Please enter a task title.")
            return

        self.tasks.append(
            {
                "task": task,
                "note": note,
                "priority": priority,
                "completed": False,
            }
        )

        self.task_entry.delete(0, tk.END)
        self.note_entry.delete(0, tk.END)
        self.priority_var.set("Medium")
        self.refresh_list()
        self.save_tasks()
        self.update_status("Task added successfully")

    def get_filtered_tasks(self):
        query = self.search_entry.get().strip().lower()
        if not query:
            return self.tasks

        return [
            task for task in self.tasks
            if query in task.get("task", "").lower()
            or query in task.get("note", "").lower()
            or query in task.get("priority", "").lower()
        ]

    def update_task(self):
        selected = self.listbox.curselection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a task to edit.")
            return

        index = selected[0]
        visible_tasks = self.get_filtered_tasks()
        old_task = visible_tasks[index]
        old_index = self.tasks.index(old_task)

        new_task = simpledialog.askstring(
            "Edit Task",
            "Enter new task title:",
            initialvalue=old_task.get("task", ""),
        )
        if not new_task or not new_task.strip():
            return

        new_note = simpledialog.askstring(
            "Edit Note",
            "Enter note (optional):",
            initialvalue=old_task.get("note", ""),
        )
        if new_note is None:
            new_note = old_task.get("note", "")

        new_priority = simpledialog.askstring(
            "Edit Priority",
            "Enter priority: Low / Medium / High",
            initialvalue=old_task.get("priority", "Medium"),
        )
        if new_priority is None:
            new_priority = old_task.get("priority", "Medium")

        new_priority = new_priority.strip().capitalize()
        if new_priority not in ["Low", "Medium", "High"]:
            messagebox.showerror("Error", "Priority must be Low, Medium, or High.")
            return

        self.tasks[old_index] = {
            "task": new_task.strip(),
            "note": new_note.strip(),
            "priority": new_priority,
            "completed": old_task.get("completed", False),
        }

        self.refresh_list()
        self.save_tasks()
        self.update_status("Task updated successfully")

    def complete_task(self):
        selected = self.listbox.curselection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a task to mark completed.")
            return

        index = selected[0]
        visible_tasks = self.get_filtered_tasks()
        task = visible_tasks[index]
        task_index = self.tasks.index(task)

        self.tasks[task_index]["completed"] = True
        self.refresh_list()
        self.save_tasks()
        self.update_status("Task marked as completed")

    def delete_task(self):
        selected = self.listbox.curselection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a task to delete.")
            return

        index = selected[0]
        visible_tasks = self.get_filtered_tasks()
        task = visible_tasks[index]
        task_index = self.tasks.index(task)

        confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this task?")
        if confirm:
            del self.tasks[task_index]
            self.refresh_list()
            self.save_tasks()
            self.update_status("Task deleted")

    def refresh_list(self):
        self.listbox.delete(0, tk.END)
        visible_tasks = self.get_filtered_tasks()

        for i, task in enumerate(visible_tasks, start=1):
            status = "✓ Completed" if task.get("completed", False) else "Pending"
            note = f" | {task.get('note', '')}" if task.get("note", "") else ""
            display = f"{i}. {task.get('task', 'Untitled Task')} [{task.get('priority', 'Medium')}] - {status}{note}"
            self.listbox.insert(tk.END, display)

        self.update_status("List refreshed")

    def save_tasks(self):
        with open(FILE_NAME, "w", encoding="utf-8") as f:
            json.dump(self.tasks, f, indent=4)

    def load_tasks(self):
        if os.path.exists(FILE_NAME):
            try:
                with open(FILE_NAME, "r", encoding="utf-8") as f:
                    self.tasks = json.load(f)
            except Exception:
                self.tasks = []
        else:
            self.tasks = []

        for task in self.tasks:
            task.setdefault("note", "")
            task.setdefault("priority", "Medium")
            task.setdefault("completed", False)


if __name__ == "__main__":
    root = tk.Tk()
    app = ToDoApp(root)
    root.mainloop()
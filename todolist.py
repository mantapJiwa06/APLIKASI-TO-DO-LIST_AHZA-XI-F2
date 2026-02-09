import tkinter as tk
from tkinter import ttk, messagebox, filedialog, simpledialog
from datetime import datetime, timedelta
import json
import os
from enum import Enum
import threading
import time

class Priority(Enum):
    LOW = "Rendah"
    MEDIUM = "Sedang"
    HIGH = "Tinggi"
    URGENT = "Mendesak"

class Task:
    def __init__(self, title, description="", priority=Priority.MEDIUM, due_date=None):
        self.id = int(time.time() * 1000)
        self.title = title
        self.description = description
        self.priority = priority
        self.due_date = due_date
        self.completed = False
        self.subtasks = []
        self.created_at = datetime.now()
        self.reminder_set = False
        self.reminder_time = None

    def add_subtask(self, subtask_title):
        subtask = {"id": int(time.time() * 1000) + len(self.subtasks), "title": subtask_title, "completed": False}
        self.subtasks.append(subtask)
        return subtask

    def remove_subtask(self, subtask_id):
        self.subtasks = [s for s in self.subtasks if s["id"] != subtask_id]

    def toggle_subtask(self, subtask_id):
        for subtask in self.subtasks:
            if subtask["id"] == subtask_id:
                subtask["completed"] = not subtask["completed"]

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "priority": self.priority.value,
            "due_date": self.due_date,
            "completed": self.completed,
            "subtasks": self.subtasks,
            "created_at": self.created_at.isoformat(),
            "reminder_set": self.reminder_set,
            "reminder_time": self.reminder_time
        }

    @staticmethod
    def from_dict(data):
        task = Task(data["title"], data.get("description", ""), 
                   Priority[list(Priority).__len__() > 0 and any(p.value == data.get("priority", "Sedang") for p in Priority) and 
                   [p for p in Priority if p.value == data.get("priority", "Sedang")][0] or Priority.MEDIUM],
                   data.get("due_date"))
        task.id = data["id"]
        task.completed = data.get("completed", False)
        task.subtasks = data.get("subtasks", [])
        task.reminder_set = data.get("reminder_set", False)
        task.reminder_time = data.get("reminder_time")
        return task

class TodoListApp:
    def __init__(self, root):
        self.root = root
        self.root.title("📋 Aplikasi To-Do List")
        self.root.geometry("900x700")
        self.root.configure(bg="#f0f0f0")
        
        self.tasks = []
        self.selected_task = None
        self.data_file = "tasks.json"
        self.load_tasks()
        
        self.setup_ui()
        self.check_reminders_thread()

    def setup_ui(self):
        # Header
        header_frame = tk.Frame(self.root, bg="#2c3e50", height=60)
        header_frame.pack(fill=tk.X)
        
        title_label = tk.Label(header_frame, text="📋 Aplikasi To-Do List", 
                               font=("Arial", 18, "bold"), bg="#2c3e50", fg="white")
        title_label.pack(pady=10)

        # Main Content Frame
        content_frame = tk.Frame(self.root, bg="white")
        content_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Left Panel - Task List
        left_panel = tk.Frame(content_frame, bg="white")
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))

        tk.Label(left_panel, text="Daftar Tugas", font=("Arial", 12, "bold"), 
                bg="white").pack(anchor=tk.W, pady=(0, 5))

        # Buttons for task management
        button_frame = tk.Frame(left_panel, bg="white")
        button_frame.pack(fill=tk.X, pady=(0, 10))

        tk.Button(button_frame, text="+ Tugas Baru", command=self.add_task_dialog, 
                 bg="#27ae60", fg="white", font=("Arial", 10), width=12).pack(side=tk.LEFT, padx=2)
        tk.Button(button_frame, text="✏️ Edit", command=self.edit_task_dialog, 
                 bg="#3498db", fg="white", font=("Arial", 10), width=8).pack(side=tk.LEFT, padx=2)
        tk.Button(button_frame, text="🗑️ Hapus", command=self.delete_task, 
                 bg="#e74c3c", fg="white", font=("Arial", 10), width=8).pack(side=tk.LEFT, padx=2)

        # Task List with Treeview
        tree_frame = tk.Frame(left_panel, bg="white")
        tree_frame.pack(fill=tk.BOTH, expand=True, pady=5)

        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.task_tree = ttk.Treeview(tree_frame, columns=("Priority", "Status", "Due Date"), 
                                      height=15, yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.task_tree.yview)

        self.task_tree.heading("#0", text="Tugas")
        self.task_tree.heading("Priority", text="Prioritas")
        self.task_tree.heading("Status", text="Status")
        self.task_tree.heading("Due Date", text="Tenggat Waktu")

        self.task_tree.column("#0", width=250)
        self.task_tree.column("Priority", width=80)
        self.task_tree.column("Status", width=70)
        self.task_tree.column("Due Date", width=100)

        self.task_tree.pack(fill=tk.BOTH, expand=True)
        self.task_tree.bind("<<TreeviewSelect>>", self.on_task_select)
        self.task_tree.bind("<Double-1>", lambda e: self.toggle_task_complete())

        # Right Panel - Task Details
        right_panel = tk.Frame(content_frame, bg="white", width=250)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, padx=(5, 0))
        right_panel.pack_propagate(False)

        tk.Label(right_panel, text="Detail Tugas", font=("Arial", 12, "bold"), 
                bg="white").pack(anchor=tk.W, pady=(0, 10))

        # Task Details Display
        self.details_text = tk.Text(right_panel, height=20, width=40, bg="#ecf0f1", 
                                    font=("Arial", 10), relief=tk.FLAT, padx=10, pady=10)
        self.details_text.pack(fill=tk.BOTH, expand=True, pady=(0, 5))
        self.details_text.config(state=tk.DISABLED)

        # Subtasks Button
        tk.Button(right_panel, text="➕ Tambah Sub-Tugas", command=self.add_subtask_dialog, 
                 bg="#f39c12", fg="white", font=("Arial", 9), width=30).pack(pady=2)

        # Reminder Button
        tk.Button(right_panel, text="🔔 Atur Pengingat", command=self.set_reminder_dialog, 
                 bg="#9b59b6", fg="white", font=("Arial", 9), width=30).pack(pady=2)

        # Kalender View Button
        tk.Button(right_panel, text="📅 Tampilkan Kalender", command=self.show_calendar_view, 
                 bg="#1abc9c", fg="white", font=("Arial", 9), width=30).pack(pady=2)

        # Save/Load Buttons
        save_frame = tk.Frame(right_panel, bg="white")
        save_frame.pack(fill=tk.X, pady=(10, 0))

        tk.Button(save_frame, text="💾 Simpan", command=self.save_tasks, 
                 bg="#34495e", fg="white", font=("Arial", 9), width=14).pack(side=tk.LEFT, padx=2)
        tk.Button(save_frame, text="📂 Muat", command=self.load_tasks_dialog, 
                 bg="#34495e", fg="white", font=("Arial", 9), width=14).pack(side=tk.LEFT, padx=2)

        self.refresh_task_list()

    def add_task_dialog(self):
        dialog = tk.Toplevel(self.root)
        dialog.title("Tambah Tugas Baru")
        dialog.geometry("400x350")
        dialog.grab_set()

        tk.Label(dialog, text="Judul Tugas:", font=("Arial", 10, "bold")).pack(anchor=tk.W, padx=10, pady=(10, 0))
        title_entry = tk.Entry(dialog, font=("Arial", 10), width=40)
        title_entry.pack(padx=10, pady=(0, 10), fill=tk.X)

        tk.Label(dialog, text="Deskripsi:", font=("Arial", 10, "bold")).pack(anchor=tk.W, padx=10, pady=(0, 0))
        desc_text = tk.Text(dialog, font=("Arial", 10), height=5, width=40)
        desc_text.pack(padx=10, pady=(0, 10), fill=tk.BOTH, expand=True)

        tk.Label(dialog, text="Prioritas:", font=("Arial", 10, "bold")).pack(anchor=tk.W, padx=10, pady=(0, 0))
        priority_var = tk.StringVar(value="Sedang")
        priority_menu = ttk.Combobox(dialog, textvariable=priority_var, 
                                     values=[p.value for p in Priority], state="readonly", width=35)
        priority_menu.pack(padx=10, pady=(0, 10))

        tk.Label(dialog, text="Tanggal Jatuh Tempo (YYYY-MM-DD):", font=("Arial", 10, "bold")).pack(anchor=tk.W, padx=10, pady=(0, 0))
        date_entry = tk.Entry(dialog, font=("Arial", 10), width=40)
        date_entry.pack(padx=10, pady=(0, 15), fill=tk.X)
        date_entry.insert(0, (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d"))

        def save_new_task():
            title = title_entry.get().strip()
            if not title:
                messagebox.showwarning("Peringatan", "Judul tugas tidak boleh kosong!")
                return

            description = desc_text.get("1.0", tk.END).strip()
            priority = Priority[next(i for i, p in enumerate(Priority) if p.value == priority_var.get())]
            due_date = date_entry.get().strip() or None

            try:
                if due_date:
                    datetime.strptime(due_date, "%Y-%m-%d")
            except ValueError:
                messagebox.showerror("Error", "Format tanggal tidak valid! Gunakan YYYY-MM-DD")
                return

            task = Task(title, description, priority, due_date)
            self.tasks.append(task)
            self.refresh_task_list()
            dialog.destroy()
            messagebox.showinfo("Sukses", "Tugas baru berhasil ditambahkan!")

        tk.Button(dialog, text="Simpan", command=save_new_task, bg="#27ae60", 
                 fg="white", font=("Arial", 10), width=15).pack(pady=10)

    def edit_task_dialog(self):
        if not self.selected_task:
            messagebox.showwarning("Peringatan", "Pilih tugas terlebih dahulu!")
            return

        task = self.selected_task
        dialog = tk.Toplevel(self.root)
        dialog.title("Edit Tugas")
        dialog.geometry("400x350")
        dialog.grab_set()

        tk.Label(dialog, text="Judul Tugas:", font=("Arial", 10, "bold")).pack(anchor=tk.W, padx=10, pady=(10, 0))
        title_entry = tk.Entry(dialog, font=("Arial", 10), width=40)
        title_entry.insert(0, task.title)
        title_entry.pack(padx=10, pady=(0, 10), fill=tk.X)

        tk.Label(dialog, text="Deskripsi:", font=("Arial", 10, "bold")).pack(anchor=tk.W, padx=10, pady=(0, 0))
        desc_text = tk.Text(dialog, font=("Arial", 10), height=5, width=40)
        desc_text.insert(tk.END, task.description)
        desc_text.pack(padx=10, pady=(0, 10), fill=tk.BOTH, expand=True)

        tk.Label(dialog, text="Prioritas:", font=("Arial", 10, "bold")).pack(anchor=tk.W, padx=10, pady=(0, 0))
        priority_var = tk.StringVar(value=task.priority.value)
        priority_menu = ttk.Combobox(dialog, textvariable=priority_var, 
                                     values=[p.value for p in Priority], state="readonly", width=35)
        priority_menu.pack(padx=10, pady=(0, 10))

        tk.Label(dialog, text="Tanggal Jatuh Tempo (YYYY-MM-DD):", font=("Arial", 10, "bold")).pack(anchor=tk.W, padx=10, pady=(0, 0))
        date_entry = tk.Entry(dialog, font=("Arial", 10), width=40)
        date_entry.insert(0, task.due_date or "")
        date_entry.pack(padx=10, pady=(0, 15), fill=tk.X)

        def save_edited_task():
            title = title_entry.get().strip()
            if not title:
                messagebox.showwarning("Peringatan", "Judul tugas tidak boleh kosong!")
                return

            description = desc_text.get("1.0", tk.END).strip()
            priority = Priority[next(i for i, p in enumerate(Priority) if p.value == priority_var.get())]
            due_date = date_entry.get().strip() or None

            try:
                if due_date:
                    datetime.strptime(due_date, "%Y-%m-%d")
            except ValueError:
                messagebox.showerror("Error", "Format tanggal tidak valid! Gunakan YYYY-MM-DD")
                return

            task.title = title
            task.description = description
            task.priority = priority
            task.due_date = due_date
            self.refresh_task_list()
            dialog.destroy()
            messagebox.showinfo("Sukses", "Tugas berhasil diperbarui!")

        tk.Button(dialog, text="Simpan", command=save_edited_task, bg="#27ae60", 
                 fg="white", font=("Arial", 10), width=15).pack(pady=10)

    def delete_task(self):
        if not self.selected_task:
            messagebox.showwarning("Peringatan", "Pilih tugas terlebih dahulu!")
            return

        if messagebox.askyesno("Konfirmasi", "Yakin ingin menghapus tugas ini?"):
            self.tasks.remove(self.selected_task)
            self.selected_task = None
            self.refresh_task_list()
            self.update_details()
            messagebox.showinfo("Sukses", "Tugas berhasil dihapus!")

    def toggle_task_complete(self):
        if not self.selected_task:
            return

        self.selected_task.completed = not self.selected_task.completed
        self.refresh_task_list()
        self.update_details()

    def add_subtask_dialog(self):
        if not self.selected_task:
            messagebox.showwarning("Peringatan", "Pilih tugas terlebih dahulu!")
            return

        dialog = tk.Toplevel(self.root)
        dialog.title("Tambah Sub-Tugas")
        dialog.geometry("300x120")
        dialog.grab_set()

        tk.Label(dialog, text="Judul Sub-Tugas:", font=("Arial", 10, "bold")).pack(anchor=tk.W, padx=10, pady=(10, 0))
        subtask_entry = tk.Entry(dialog, font=("Arial", 10), width=30)
        subtask_entry.pack(padx=10, pady=(0, 10), fill=tk.X)

        def save_subtask():
            title = subtask_entry.get().strip()
            if not title:
                messagebox.showwarning("Peringatan", "Judul sub-tugas tidak boleh kosong!")
                return

            self.selected_task.add_subtask(title)
            self.update_details()
            dialog.destroy()
            messagebox.showinfo("Sukses", "Sub-tugas berhasil ditambahkan!")

        tk.Button(dialog, text="Simpan", command=save_subtask, bg="#27ae60", 
                 fg="white", font=("Arial", 10), width=15).pack(pady=10)

    def set_reminder_dialog(self):
        if not self.selected_task:
            messagebox.showwarning("Peringatan", "Pilih tugas terlebih dahulu!")
            return

        dialog = tk.Toplevel(self.root)
        dialog.title("Atur Pengingat")
        dialog.geometry("300x150")
        dialog.grab_set()

        tk.Label(dialog, text="Waktu Pengingat (Jam:Menit):", font=("Arial", 10, "bold")).pack(anchor=tk.W, padx=10, pady=(10, 0))
        time_entry = tk.Entry(dialog, font=("Arial", 10), width=20)
        time_entry.pack(padx=10, pady=(0, 10), fill=tk.X)
        time_entry.insert(0, "09:00")

        tk.Label(dialog, text="Pesan Pengingat:", font=("Arial", 10, "bold")).pack(anchor=tk.W, padx=10, pady=(0, 0))
        msg_text = tk.Text(dialog, font=("Arial", 9), height=3, width=35)
        msg_text.pack(padx=10, pady=(0, 10), fill=tk.BOTH, expand=True)
        msg_text.insert(tk.END, f"Jangan lupa: {self.selected_task.title}")

        def save_reminder():
            time_str = time_entry.get().strip()
            try:
                datetime.strptime(time_str, "%H:%M")
            except ValueError:
                messagebox.showerror("Error", "Format waktu tidak valid! Gunakan HH:MM")
                return

            self.selected_task.reminder_set = True
            self.selected_task.reminder_time = time_str
            self.update_details()
            dialog.destroy()
            messagebox.showinfo("Sukses", "Pengingat berhasil diatur!")

        tk.Button(dialog, text="Simpan", command=save_reminder, bg="#9b59b6", 
                 fg="white", font=("Arial", 10), width=15).pack(pady=10)

    def show_calendar_view(self):
        if not self.tasks:
            messagebox.showinfo("Info", "Belum ada tugas!")
            return

        cal_window = tk.Toplevel(self.root)
        cal_window.title("📅 Tampilan Kalender")
        cal_window.geometry("600x400")

        # Get today and next 7 days
        today = datetime.now().date()
        
        tk.Label(cal_window, text="Jadwal Tugas (7 Hari Ke Depan)", 
                font=("Arial", 12, "bold"), bg="#2c3e50", fg="white").pack(fill=tk.X, pady=5)

        frame = tk.Frame(cal_window, bg="white")
        frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        for i in range(7):
            date = today + timedelta(days=i)
            date_tasks = [t for t in self.tasks if t.due_date == date.strftime("%Y-%m-%d")]

            date_label = tk.Label(frame, text=f"\n{date.strftime('%A, %d %B %Y')}", 
                                 font=("Arial", 10, "bold"), bg="#ecf0f1", justify=tk.LEFT)
            date_label.pack(fill=tk.X, pady=(5, 0), padx=5)

            if date_tasks:
                for task in date_tasks:
                    status = "✓" if task.completed else "○"
                    task_text = f"{status} [{task.priority.value}] {task.title}"
                    task_label = tk.Label(frame, text=task_text, font=("Arial", 9), 
                                        bg="white", justify=tk.LEFT)
                    task_label.pack(fill=tk.X, pady=2, padx=30)
            else:
                no_task = tk.Label(frame, text="Tidak ada tugas", font=("Arial", 9, "italic"), 
                                  bg="white", fg="#95a5a6")
                no_task.pack(fill=tk.X, pady=2, padx=30)

    def on_task_select(self, event):
        selection = self.task_tree.selection()
        if selection:
            item_id = selection[0]
            task_id = self.task_tree.item(item_id, "values")[3] if len(self.task_tree.item(item_id, "values")) > 3 else None
            
            if task_id:
                self.selected_task = next((t for t in self.tasks if str(t.id) == str(task_id)), None)
            else:
                # Fallback: get based on index
                try:
                    index = self.task_tree.index(item_id)
                    self.selected_task = self.tasks[index] if index < len(self.tasks) else None
                except:
                    self.selected_task = None
            
            self.update_details()

    def update_details(self):
        self.details_text.config(state=tk.NORMAL)
        self.details_text.delete("1.0", tk.END)

        if not self.selected_task:
            self.details_text.insert(tk.END, "Pilih tugas untuk melihat detail")
            self.details_text.config(state=tk.DISABLED)
            return

        task = self.selected_task
        details = f"📌 {task.title}\n"
        details += f"{'='*40}\n\n"
        details += f"Status: {'✓ Selesai' if task.completed else '○ Belum Selesai'}\n"
        details += f"Prioritas: {task.priority.value}\n"
        details += f"Due Date: {task.due_date or 'Tidak ada'}\n"
        details += f"Dibuat: {task.created_at.strftime('%d/%m/%Y %H:%M')}\n\n"

        if task.description:
            details += f"Deskripsi:\n{task.description}\n\n"

        if task.reminder_set:
            details += f"🔔 Pengingat: {task.reminder_time}\n\n"

        if task.subtasks:
            details += f"Sub-Tugas ({len([s for s in task.subtasks if s['completed']])}/{len(task.subtasks)}):\n"
            for subtask in task.subtasks:
                status = "✓" if subtask["completed"] else "○"
                details += f"  {status} {subtask['title']}\n"

        self.details_text.insert(tk.END, details)
        self.details_text.config(state=tk.DISABLED)

    def refresh_task_list(self):
        for item in self.task_tree.get_children():
            self.task_tree.delete(item)

        for task in sorted(self.tasks, key=lambda t: (t.priority.value != "Mendesak", 
                                                       t.priority.value != "Tinggi",
                                                       t.due_date or "9999-12-31")):
            status = "✓ Selesai" if task.completed else "○ Aktif"
            self.task_tree.insert("", tk.END, text=task.title, 
                                 values=(task.priority.value, status, task.due_date or "-", task.id))

    def save_tasks(self):
        data = [task.to_dict() for task in self.tasks]
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        messagebox.showinfo("Sukses", "Tugas berhasil disimpan!")

    def load_tasks_dialog(self):
        file = filedialog.askopenfilename(defaultextension=".json", filetypes=[("JSON files", "*.json")])
        if file:
            try:
                with open(file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.tasks = [Task.from_dict(task) for task in data]
                    self.refresh_task_list()
                    messagebox.showinfo("Sukses", "Tugas berhasil dimuat!")
            except Exception as e:
                messagebox.showerror("Error", f"Gagal memuat file: {e}")

    def load_tasks(self):
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.tasks = [Task.from_dict(task) for task in data]
            except Exception as e:
                print(f"Error loading tasks: {e}")
                self.tasks = []
        else:
            self.tasks = []

    def check_reminders_thread(self):
        def check():
            while True:
                time.sleep(60)  # Check every minute
                for task in self.tasks:
                    if task.reminder_set and not task.completed:
                        now = datetime.now().strftime("%H:%M")
                        if now == task.reminder_time:
                            messagebox.showinfo("🔔 Pengingat", f"Reminder: {task.title}")

        thread = threading.Thread(target=check, daemon=True)
        thread.start()

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoListApp(root)
    root.mainloop()

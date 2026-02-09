import json
import os
from datetime import datetime, timedelta
from enum import Enum
import time
from typing import List, Optional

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
                return True
        return False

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
        priority_map = {p.value: p for p in Priority}
        priority = priority_map.get(data.get("priority", "Sedang"), Priority.MEDIUM)
        
        task = Task(data["title"], data.get("description", ""), priority, data.get("due_date"))
        task.id = data["id"]
        task.completed = data.get("completed", False)
        task.subtasks = data.get("subtasks", [])
        task.reminder_set = data.get("reminder_set", False)
        task.reminder_time = data.get("reminder_time")
        return task


class TodoListApp:
    def __init__(self):
        self.tasks: List[Task] = []
        self.data_file = "tasks.json"
        self.load_tasks()

    def load_tasks(self):
        """Memuat tugas dari file JSON"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.tasks = [Task.from_dict(task) for task in data]
                    print(f"✅ {len(self.tasks)} tugas berhasil dimuat dari {self.data_file}")
            except Exception as e:
                print(f"⚠️ Error memuat file: {e}")
                self.tasks = []
        else:
            self.tasks = []

    def save_tasks(self):
        """Menyimpan tugas ke file JSON"""
        data = [task.to_dict() for task in self.tasks]
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"✅ {len(self.tasks)} tugas berhasil disimpan ke {self.data_file}")

    def display_task(self, task, show_details=False):
        """Menampilkan informasi task"""
        status = "✓" if task.completed else "○"
        subtask_info = f" [{len([s for s in task.subtasks if s['completed']])}/{len(task.subtasks)}]" if task.subtasks else ""
        reminder_icon = "🔔" if task.reminder_set else ""
        
        print(f"\n{status} [{task.priority.value}] {task.title} {reminder_icon}{subtask_info}")
        
        if show_details:
            print(f"   ID: {task.id}")
            print(f"   Status: {'Selesai' if task.completed else 'Aktif'}")
            print(f"   Tanggal Jatuh Tempo: {task.due_date or 'Tidak ada'}")
            if task.description:
                print(f"   Deskripsi: {task.description}")
            if task.reminder_set:
                print(f"   Pengingat: {task.reminder_time}")
            if task.subtasks:
                print(f"   Sub-Tugas:")
                for subtask in task.subtasks:
                    sub_status = "✓" if subtask["completed"] else "○"
                    print(f"      {sub_status} {subtask['title']}")

    def list_tasks(self):
        """Menampilkan semua tugas"""
        if not self.tasks:
            print("\n📭 Belum ada tugas. Tambahkan tugas baru dengan perintah 'tambah'")
            return

        print("\n" + "="*60)
        print("📋 DAFTAR TUGAS")
        print("="*60)
        
        # Sortir berdasarkan prioritas dan tanggal jatuh tempo
        sorted_tasks = sorted(self.tasks, key=lambda t: (
            t.completed,
            t.priority.value != "Mendesak",
            t.priority.value != "Tinggi",
            t.due_date or "9999-12-31"
        ))
        
        for idx, task in enumerate(sorted_tasks, 1):
            print(f"\n{idx}. ", end="")
            self.display_task(task)

        print("\n" + "="*60)
        print(f"Total: {len(self.tasks)} tugas ({len([t for t in self.tasks if t.completed])} selesai)")
        print("="*60 + "\n")

    def add_task(self):
        """Menambah tugas baru"""
        print("\n" + "="*60)
        print("➕ TAMBAH TUGAS BARU")
        print("="*60)
        
        title = input("Judul tugas: ").strip()
        if not title:
            print("❌ Judul tugas tidak boleh kosong!")
            return

        description = input("Deskripsi (opsional): ").strip()
        
        print("\nPrioritas:")
        for idx, p in enumerate(Priority, 1):
            print(f"  {idx}. {p.value}")
        
        try:
            priority_choice = int(input("Pilih prioritas (1-4) [default: 2]: ").strip() or "2")
            priority = list(Priority)[priority_choice - 1]
        except (ValueError, IndexError):
            priority = Priority.MEDIUM

        due_date = input("Tanggal jatuh tempo (YYYY-MM-DD) [opsional]: ").strip() or None
        if due_date:
            try:
                datetime.strptime(due_date, "%Y-%m-%d")
            except ValueError:
                print("❌ Format tanggal tidak valid!")
                return

        task = Task(title, description, priority, due_date)
        self.tasks.append(task)
        print(f"\n✅ Tugas '{title}' berhasil ditambahkan! (ID: {task.id})")

    def edit_task(self):
        """Mengedit tugas"""
        self.list_tasks()
        
        if not self.tasks:
            return

        try:
            task_idx = int(input("Nomor tugas yang akan diedit: ").strip()) - 1
            sorted_tasks = sorted(self.tasks, key=lambda t: (
                t.completed,
                t.priority.value != "Mendesak",
                t.priority.value != "Tinggi",
                t.due_date or "9999-12-31"
            ))
            task = sorted_tasks[task_idx]
        except (ValueError, IndexError):
            print("❌ Nomor tugas tidak valid!")
            return

        print(f"\nEdit Tugas: {task.title}")
        print("(Kosongkan untuk tetap menggunakan nilai lama)\n")

        new_title = input(f"Judul [{task.title}]: ").strip() or task.title
        new_description = input(f"Deskripsi [{task.description}]: ").strip() or task.description
        
        print("\nPrioritas:")
        for idx, p in enumerate(Priority, 1):
            print(f"  {idx}. {p.value}")
        
        try:
            priority_choice = input(f"Pilih prioritas (1-4) [{list(Priority).index(task.priority) + 1}]: ").strip()
            if priority_choice:
                task.priority = list(Priority)[int(priority_choice) - 1]
        except (ValueError, IndexError):
            pass

        new_due_date = input(f"Tanggal jatuh tempo [{task.due_date}]: ").strip() or task.due_date
        
        task.title = new_title
        task.description = new_description
        task.due_date = new_due_date
        
        print(f"\n✅ Tugas berhasil diperbarui!")

    def delete_task(self):
        """Menghapus tugas"""
        self.list_tasks()
        
        if not self.tasks:
            return

        try:
            task_idx = int(input("Nomor tugas yang akan dihapus: ").strip()) - 1
            sorted_tasks = sorted(self.tasks, key=lambda t: (
                t.completed,
                t.priority.value != "Mendesak",
                t.priority.value != "Tinggi",
                t.due_date or "9999-12-31"
            ))
            task = sorted_tasks[task_idx]
            
            confirm = input(f"\nYakin hapus '{task.title}'? (y/n): ").strip().lower()
            if confirm == 'y':
                self.tasks.remove(task)
                print("✅ Tugas berhasil dihapus!")
            else:
                print("❌ Pembatalan.")
        except (ValueError, IndexError):
            print("❌ Nomor tugas tidak valid!")

    def toggle_task_complete(self):
        """Menandai tugas sebagai selesai/belum selesai"""
        self.list_tasks()
        
        if not self.tasks:
            return

        try:
            task_idx = int(input("Nomor tugas: ").strip()) - 1
            sorted_tasks = sorted(self.tasks, key=lambda t: (
                t.completed,
                t.priority.value != "Mendesak",
                t.priority.value != "Tinggi",
                t.due_date or "9999-12-31"
            ))
            task = sorted_tasks[task_idx]
            task.completed = not task.completed
            status = "selesai ✓" if task.completed else "belum selesai ○"
            print(f"✅ Tugas ditandai {status}")
        except (ValueError, IndexError):
            print("❌ Nomor tugas tidak valid!")

    def view_task_details(self):
        """Melihat detail tugas"""
        self.list_tasks()
        
        if not self.tasks:
            return

        try:
            task_idx = int(input("Nomor tugas untuk melihat detail: ").strip()) - 1
            sorted_tasks = sorted(self.tasks, key=lambda t: (
                t.completed,
                t.priority.value != "Mendesak",
                t.priority.value != "Tinggi",
                t.due_date or "9999-12-31"
            ))
            task = sorted_tasks[task_idx]
            print("\n" + "="*60)
            self.display_task(task, show_details=True)
            print("="*60 + "\n")
        except (ValueError, IndexError):
            print("❌ Nomor tugas tidak valid!")

    def add_subtask(self):
        """Menambah sub-tugas"""
        self.list_tasks()
        
        if not self.tasks:
            return

        try:
            task_idx = int(input("Nomor tugas untuk menambah sub-tugas: ").strip()) - 1
            sorted_tasks = sorted(self.tasks, key=lambda t: (
                t.completed,
                t.priority.value != "Mendesak",
                t.priority.value != "Tinggi",
                t.due_date or "9999-12-31"
            ))
            task = sorted_tasks[task_idx]
            
            subtask_title = input("Judul sub-tugas: ").strip()
            if not subtask_title:
                print("❌ Judul sub-tugas tidak boleh kosong!")
                return
            
            task.add_subtask(subtask_title)
            print(f"✅ Sub-tugas berhasil ditambahkan!")
        except (ValueError, IndexError):
            print("❌ Nomor tugas tidak valid!")

    def toggle_subtask(self):
        """Menandai sub-tugas sebagai selesai"""
        self.list_tasks()
        
        if not self.tasks:
            return

        try:
            task_idx = int(input("Nomor tugas: ").strip()) - 1
            sorted_tasks = sorted(self.tasks, key=lambda t: (
                t.completed,
                t.priority.value != "Mendesak",
                t.priority.value != "Tinggi",
                t.due_date or "9999-12-31"
            ))
            task = sorted_tasks[task_idx]
            
            if not task.subtasks:
                print("❌ Tugas ini tidak memiliki sub-tugas!")
                return
            
            print(f"\nSub-tugas di '{task.title}':")
            for idx, subtask in enumerate(task.subtasks, 1):
                status = "✓" if subtask["completed"] else "○"
                print(f"  {idx}. {status} {subtask['title']}")
            
            subtask_idx = int(input("Nomor sub-tugas: ").strip()) - 1
            if 0 <= subtask_idx < len(task.subtasks):
                task.toggle_subtask(task.subtasks[subtask_idx]["id"])
                status = "selesai ✓" if task.subtasks[subtask_idx]["completed"] else "belum selesai ○"
                print(f"✅ Sub-tugas ditandai {status}")
            else:
                print("❌ Nomor sub-tugas tidak valid!")
        except (ValueError, IndexError):
            print("❌ Input tidak valid!")

    def set_reminder(self):
        """Mengatur pengingat"""
        self.list_tasks()
        
        if not self.tasks:
            return

        try:
            task_idx = int(input("Nomor tugas untuk mengatur pengingat: ").strip()) - 1
            sorted_tasks = sorted(self.tasks, key=lambda t: (
                t.completed,
                t.priority.value != "Mendesak",
                t.priority.value != "Tinggi",
                t.due_date or "9999-12-31"
            ))
            task = sorted_tasks[task_idx]
            
            reminder_time = input("Waktu pengingat (HH:MM) [contoh: 09:00]: ").strip()
            try:
                datetime.strptime(reminder_time, "%H:%M")
                task.reminder_set = True
                task.reminder_time = reminder_time
                print(f"✅ Pengingat diatur untuk jam {reminder_time}")
            except ValueError:
                print("❌ Format waktu tidak valid!")
        except (ValueError, IndexError):
            print("❌ Nomor tugas tidak valid!")

    def show_calendar(self):
        """Menampilkan kalender 7 hari ke depan"""
        today = datetime.now().date()
        
        print("\n" + "="*60)
        print("📅 KALENDER (7 HARI KE DEPAN)")
        print("="*60)
        
        for i in range(7):
            date = today + timedelta(days=i)
            date_tasks = [t for t in self.tasks if t.due_date == date.strftime("%Y-%m-%d")]
            
            day_name = date.strftime("%A")
            date_str = date.strftime("%d %B %Y")
            print(f"\n📌 {day_name.upper()}, {date_str}")
            
            if date_tasks:
                for task in date_tasks:
                    status = "✓" if task.completed else "○"
                    print(f"   {status} [{task.priority.value}] {task.title}")
            else:
                print("   (Tidak ada tugas)")
        
        print("\n" + "="*60 + "\n")

    def show_menu(self):
        """Menampilkan menu utama"""
        while True:
            print("\n" + "="*60)
            print("📋 APLIKASI TO-DO LIST")
            print("="*60)
            print("""
1. 📋 Tampilkan Semua Tugas
2. ➕ Tambah Tugas Baru
3. ✏️  Edit Tugas
4. 🗑️  Hapus Tugas
5. ✓ Tandai Tugas Selesai/Belum Selesai
6. 👁️  Lihat Detail Tugas
7. ➕ Tambah Sub-Tugas
8. ☑️  Tandai Sub-Tugas Selesai
9. 🔔 Atur Pengingat
10. 📅 Tampilkan Kalender
11. 💾 Simpan Data
12. 📂 Muat Data
0. ❌ Keluar
            """)
            print("="*60)
            
            choice = input("Pilih menu (0-12): ").strip()
            
            if choice == "1":
                self.list_tasks()
            elif choice == "2":
                self.add_task()
            elif choice == "3":
                self.edit_task()
            elif choice == "4":
                self.delete_task()
            elif choice == "5":
                self.toggle_task_complete()
            elif choice == "6":
                self.view_task_details()
            elif choice == "7":
                self.add_subtask()
            elif choice == "8":
                self.toggle_subtask()
            elif choice == "9":
                self.set_reminder()
            elif choice == "10":
                self.show_calendar()
            elif choice == "11":
                self.save_tasks()
            elif choice == "12":
                self.load_tasks()
            elif choice == "0":
                confirm = input("\nYakin ingin keluar? (y/n): ").strip().lower()
                if confirm == 'y':
                    self.save_tasks()
                    print("👋 Terima kasih telah menggunakan Aplikasi To-Do List!")
                    break
            else:
                print("❌ Pilihan tidak valid!")


def main():
    print("\n" + "="*60)
    print("🎉 Selamat datang di Aplikasi To-Do List!")
    print("="*60 + "\n")
    
    app = TodoListApp()
    app.show_menu()


if __name__ == "__main__":
    main()

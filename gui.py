import tkinter as tk
from tkinter import ttk, messagebox
import logic

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("ToDo List Manager")
        self.root.geometry("900x650")
        
        # --- Блок создания задачи (Сверху) ---
        frame_add = tk.LabelFrame(root, text="Creating new task", padx=10, pady=10)
        frame_add.pack(fill="x", padx=10, pady=5)

        # Поля ввода
        tk.Label(frame_add, text="Name:").grid(row=0, column=0, sticky="w")
        self.entry_name = tk.Entry(frame_add, width=25)
        self.entry_name.grid(row=0, column=1, padx=5, pady=2)

        tk.Label(frame_add, text="Description:").grid(row=0, column=2, sticky="w")
        self.entry_desc = tk.Entry(frame_add, width=30)
        self.entry_desc.grid(row=0, column=3, padx=5, pady=2)

        tk.Label(frame_add, text="Deadline:").grid(row=1, column=0, sticky="w")
        self.entry_deadline = tk.Entry(frame_add, width=25)
        self.entry_deadline.grid(row=1, column=1, padx=5, pady=2)

        tk.Label(frame_add, text="Priority:").grid(row=1, column=2, sticky="w")
        self.combo_priority = ttk.Combobox(frame_add, values=["High", "Medium", "Low"], width=27)
        self.combo_priority.grid(row=1, column=3, padx=5, pady=2)
        self.combo_priority.current(1) # По умолчанию Medium

        tk.Label(frame_add, text="Status:").grid(row=2, column=0, sticky="w")
        self.combo_status = ttk.Combobox(frame_add, values=["Not done", "In progress", "Done"], width=25)
        self.combo_status.grid(row=2, column=1, padx=5, pady=2)
        self.combo_status.current(0)

        # Кнопка добавить
        btn_add = tk.Button(frame_add, text="Add a new task", command=self.add_new_task, bg="lightgreen")
        btn_add.grid(row=2, column=2, columnspan=2, sticky="we", padx=5, pady=5)

        # --- Таблица задач (По центру) ---
        frame_list = tk.Frame(root)
        frame_list.pack(fill="both", expand=True, padx=10, pady=5)

        columns = ("name", "desc", "deadline", "priority", "status", "date")
        self.tree = ttk.Treeview(frame_list, columns=columns, show="headings", selectmode="browse")
        
        # Настройка заголовков
        self.tree.heading("name", text="Name")
        self.tree.heading("desc", text="Description")
        self.tree.heading("deadline", text="Deadline")
        self.tree.heading("priority", text="Priority")
        self.tree.heading("status", text="Status")
        self.tree.heading("date", text="Creation date")

        # Настройка ширины колонок
        self.tree.column("name", width=150)
        self.tree.column("desc", width=250)
        self.tree.column("deadline", width=100)
        self.tree.column("priority", width=80)
        self.tree.column("status", width=100)
        self.tree.column("date", width=120)

        # Скроллбар
        scrollbar = ttk.Scrollbar(frame_list, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # --- Кнопки управления (Снизу) ---
        frame_actions = tk.Frame(root)
        frame_actions.pack(fill="x", padx=10, pady=10)

        btn_delete = tk.Button(frame_actions, text="Delete selected", command=self.delete_selected, bg="#ff9999")
        btn_delete.pack(side="left", padx=5)

        btn_done = tk.Button(frame_actions, text="Mark as Done", command=lambda: self.change_status("Done"), bg="#99ccff")
        btn_done.pack(side="left", padx=5)

        btn_progress = tk.Button(frame_actions, text="In Progress", command=lambda: self.change_status("In progress"), bg="#ffff99")
        btn_progress.pack(side="left", padx=5)

        btn_not_done = tk.Button(frame_actions, text="Not Done", command=lambda: self.change_status("Not done"), bg="#ffcc99")
        btn_not_done.pack(side="left", padx=5)

        # Загружаем задачи при старте
        self.refresh_table()

    def refresh_table(self):
        """Очищает таблицу и загружает свежие данные из логики"""
        for row in self.tree.get_children():
            self.tree.delete(row)
            
        tasks = logic.load_task()
        for i, task in enumerate(tasks):
            # i - это индекс задачи (0, 1, 2...), используем его как ID строки (iid)
            self.tree.insert("", "end", iid=str(i), values=(
                task.name, task.description, task.deadline, 
                task.priority, task.status, task.date[:16]
            ))

    def get_selected_index(self):
        """Возвращает индекс выбранной задачи, если ничего не выбрано - None"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please, select a task in the list!")
            return None
        return int(selected[0])

    def add_new_task(self):
        """Сбор данных из полей и вызов логики"""
        name = self.entry_name.get()
        desc = self.entry_desc.get()
        deadline = self.entry_deadline.get()
        priority = self.combo_priority.get()
        status = self.combo_status.get()

        if not name:
            messagebox.showerror("Error", "field 'Name' can't be empty!")
            return

        # Вызываем логику
        logic.add_task(name, desc, deadline, priority, status)
        
        # Очищаем поля и обновляем таблицу
        self.entry_name.delete(0, tk.END)
        self.entry_desc.delete(0, tk.END)
        self.entry_deadline.delete(0, tk.END)
        self.refresh_table()

    def delete_selected(self):
        index = self.get_selected_index()
        if index is not None:
            if messagebox.askyesno("Confirming", "Are you sure to delete this task?"):
                logic.delete_task(index)
                self.refresh_table()

    def change_status(self, new_status):
        index = self.get_selected_index()
        if index is not None:
            logic.update_status(index, new_status)
            self.refresh_table()

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()
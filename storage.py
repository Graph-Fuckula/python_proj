import json
import os

file_name = os.path.expanduser("~/ToDoList.json") 


class Task: #Класс задачи

    def __init__(self, name, description, deadline, priority, status, date): #Метод с экземплярами объектов, init это конструктор
        self.name = name #self. это ссылка на создаваемый объект
        self.description = description
        self.deadline = deadline
        self.priority = priority
        self.status = status
        self.date = date

    def dict_convert(self): #Конвертирование в ключи
        return {
            "name": self.name,
            "description": self.description,
            "deadline": self.deadline,
            "priority": self.priority,
            "status": self.status,
            "date": self.date,
        }


def save_file(task_list):
    data = []
    for task in task_list:
        task_dict = task.dict_convert()
        data.append(task_dict)
    with open(file_name, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4, default=str)


def load_task():
    if not os.path.exists(file_name):
        return []
    with open(file_name, "r", encoding="utf-8") as file:
        try:
            data = json.load(file)
        except json.JSONDecodeError:
            return []

    task_list = []
    for item in data:
        task = Task(
            name=item["name"],
            description=item["description"],
            deadline=item["deadline"],
            priority=item["priority"],
            status=item["status"],
            date=item["date"]
        )
        task_list.append(task)

    return task_list

from storage import Task, save_file, load_task
from datetime import datetime

def add_task(name, description, deadline, priority, status):
    """Добавляет новую задачу в файл"""
    task_list = load_task() # Загружаем текущий список
    
    # Получаем текущую дату и время и переводим в красивую строку
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S") 

    # Создаем новую задачу и добавляем её в список
    new_task = Task(name, description, deadline, priority, status, date)
    task_list.append(new_task)

    save_file(task_list) # Сохраняем обновленный список

def get_all_tasks():
    """Возвращает список всех задач для отображения в таблице"""
    return load_task()

def delete_task(index):
    """Удаляет задачу по её индексу (номеру в списке)"""
    task_list = load_task()
    
    if 0 <= index < len(task_list):
        task_list.pop(index) # Удаляем задачу
        save_file(task_list) # Сохраняем
        return True
    return False

def update_status(index, new_status):
    """Обновляет статус задачи по индексу"""
    task_list = load_task()
    
    if 0 <= index < len(task_list):
        task_list[index].status = new_status # Меняем статус
        save_file(task_list) # Сохраняем
        return True
    return False
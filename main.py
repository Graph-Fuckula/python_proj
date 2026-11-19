import logic
from colors import Color

while True: #Бесконечный цикл для непрерывной работы программы

    print(f"\n{Color.BLUE}To Do List ^__^\n\nSelect number from 1 to 6:{Color.RESET}\n")
    print("Task list - 1\n")
    print("New task - 2\n")
    print("Remove task - 3\n")
    print("Mark task as done - 4\n")
    print("Mark task as in progress - 5\n")
    print("Mark task as not done - 6\n")
    print("Exit - 7\n")

    choice = int(input(f"{Color.BLUE}The number is: {Color.RESET}"))
    if choice == 1:
        logic.task_list() #Список задач
    if choice == 2:
        logic.add_task() #Добавить задачу
    if choice == 3:
        logic.task_del() #Удалить задачу
    if choice == 4:
        logic.task_done() #Отметить задачу как выполненая
    if choice == 5:
        logic.task_in_progress() #Отметить задачу как "В процессе"
    if choice == 6:
        logic.task_not_done() #Отметить задачу как "Не готово"
    if choice == 7:
        break #Остановка программы

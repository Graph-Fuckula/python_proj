import logic
from colors import Color

while True: #Бесконечный цикл для непрерывной работы программы

    print(f"\n{Color.BLUE}To Do List ^__^\n\nSelect number from 1 to 5:{Color.RESET}\n")
    print("Task list - 1\n")
    print("New task - 2\n")
    print("Remove task - 3\n")
    print("Mark task as done - 4\n")
    print("Exit - 5\n")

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
        break #Остановка программы

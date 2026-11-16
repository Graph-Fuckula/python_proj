import logic
print("To Do List ^__^\nSelect number from 1 to 2:")
print("New task - 1")
print("Task list - 2")
choice = int(input("The number:"))
if choice == 1:
    logic.add_task()
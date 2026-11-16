from storage import Task, save_file
def add_task(task_list, name, description, deadline, priority):
    new_task = Task(name, description, deadline, priority, "In progress.")
    task_list.append(new_task)
    save_file(task_list)
    print("The task has been recorded.")
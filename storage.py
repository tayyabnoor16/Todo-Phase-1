from todo import Task

tasks = []
task_id_counter = 1

def add_task(title):
    global task_id_counter
    task = Task(task_id_counter, title)
    tasks.append(task)
    task_id_counter += 1

def get_tasks():
    return tasks

def delete_task(task_id):
    global tasks
    tasks = [t for t in tasks if t.id != task_id]

def update_task(task_id, new_title):
    for task in tasks:
        if task.id == task_id:
            task.title = new_title

def toggle_complete(task_id):
    for task in tasks:
        if task.id == task_id:
            task.completed = not task.completed
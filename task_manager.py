from storage import load_tasks, save_tasks

def add_task(title, description=""):
    tasks = load_tasks()

    new_id = 1
    if tasks:
        new_id = tasks[-1]["id"] + 1

    new_task = {
        "id": new_id,   #unique number
        "title": title, #required
        "description": description,   # optional
        "status": "Pending"   #pending/completed
    }

    tasks.append(new_task)
    save_tasks(tasks)

def list_tasks(): # list of tasks
    return load_tasks()

def mark_task_complete(task_id): # mark complete task
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["status"] = "Completed"
            save_tasks(tasks)
            return True

    return False

def delete_task(task_id): # delete task
    tasks = load_tasks()
    updated_tasks = []

    found = False
    for task in tasks:
        if task["id"] != task_id:
            updated_tasks.append(task)
        else:
            found = True

    if found:
        save_tasks(updated_tasks)

    return found



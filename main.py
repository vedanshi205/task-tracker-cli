print("Main file started")

from task_manager import (
    add_task,
    list_tasks,
    mark_task_complete,
    delete_task
)


def show_menu():
    print("\n--- Task Tracker ---")
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Exit")


def display_tasks():
    tasks = list_tasks()

    if not tasks:
        print("\nNo tasks found.")
        return

    for task in tasks:
        print(f"ID: {task['id']}")
        print(f"Title: {task['title']}")
        if task["description"]:
            print(f"Description: {task['description']}")
        print(f"Status: {task['status']}")
        print("-" * 20)


def main():
    while True:
        show_menu()
        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            title = input("Enter task title: ")
            description = input("Enter task description (optional): ")
            add_task(title, description)
            print("Task added successfully.")

        elif choice == "2":
            display_tasks()

        elif choice == "3":
            task_id = int(input("Enter task ID to mark as completed: "))
            if mark_task_complete(task_id):
                print("Task marked as completed.")
            else:
                print("Task ID not found.")

        elif choice == "4":
            task_id = int(input("Enter task ID to delete: "))
            if delete_task(task_id):
                print("Task deleted successfully.")
            else:
                print("Task ID not found.")

        elif choice == "5":
            print("Exiting Task Tracker. Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()

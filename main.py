from storage import add_task, get_tasks, delete_task, update_task, toggle_complete
from utils import print_menu

def main():
    while True:
        print_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            title = input("Enter task title: ")
            add_task(title)
            print(" Task added!")

        elif choice == "2":
            tasks = get_tasks()
            if not tasks:
                print("No tasks yet.")
            for task in tasks:
                print(task)

        elif choice == "3":
            task_id = int(input("Task ID to update: "))
            new_title = input("New title: ")
            update_task(task_id, new_title)
            print(" Task updated!")

        elif choice == "4":
            task_id = int(input("Task ID to delete: "))
            delete_task(task_id)
            print(" Task deleted!")

        elif choice == "5":
            task_id = int(input("Task ID to toggle: "))
            toggle_complete(task_id)
            print(" Task status updated!")

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid option")

if __name__ == "__main__":
    main()
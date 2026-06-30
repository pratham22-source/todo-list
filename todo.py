from __future__ import annotations
import os


SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
TASKS_FILE = os.path.join(SCRIPT_DIR, "tasks.txt")


class Task:

    def __init__(self, title: str, completed: bool = False) -> None:
        self.title = title
        self.completed = completed

    def __str__(self) -> str:
        status = "[x]" if self.completed else "[ ]"
        return f"{status} {self.title}"


def load_tasks() -> list[Task]:
    """Loads tasks from the persistent storage text file."""
    tasks: list[Task] = []
    if not os.path.exists(TASKS_FILE):
        return tasks

    try:
        with open(TASKS_FILE, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                # Line format: C | Task Title or P | Task Title
                parts = line.split(" | ", 1)
                if len(parts) == 2:
                    status, title = parts
                    tasks.append(Task(title=title, completed=(status == "C")))
                else:
                    # Fallback for simple line-based items
                    tasks.append(Task(title=line))
    except Exception as e:
        print(f"Warning: Could not load tasks from file. Error: {e}")
    return tasks


def save_tasks(tasks: list[Task]) -> None:
    """Saves the list of tasks back to the persistent storage text file."""
    try:
        with open(TASKS_FILE, "w", encoding="utf-8") as file:
            for task in tasks:
                status = "C" if task.completed else "P"
                file.write(f"{status} | {task.title}\n")
    except Exception as e:
        print(f"Error: Could not save tasks to file. Details: {e}")


def display_menu() -> None:
    """Displays the action menu to the user."""
    print("\n" + "=" * 40)
    print("         TO-DO LIST MANAGER ")
    print("=" * 40)
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Mark Task as Complete")
    print("4. Remove Task")
    print("5. Exit")
    print("=" * 40)


def view_tasks(tasks: list[Task]) -> None:
    """Prints all the tasks currently in the list."""
    if not tasks:
        print("\nYour to-do list is empty! Enjoy your free time.")
        return

    print("\nYour Tasks:")
    print("-" * 40)
    for index, task in enumerate(tasks, 1):
        status_icon = "[x]" if task.completed else "[ ]"
        print(f"{index}. {status_icon} {task.title}")
    print("-" * 40)


def add_task(tasks: list[Task]) -> None:
    title = input("\nEnter the task description: ").strip()
    if not title:
        print("Error: Task description cannot be empty!")
        return

    tasks.append(Task(title))
    save_tasks(tasks)
    print(f"Success: Added '{title}' to your tasks.")


def mark_task_complete(tasks: list[Task]) -> None:
    """Prompts user to mark a specific task as complete."""
    view_tasks(tasks)
    if not tasks:
        return

    try:
        choice = input("\nEnter the task number to mark as complete (or 'q' to cancel): ").strip()
        if choice.lower() == 'q':
            return
        
        index = int(choice)
        if 1 <= index <= len(tasks):
            task = tasks[index - 1]
            if task.completed:
                print(f"Task '{task.title}' is already completed.")
            else:
                task.completed = True
                save_tasks(tasks)
                print(f"Success: Task '{task.title}' marked as complete!")
        else:
            print(f"Error: Please enter a number between 1 and {len(tasks)}.")
    except ValueError:
        print("Error: Invalid entry. Please enter a valid number.")


def remove_task(tasks: list[Task]) -> None:
    """Prompts user to remove a specific task from the list."""
    view_tasks(tasks)
    if not tasks:
        return

    try:
        choice = input("\nEnter the task number to remove (or 'q' to cancel): ").strip()
        if choice.lower() == 'q':
            return

        index = int(choice)
        if 1 <= index <= len(tasks):
            removed_task = tasks.pop(index - 1)
            save_tasks(tasks)
            print(f"Success: Removed task '{removed_task.title}'.")
        else:
            print(f"Error: Please enter a number between 1 and {len(tasks)}.")
    except ValueError:
        print("Error: Invalid entry. Please enter a valid number.")


def main() -> None:
    tasks = load_tasks()
    while True:
        display_menu()
        choice = input("Select an option (1-5): ").strip()
        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            mark_task_complete(tasks)
        elif choice == "4":
            remove_task(tasks)
        elif choice == "5":
            print("\nGoodbye! Stay productive!")
            break
        else:
            print("\nInvalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()

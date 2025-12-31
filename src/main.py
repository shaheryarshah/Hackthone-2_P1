"""
Todo CRUD Application - Console Interface
Phase I: In-memory task management via Python console
"""

import sys
import os

# Add parent directory to path to allow imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.todo_manager import TodoManager


def add_task_menu(todo_manager: TodoManager):
    """
    Menu option 1: Add a new task.

    Prompts user for title and description, then creates the task.
    """
    print()
    title = input("Enter task title: ")
    description = input("Enter task description (optional): ")

    success, message = todo_manager.add_task(title, description)

    if success:
        print(f"[SUCCESS] {message}")
    else:
        print(f"[ERROR] {message}")
    print()


def view_tasks_menu(todo_manager: TodoManager):
    """
    Menu option 2: View all tasks.

    Displays all tasks with ID, title, description, and status.
    """
    print()
    tasks = todo_manager.list_tasks()

    if not tasks:
        print("No tasks available. Add a task to get started!")
    else:
        print("=== All Tasks ===")
        for task in tasks:
            status = "Complete" if task.completed else "Incomplete"
            print(f"ID: {task.id}")
            print(f"Title: {task.title}")
            print(f"Description: {task.description}")
            print(f"Status: {status}")
            print()
        print(f"---")
        print(f"Total: {len(tasks)} task(s)")

    print()


def mark_complete_menu(todo_manager: TodoManager):
    """
    Menu option 5: Mark a task as complete.

    Prompts user for task ID and marks it complete.
    """
    print()
    try:
        task_id = int(input("Enter task ID to mark complete: "))
        success, message = todo_manager.mark_complete(task_id)

        if success:
            print(f"[SUCCESS] {message}")
        else:
            print(f"[ERROR] {message}")
    except ValueError:
        print("[ERROR] Please enter a valid task ID number")

    print()


def update_task_menu(todo_manager: TodoManager):
    """
    Menu option 3: Update a task.

    Prompts user for task ID and new title/description (blank to keep current).
    """
    print()
    try:
        task_id = int(input("Enter task ID to update: "))
        new_title = input("Enter new title (leave blank to keep current): ")
        new_description = input("Enter new description (leave blank to keep current): ")

        # Convert empty strings to None
        new_title = new_title if new_title else None
        new_description = new_description if new_description else None

        success, message = todo_manager.update_task(task_id, new_title, new_description)

        if success:
            print(f"[SUCCESS] {message}")
        else:
            print(f"[ERROR] {message}")
    except ValueError:
        print("[ERROR] Please enter a valid task ID number")

    print()


def delete_task_menu(todo_manager: TodoManager):
    """
    Menu option 4: Delete a task.

    Prompts user for task ID and deletes it.
    """
    print()
    try:
        task_id = int(input("Enter task ID to delete: "))
        success, message = todo_manager.delete_task(task_id)

        if success:
            print(f"[SUCCESS] {message}")
        else:
            print(f"[ERROR] {message}")
    except ValueError:
        print("[ERROR] Please enter a valid task ID number")

    print()


def display_menu():
    """Display the main menu options."""
    print("=== Todo App ===")
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete")
    print("6. Exit")
    print()


def main():
    """Main entry point for the Todo CRUD application."""
    # Initialize TodoManager
    todo_manager = TodoManager()

    # Main menu loop
    while True:
        display_menu()

        try:
            choice = input("Enter choice (1-6): ")

            # Convert to integer
            choice_num = int(choice)

            if choice_num == 1:
                add_task_menu(todo_manager)
            elif choice_num == 2:
                view_tasks_menu(todo_manager)
            elif choice_num == 3:
                update_task_menu(todo_manager)
            elif choice_num == 4:
                delete_task_menu(todo_manager)
            elif choice_num == 5:
                mark_complete_menu(todo_manager)
            elif choice_num == 6:
                print("\nGoodbye!")
                break
            else:
                print("\n[ERROR] Invalid choice. Please enter 1-6.\n")

        except ValueError:
            print("\n[ERROR] Invalid input. Please enter a number.\n")


if __name__ == "__main__":
    main()

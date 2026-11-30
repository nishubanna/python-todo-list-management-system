"""
main.py
Command-Line Interface (CLI) entry point for the Python-Based To-Do List Management System.
Team Leader: Nishant Singh (Enrollment: S26CSEU2010, GitHub: nishubanna)
Team Members: Ayush (ayushpandey157668), Abhigyan Singh (abhigyaans99-afk)
"""

import os
from typing import List, Dict, Any
from src.task_manager import TaskManager
from src.validation import validate_task_id, is_task_overdue
from src.statistics import calculate_statistics
from src.storage import create_backup, export_tasks_to_csv


def print_banner() -> None:
    """Display the application title header."""
    print("=" * 72)
    print("       PYTHON-BASED TO-DO LIST MANAGEMENT SYSTEM (B.Tech CSE)       ")
    print("=" * 72)


def print_menu() -> None:
    """Display main interactive menu options."""
    print("\n--- MAIN MENU ---")
    print("1.  Add a New Task")
    print("2.  View All Tasks")
    print("3.  View Pending Tasks")
    print("4.  View Completed Tasks")
    print("5.  View Overdue Tasks")
    print("6.  Edit an Existing Task")
    print("7.  Mark Task as Completed")
    print("8.  Delete a Task")
    print("9.  Search Tasks by Keyword")
    print("10. Filter Tasks (Status / Priority / Category)")
    print("11. Sort Tasks (Priority / Due Date)")
    print("12. View Task Statistics & Completion Rate")
    print("13. Create Data Backup / Export to CSV")
    print("0.  Exit Application")
    print("-" * 72)


def display_tasks(tasks: List[Dict[str, Any]], heading: str = "TASK LIST") -> None:
    """Render a formatted table of tasks in the console."""
    print(f"\n=== {heading} ({len(tasks)} task(s)) ===")
    if not tasks:
        print("No matching tasks found.")
        return

    header = f"{'ID':<4} | {'Title':<24} | {'Category':<10} | {'Priority':<8} | {'Due Date':<10} | {'Status':<11}"
    print("-" * len(header))
    print(header)
    print("-" * len(header))
    for task in tasks:
        overdue_flag = " [OVERDUE]" if is_task_overdue(task.get("due_date", ""), task.get("status", "")) else ""
        title_disp = (task["title"][:21] + "...") if len(task["title"]) > 24 else task["title"]
        due_disp = task["due_date"] if task["due_date"] else "None"
        status_disp = f"{task['status']}{overdue_flag}"
        print(
            f"{task['id']:<4} | {title_disp:<24} | {task['category']:<10} | "
            f"{task['priority']:<8} | {due_disp:<10} | {status_disp:<11}"
        )
        if task.get("description"):
            print(f"     Description: {task['description']}")
    print("-" * len(header))


def handle_add_task(manager: TaskManager) -> None:
    print("\n[Add New Task]")
    title = input("Enter task title: ")
    description = input("Enter description (optional): ")
    category = input("Enter category [Academic/Personal/Work/Coding/General] (default: General): ")
    priority = input("Enter priority [Low/Medium/High] (default: Medium): ")
    due_date = input("Enter due date [YYYY-MM-DD] (optional): ")
    task = manager.add_task(title, description, category, priority, due_date)
    print(f"Success: Task '{task['title']}' added with ID #{task['id']}.")


def handle_edit_task(manager: TaskManager) -> None:
    print("\n[Edit Task]")
    task_id = validate_task_id(input("Enter Task ID to edit: "))
    existing = manager.get_task_by_id(task_id)
    if not existing:
        print(f"Error: Task ID #{task_id} not found.")
        return
    print(f"Editing '{existing['title']}' (Leave blank to keep current value)")
    new_title = input(f"New title [{existing['title']}]: ")
    new_desc = input(f"New description [{existing['description']}]: ")
    new_cat = input(f"New category [{existing['category']}]: ")
    new_prio = input(f"New priority [{existing['priority']}]: ")
    new_due = input(f"New due date YYYY-MM-DD [{existing['due_date'] or 'None'}]: ")

    updated = manager.edit_task(
        task_id=task_id,
        title=new_title if new_title.strip() else None,
        description=new_desc if new_desc.strip() else None,
        category=new_cat if new_cat.strip() else None,
        priority=new_prio if new_prio.strip() else None,
        due_date=new_due if new_due.strip() else None,
    )
    print(f"Success: Task #{updated['id']} updated.")


def handle_complete_task(manager: TaskManager) -> None:
    print("\n[Mark Task as Completed]")
    task_id = validate_task_id(input("Enter Task ID to mark completed: "))
    task = manager.mark_completed(task_id)
    print(f"Success: Task #{task['id']} ('{task['title']}') marked as Completed.")


def handle_delete_task(manager: TaskManager) -> None:
    print("\n[Delete Task]")
    task_id = validate_task_id(input("Enter Task ID to delete: "))
    confirm = input(f"Are you sure you want to delete Task #{task_id}? (y/n): ").strip().lower()
    if confirm != "y":
        print("Deletion cancelled.")
        return
    deleted = manager.delete_task(task_id)
    print(f"Success: Task #{deleted['id']} ('{deleted['title']}') deleted.")


def handle_search_tasks(manager: TaskManager) -> None:
    print("\n[Search Tasks]")
    keyword = input("Enter keyword to search: ")
    results = manager.search_tasks(keyword)
    display_tasks(results, heading=f"SEARCH RESULTS FOR '{keyword}'")


def handle_filter_tasks(manager: TaskManager) -> None:
    print("\n[Filter Tasks] (Press Enter to skip any filter)")
    status = input("Filter by status [Pending/Completed]: ").strip() or None
    priority = input("Filter by priority [Low/Medium/High]: ").strip() or None
    category = input("Filter by category: ").strip() or None
    results = manager.filter_tasks(status=status, priority=priority, category=category)
    display_tasks(results, heading="FILTERED TASKS")


def handle_sort_tasks(manager: TaskManager) -> None:
    print("\n[Sort Tasks]")
    criterion = input("Sort by [priority / due_date / id]: ").strip().lower()
    results = manager.sort_tasks(by=criterion)
    display_tasks(results, heading=f"TASKS SORTED BY {criterion.upper()}")


def handle_statistics(manager: TaskManager) -> None:
    stats = calculate_statistics(manager.get_all_tasks())
    print("\n=== TASK ANALYTICS & STATISTICS ===")
    print(f"Total Tasks          : {stats['total_tasks']}")
    print(f"Completed Tasks      : {stats['completed_tasks']}")
    print(f"Pending Tasks        : {stats['pending_tasks']}")
    print(f"Overdue Tasks        : {stats['overdue_tasks']}")
    print(f"Completion Rate      : {stats['completion_percentage']}%")
    print("Priority Breakdown   :", stats["priority_breakdown"])
    print("Category Breakdown   :", stats["category_breakdown"])


def handle_backup_export(manager: TaskManager) -> None:
    print("\n[Backup & Export]")
    print("1. Create JSON Backup")
    print("2. Export Tasks to CSV")
    choice = input("Select option (1 or 2): ").strip()
    if choice == "1":
        path = create_backup(manager.storage_path)
        print(f"Success: Backup saved at '{path}'.")
    elif choice == "2":
        export_path = os.path.join("data", "tasks_export.csv")
        path = export_tasks_to_csv(manager.get_all_tasks(), export_path)
        print(f"Success: Tasks exported to '{path}'.")
    else:
        print("Invalid option selected.")


def run_cli(storage_path: str = os.path.join("data", "tasks.json")) -> None:
    """Main interactive loop."""
    print_banner()
    try:
        manager = TaskManager(storage_path=storage_path)
    except Exception as exc:
        print(f"Critical Storage Error: {exc}")
        return

    while True:
        print_menu()
        choice = input("Enter your choice (0-13): ").strip()
        try:
            if choice == "1":
                handle_add_task(manager)
            elif choice == "2":
                display_tasks(manager.get_all_tasks(), "ALL TASKS")
            elif choice == "3":
                display_tasks(manager.get_pending_tasks(), "PENDING TASKS")
            elif choice == "4":
                display_tasks(manager.get_completed_tasks(), "COMPLETED TASKS")
            elif choice == "5":
                display_tasks(manager.get_overdue_tasks(), "OVERDUE TASKS")
            elif choice == "6":
                handle_edit_task(manager)
            elif choice == "7":
                handle_complete_task(manager)
            elif choice == "8":
                handle_delete_task(manager)
            elif choice == "9":
                handle_search_tasks(manager)
            elif choice == "10":
                handle_filter_tasks(manager)
            elif choice == "11":
                handle_sort_tasks(manager)
            elif choice == "12":
                handle_statistics(manager)
            elif choice == "13":
                handle_backup_export(manager)
            elif choice == "0":
                print("Exiting To-Do List Management System. Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number between 0 and 13.")
        except (ValueError, KeyError, IOError, FileNotFoundError) as err:
            print(f"Operation Error: {err}")
        except KeyboardInterrupt:
            print("\nSession interrupted. Exiting safely.")
            break


if __name__ == "__main__":
    run_cli()

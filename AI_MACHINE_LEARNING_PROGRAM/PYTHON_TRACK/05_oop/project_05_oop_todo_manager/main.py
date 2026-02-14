"""
===========================================================
🚀 PROJECT 5: OOP TODO MANAGER
===========================================================
Week 5 | Final Project
A command-line todo manager built with OOP principles.

Concepts: Classes, properties, dunder methods, composition,
          encapsulation, factory methods, persistence (JSON)
===========================================================
"""

from datetime import datetime, timedelta
from task import Task, Priority
from task_manager import TaskManager


def print_menu():
    """Display the main menu."""
    print("""
╔══════════════════════════════════════╗
║         📋  TODO MANAGER  📋         ║
╠══════════════════════════════════════╣
║  1. Add task                         ║
║  2. View all tasks                   ║
║  3. View by category                 ║
║  4. View by priority                 ║
║  5. Complete a task                  ║
║  6. Remove a task                    ║
║  7. Search tasks                     ║
║  8. Edit a task                      ║
║  9. View statistics                  ║
║ 10. Save tasks                       ║
║ 11. Load tasks                       ║
║  0. Exit                             ║
╚══════════════════════════════════════╝""")


def get_priority():
    """Prompt user for priority level."""
    print("  Priority: 1=Low, 2=Medium, 3=High, 4=Urgent")
    while True:
        try:
            p = int(input("  Enter priority (1-4) [2]: ").strip() or "2")
            if Priority.is_valid(p):
                return p
            print("  ❌ Must be 1-4")
        except ValueError:
            print("  ❌ Enter a number")


def get_due_date():
    """Prompt user for optional due date."""
    date_str = input("  Due date (YYYY-MM-DD) or press Enter to skip: ").strip()
    if not date_str:
        return None
    try:
        return datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        print("  ⚠️  Invalid date format, skipping due date")
        return None


def add_task(manager):
    """Add a new task interactively."""
    print("\n── Add New Task ──")
    title = input("  Title: ").strip()
    if not title:
        print("  ❌ Title cannot be empty")
        return

    category = input("  Category [General]: ").strip() or "General"
    priority = get_priority()
    due_date = get_due_date()

    task = manager.add_task(title, priority, category, due_date)
    print(f"\n  ✅ Added: {task}")


def view_all(manager):
    """View all tasks with sorting options."""
    print("\n  Sort by: 1=Priority, 2=Created, 3=Due date, 4=Category")
    choice = input("  Sort [1]: ").strip() or "1"
    sort_map = {"1": "priority", "2": "created", "3": "due_date", "4": "category"}
    sort_by = sort_map.get(choice, "priority")
    manager.display(manager.sorted_tasks(by=sort_by), f"All Tasks (sorted by {sort_by})")


def view_by_category(manager):
    """View tasks filtered by category."""
    cats = manager.categories
    if not cats:
        print("  No categories yet")
        return

    print(f"\n  Available categories: {', '.join(cats)}")
    cat = input("  Enter category: ").strip()
    tasks = manager.filter_by_category(cat)
    manager.display(tasks, f"Category: {cat}")


def view_by_priority(manager):
    """View tasks filtered by priority."""
    p = get_priority()
    tasks = manager.filter_by_priority(p)
    manager.display(tasks, f"Priority: {Priority.label(p)}")


def complete_task(manager):
    """Mark a task as complete."""
    manager.display(manager.pending_tasks, "Pending Tasks")
    try:
        task_id = int(input("  Enter task ID to complete: "))
        if manager.complete_task(task_id):
            print(f"  ✅ Task {task_id} completed!")
        else:
            print(f"  ❌ Task {task_id} not found")
    except ValueError:
        print("  ❌ Invalid ID")


def remove_task(manager):
    """Remove a task."""
    manager.display()
    try:
        task_id = int(input("  Enter task ID to remove: "))
        if manager.remove_task(task_id):
            print(f"  🗑️  Task {task_id} removed")
        else:
            print(f"  ❌ Task {task_id} not found")
    except ValueError:
        print("  ❌ Invalid ID")


def search_tasks(manager):
    """Search tasks by keyword."""
    keyword = input("  Search keyword: ").strip()
    if not keyword:
        return
    results = manager.search(keyword)
    manager.display(results, f"Search: '{keyword}'")


def edit_task(manager):
    """Edit an existing task."""
    manager.display()
    try:
        task_id = int(input("  Enter task ID to edit: "))
    except ValueError:
        print("  ❌ Invalid ID")
        return

    task = manager.get_task(task_id)
    if not task:
        print(f"  ❌ Task {task_id} not found")
        return

    print(f"\n  Current: {task}")
    print("  (press Enter to keep current value)")

    new_title = input(f"  Title [{task.title}]: ").strip()
    if new_title:
        task.title = new_title

    new_cat = input(f"  Category [{task.category}]: ").strip()
    if new_cat:
        task.category = new_cat

    change_priority = input("  Change priority? (y/n) [n]: ").strip().lower()
    if change_priority == "y":
        task.priority = get_priority()

    change_due = input("  Change due date? (y/n) [n]: ").strip().lower()
    if change_due == "y":
        task.due_date = get_due_date()

    print(f"  ✅ Updated: {task}")


def load_sample_data(manager):
    """Load sample tasks for demonstration."""
    tomorrow = datetime.now() + timedelta(days=1)
    yesterday = datetime.now() - timedelta(days=1)
    next_week = datetime.now() + timedelta(days=7)

    samples = [
        ("Buy groceries", Priority.HIGH, "Shopping", tomorrow),
        ("Finish Python project", Priority.URGENT, "Study", yesterday),
        ("Read Chapter 5", Priority.MEDIUM, "Study", next_week),
        ("Call dentist", Priority.LOW, "Health", None),
        ("Review pull request", Priority.HIGH, "Work", tomorrow),
        ("Clean the house", Priority.MEDIUM, "Home", None),
        ("Prepare presentation", Priority.URGENT, "Work", tomorrow),
        ("Exercise — 30 min run", Priority.MEDIUM, "Health", None),
    ]

    for title, priority, category, due in samples:
        manager.add_task(title, priority, category, due)

    # Complete a couple
    manager.complete_task(4)
    manager.complete_task(8)

    print(f"  📦 Loaded {len(samples)} sample tasks")


def main():
    """Main application loop."""
    print("\n🚀 Welcome to the OOP Todo Manager!")
    manager = TaskManager("My Todo List")

    load_sample = input("  Load sample data? (y/n) [y]: ").strip().lower()
    if load_sample != "n":
        load_sample_data(manager)

    actions = {
        "1": lambda: add_task(manager),
        "2": lambda: view_all(manager),
        "3": lambda: view_by_category(manager),
        "4": lambda: view_by_priority(manager),
        "5": lambda: complete_task(manager),
        "6": lambda: remove_task(manager),
        "7": lambda: search_tasks(manager),
        "8": lambda: edit_task(manager),
        "9": lambda: manager.display_stats(),
        "10": lambda: manager.save(),
        "11": lambda: None,  # Handled separately
        "0": None,
    }

    while True:
        print_menu()
        choice = input("  Choose an option: ").strip()

        if choice == "0":
            save = input("  Save before exit? (y/n) [n]: ").strip().lower()
            if save == "y":
                manager.save()
            print("\n  👋 Goodbye!\n")
            break
        elif choice == "11":
            manager = TaskManager.load()
        elif choice in actions:
            actions[choice]()
        else:
            print("  ❌ Invalid option, try again")


if __name__ == "__main__":
    main()

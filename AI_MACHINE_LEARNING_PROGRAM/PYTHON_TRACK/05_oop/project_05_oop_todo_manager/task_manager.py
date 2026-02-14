"""
task_manager.py — TaskManager class for the Todo Manager

Concepts used:
  - Composition (has-a list of Tasks)
  - Encapsulation, properties
  - Sorting, filtering, searching
  - Statistics and reporting
  - JSON persistence (save/load)
"""

import json
import os
from datetime import datetime
from task import Task, Priority


class TaskManager:
    """
    Manages a collection of Task objects.

    Features:
        - Add, remove, complete, and reopen tasks
        - Filter by category, priority, status
        - Search by keyword
        - Statistics and progress tracking
        - Save/load to JSON file
    """

    def __init__(self, name="My Tasks"):
        self._name = name
        self._tasks = []

    # ── Properties ──────────────────────────────────────

    @property
    def name(self):
        return self._name

    @property
    def all_tasks(self):
        """Return copy of all tasks."""
        return list(self._tasks)

    @property
    def pending_tasks(self):
        """Tasks not yet completed."""
        return [t for t in self._tasks if not t.done]

    @property
    def completed_tasks(self):
        """Tasks that are done."""
        return [t for t in self._tasks if t.done]

    @property
    def overdue_tasks(self):
        """Tasks past their due date."""
        return [t for t in self._tasks if t.is_overdue]

    @property
    def categories(self):
        """Unique categories in use."""
        return sorted(set(t.category for t in self._tasks))

    @property
    def total(self):
        return len(self._tasks)

    @property
    def progress(self):
        """Completion percentage."""
        if not self._tasks:
            return 0.0
        return len(self.completed_tasks) / len(self._tasks) * 100

    # ── Core Operations ─────────────────────────────────

    def add_task(self, title, priority=Priority.MEDIUM, category="General", due_date=None):
        """Create and add a new task. Returns the task."""
        task = Task(title, priority, category, due_date)
        self._tasks.append(task)
        return task

    def remove_task(self, task_id):
        """Remove task by ID. Returns True if found."""
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                self._tasks.pop(i)
                return True
        return False

    def get_task(self, task_id):
        """Get task by ID. Returns None if not found."""
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def complete_task(self, task_id):
        """Mark a task as done. Returns True if found."""
        task = self.get_task(task_id)
        if task:
            task.complete()
            return True
        return False

    def reopen_task(self, task_id):
        """Reopen a completed task."""
        task = self.get_task(task_id)
        if task:
            task.reopen()
            return True
        return False

    # ── Filtering & Sorting ─────────────────────────────

    def filter_by_category(self, category):
        """Return tasks in a specific category."""
        return [t for t in self._tasks if t.category.lower() == category.lower()]

    def filter_by_priority(self, priority):
        """Return tasks with a specific priority level."""
        return [t for t in self._tasks if t.priority == priority]

    def search(self, keyword):
        """Search tasks by keyword in title."""
        keyword = keyword.lower()
        return [t for t in self._tasks if keyword in t.title.lower()]

    def sorted_tasks(self, by="priority"):
        """
        Return sorted tasks.
        by: 'priority', 'created', 'due_date', 'category'
        """
        if by == "priority":
            return sorted(self._tasks)
        elif by == "created":
            return sorted(self._tasks, key=lambda t: t.created_at)
        elif by == "due_date":
            no_due = [t for t in self._tasks if t.due_date is None]
            with_due = sorted(
                [t for t in self._tasks if t.due_date is not None],
                key=lambda t: t.due_date
            )
            return with_due + no_due
        elif by == "category":
            return sorted(self._tasks, key=lambda t: t.category.lower())
        else:
            return list(self._tasks)

    # ── Statistics ──────────────────────────────────────

    def statistics(self):
        """Return a statistics dictionary."""
        stats = {
            "total": self.total,
            "completed": len(self.completed_tasks),
            "pending": len(self.pending_tasks),
            "overdue": len(self.overdue_tasks),
            "progress": f"{self.progress:.1f}%",
            "categories": {},
            "priority_breakdown": {},
        }

        for cat in self.categories:
            cat_tasks = self.filter_by_category(cat)
            stats["categories"][cat] = {
                "total": len(cat_tasks),
                "done": sum(1 for t in cat_tasks if t.done),
            }

        for level in [Priority.LOW, Priority.MEDIUM, Priority.HIGH, Priority.URGENT]:
            tasks = self.filter_by_priority(level)
            stats["priority_breakdown"][Priority.label(level)] = len(tasks)

        return stats

    # ── Display ─────────────────────────────────────────

    def display(self, tasks=None, title=None):
        """Pretty-print a list of tasks."""
        tasks = tasks if tasks is not None else self._tasks
        title = title or self._name

        print(f"\n{'─' * 50}")
        print(f"  📋 {title}  ({len(tasks)} tasks)")
        print(f"{'─' * 50}")

        if not tasks:
            print("  (no tasks)")
        else:
            for task in tasks:
                print(f"  {task.id:3d}. {task}")

        print(f"{'─' * 50}")

    def display_stats(self):
        """Print formatted statistics."""
        stats = self.statistics()
        print(f"\n{'═' * 50}")
        print(f"  📊 Statistics — {self._name}")
        print(f"{'═' * 50}")
        print(f"  Total:     {stats['total']}")
        print(f"  Completed: {stats['completed']}")
        print(f"  Pending:   {stats['pending']}")
        print(f"  Overdue:   {stats['overdue']}")
        print(f"  Progress:  {stats['progress']}")

        print(f"\n  📁 By Category:")
        for cat, data in stats["categories"].items():
            print(f"     {cat}: {data['done']}/{data['total']} done")

        print(f"\n  🎯 By Priority:")
        for label, count in stats["priority_breakdown"].items():
            print(f"     {label}: {count}")

        print(f"{'═' * 50}")

    # ── Persistence ─────────────────────────────────────

    def save(self, filepath="tasks.json"):
        """Save all tasks to a JSON file."""
        data = {
            "name": self._name,
            "tasks": [t.to_dict() for t in self._tasks],
        }
        with open(filepath, "w") as f:
            json.dump(data, f, indent=2)
        print(f"💾 Saved {len(self._tasks)} tasks to {filepath}")

    @classmethod
    def load(cls, filepath="tasks.json"):
        """Load tasks from a JSON file."""
        if not os.path.exists(filepath):
            print(f"⚠️  File not found: {filepath}")
            return cls()

        with open(filepath, "r") as f:
            data = json.load(f)

        manager = cls(name=data.get("name", "Loaded Tasks"))
        for task_data in data.get("tasks", []):
            task = Task.from_dict(task_data)
            manager._tasks.append(task)

        print(f"📂 Loaded {len(manager._tasks)} tasks from {filepath}")
        return manager

    # ── Dunder Methods ──────────────────────────────────

    def __len__(self):
        return len(self._tasks)

    def __contains__(self, task):
        return task in self._tasks

    def __iter__(self):
        return iter(self._tasks)

    def __repr__(self):
        return f"TaskManager('{self._name}', tasks={len(self._tasks)})"

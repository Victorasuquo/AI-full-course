"""
task.py — Task and Category classes for the Todo Manager

Concepts used:
  - Classes, __init__, properties, dunder methods
  - Encapsulation, validation
  - Enum-like priority system
  - @classmethod factory methods
"""

from datetime import datetime, timedelta


class Priority:
    """Priority levels for tasks."""
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    URGENT = 4

    _labels = {1: "Low", 2: "Medium", 3: "High", 4: "Urgent"}
    _symbols = {1: "⬜", 2: "🟦", 3: "🟧", 4: "🟥"}

    @classmethod
    def label(cls, level):
        return cls._labels.get(level, "Unknown")

    @classmethod
    def symbol(cls, level):
        return cls._symbols.get(level, "❓")

    @classmethod
    def is_valid(cls, level):
        return level in cls._labels


class Task:
    """
    A single todo task with title, priority, due date, and status tracking.

    Attributes:
        title (str): Task description
        priority (int): 1-4 (Low to Urgent)
        category (str): Grouping label
        done (bool): Completion status
        created_at (datetime): When the task was created
        completed_at (datetime | None): When the task was completed
        due_date (datetime | None): Optional deadline
    """

    _id_counter = 0

    def __init__(self, title, priority=Priority.MEDIUM, category="General", due_date=None):
        Task._id_counter += 1
        self._id = Task._id_counter
        self.title = title           # Uses setter for validation
        self.priority = priority      # Uses setter for validation
        self._category = category
        self._done = False
        self._created_at = datetime.now()
        self._completed_at = None
        self._due_date = due_date

    # ── Properties ──────────────────────────────────────

    @property
    def id(self):
        return self._id

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not value or not value.strip():
            raise ValueError("Title cannot be empty")
        self._title = value.strip()

    @property
    def priority(self):
        return self._priority

    @priority.setter
    def priority(self, value):
        if not Priority.is_valid(value):
            raise ValueError(f"Priority must be 1-4, got {value}")
        self._priority = value

    @property
    def category(self):
        return self._category

    @category.setter
    def category(self, value):
        self._category = value.strip() if value else "General"

    @property
    def done(self):
        return self._done

    @property
    def created_at(self):
        return self._created_at

    @property
    def completed_at(self):
        return self._completed_at

    @property
    def due_date(self):
        return self._due_date

    @due_date.setter
    def due_date(self, value):
        if value is not None and not isinstance(value, datetime):
            raise TypeError("due_date must be a datetime or None")
        self._due_date = value

    @property
    def is_overdue(self):
        """Check if task is past its due date and not completed."""
        if self._done or self._due_date is None:
            return False
        return datetime.now() > self._due_date

    @property
    def priority_label(self):
        return Priority.label(self._priority)

    @property
    def priority_symbol(self):
        return Priority.symbol(self._priority)

    # ── Methods ─────────────────────────────────────────

    def complete(self):
        """Mark task as done."""
        self._done = True
        self._completed_at = datetime.now()

    def reopen(self):
        """Reopen a completed task."""
        self._done = False
        self._completed_at = None

    def to_dict(self):
        """Serialize task to dictionary."""
        return {
            "id": self._id,
            "title": self._title,
            "priority": self._priority,
            "category": self._category,
            "done": self._done,
            "created_at": self._created_at.isoformat(),
            "completed_at": self._completed_at.isoformat() if self._completed_at else None,
            "due_date": self._due_date.isoformat() if self._due_date else None,
        }

    @classmethod
    def from_dict(cls, data):
        """Create Task from dictionary."""
        task = cls(
            title=data["title"],
            priority=data.get("priority", Priority.MEDIUM),
            category=data.get("category", "General"),
        )
        task._id = data.get("id", task._id)
        task._done = data.get("done", False)
        if data.get("created_at"):
            task._created_at = datetime.fromisoformat(data["created_at"])
        if data.get("completed_at"):
            task._completed_at = datetime.fromisoformat(data["completed_at"])
        if data.get("due_date"):
            task._due_date = datetime.fromisoformat(data["due_date"])
        return task

    @classmethod
    def reset_counter(cls):
        """Reset ID counter (useful for testing)."""
        cls._id_counter = 0

    # ── Dunder Methods ──────────────────────────────────

    def __str__(self):
        status = "✅" if self._done else "⬜"
        overdue = " ⚠️ OVERDUE" if self.is_overdue else ""
        due = f" (due: {self._due_date.strftime('%Y-%m-%d')})" if self._due_date else ""
        return f"{status} [{self.priority_symbol}] {self._title}{due}{overdue}"

    def __repr__(self):
        return (f"Task('{self._title}', priority={self._priority}, "
                f"category='{self._category}', done={self._done})")

    def __eq__(self, other):
        if not isinstance(other, Task):
            return NotImplemented
        return self._id == other._id

    def __lt__(self, other):
        """Sort by priority (higher first), then by creation time."""
        if not isinstance(other, Task):
            return NotImplemented
        if self._priority != other._priority:
            return self._priority > other._priority  # Higher priority first
        return self._created_at < other._created_at

    def __hash__(self):
        return hash(self._id)

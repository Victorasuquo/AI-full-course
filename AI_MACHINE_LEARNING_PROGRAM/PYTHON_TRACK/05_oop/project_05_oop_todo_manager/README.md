# 🚀 Project 05 — OOP Todo Manager

## 📋 Overview
Build a command-line todo manager that demonstrates all Week 5 OOP concepts:
classes, dunder methods, properties, encapsulation, composition, and persistence.

## 🏗️ File Structure
```
project_05_oop_todo_manager/
├── main.py            ← Entry point & interactive menu
├── task.py            ← Task and Priority classes
├── task_manager.py    ← TaskManager (composition pattern)
└── README.md          ← This file
```

## ▶️ How to Run
```bash
cd project_05_oop_todo_manager
python main.py
```

## ✨ Features

### Core Features
- **Add tasks** with title, priority (1-4), category, and optional due date
- **View tasks** — all, by category, by priority
- **Complete / Reopen** tasks
- **Remove** tasks
- **Search** tasks by keyword
- **Edit** existing tasks (title, category, priority, due date)

### OOP Concepts Demonstrated
| Concept | Where |
|---------|-------|
| Classes & `__init__` | `Task`, `Priority`, `TaskManager` |
| Properties & validation | `Task.title`, `Task.priority`, `Task.due_date` |
| Encapsulation | Private attributes with `_`, controlled access |
| Dunder methods | `__str__`, `__repr__`, `__eq__`, `__lt__`, `__hash__`, `__len__`, `__contains__`, `__iter__` |
| `@classmethod` | `Task.from_dict()`, `TaskManager.load()` |
| `@staticmethod` | `Priority.is_valid()` |
| Composition | `TaskManager` has-a list of `Task` objects |
| Computed properties | `Task.is_overdue`, `TaskManager.progress` |
| JSON persistence | `save()` / `load()` methods |

### Sorting Options
- By priority (urgent first)
- By creation date
- By due date
- By category

### Statistics
- Total / completed / pending / overdue counts
- Completion percentage
- Breakdown by category and priority

## 📊 Grading Rubric

| Criteria | Points |
|----------|--------|
| `Task` class with proper `__init__`, properties, validation | 15 |
| Dunder methods (`__str__`, `__repr__`, `__eq__`, `__lt__`) | 10 |
| `Priority` class with class/static methods | 10 |
| `TaskManager` with composition pattern | 15 |
| Filtering & sorting (category, priority, due date) | 10 |
| Search functionality | 5 |
| Statistics & progress tracking | 10 |
| JSON save/load persistence | 10 |
| Interactive menu & user experience | 10 |
| Code quality (docstrings, naming, structure) | 5 |
| **Total** | **100** |

## 🎯 Stretch Goals
- [ ] Add subtasks (nested tasks)
- [ ] Color output using ANSI codes
- [ ] Export to CSV or Markdown
- [ ] Undo/redo last action (command pattern)
- [ ] Recurring tasks (daily, weekly)
- [ ] Tags system (multiple tags per task)

## 💡 Tips
- Start by studying `task.py` — understand how `Priority` and `Task` work
- Then study `task_manager.py` — see how it composes `Task` objects
- Finally trace through `main.py` to see the interactive loop
- Try adding your own features to practice OOP!

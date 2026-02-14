# 🎓 Project 4: Student Gradebook System

## 📋 Overview
A modular gradebook application demonstrating advanced Python features: closures, decorators, comprehensions, dict/set operations, and module design.

## 🚀 How to Run
```bash
cd project_04_student_gradebook
python main.py
```

## 🎯 Features
- **Add Students & Grades**: Track multiple subjects per student
- **Student Reports**: Detailed per-student grade reports with letter grades
- **Class Statistics**: Average, highest/lowest performers
- **Honor Roll**: Filter students above a GPA threshold
- **Grade Distribution**: Visual histogram of letter grades
- **Search**: Find students by partial name match
- **Export**: Full formatted text report
- **Sample Data**: Load pre-built data for testing

## 📁 File Structure
```
project_04_student_gradebook/
├── main.py           # Application entry point, UI, menu loop
├── grades_utils.py   # Reusable utility module (business logic)
└── README.md         # This file
```

## 🧪 Concepts Demonstrated
| Concept | Where Used |
|---------|-----------|
| Decorators | `@log_action`, `@require_confirmation` |
| Closures | Factory functions in utils |
| defaultdict | Grade storage per subject |
| List comprehensions | Data filtering and transformation |
| Dict comprehensions | Statistics calculation |
| Module imports | `from grades_utils import ...` |
| `__name__` guard | `if __name__ == "__main__"` |

## 📊 Grading Rubric
| Criteria | Points |
|----------|--------|
| Module separation (main.py + grades_utils.py) | 15 |
| CRUD operations work correctly | 20 |
| Statistics calculations accurate | 15 |
| Comprehensions used appropriately | 10 |
| Decorators implemented | 10 |
| Search functionality | 10 |
| Export report formatted | 10 |
| Error handling | 5 |
| Code documentation | 5 |
| **Total** | **100** |

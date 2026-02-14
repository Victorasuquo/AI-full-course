"""
===========================================================
📘 LESSON 6.2: FILE I/O — CSV & JSON
===========================================================
Week 6 | Day 1 | Estimated Time: 40-50 minutes
Level: Intermediate
===========================================================

🎯 LEARNING OBJECTIVES:
    1. Read and write CSV files with the csv module
    2. Use DictReader/DictWriter for named columns
    3. Read and write JSON files with the json module
    4. Handle nested JSON structures
    5. Convert between Python objects and JSON
    6. Combine CSV/JSON in practical workflows

📚 THEORY:
    CSV — Comma-Separated Values:
    ─────────────────────────────────────────────
    csv.reader()      → list of lists
    csv.DictReader()  → list of dicts (header → value)
    csv.writer()      → write lists as rows
    csv.DictWriter()  → write dicts as rows
    
    JSON — JavaScript Object Notation:
    ─────────────────────────────────────────────
    json.load(f)      → read file → Python object
    json.loads(s)     → parse string → Python object
    json.dump(obj, f) → Python object → write file
    json.dumps(obj)   → Python object → string
===========================================================
"""

import csv
import json
import os
import tempfile

DEMO_DIR = tempfile.mkdtemp(prefix="lesson6_csv_json_")

# =========================================================
# 📝 EXAMPLE 1: Writing & Reading CSV
# =========================================================
print("=== CSV Basics ===")

csv_path = os.path.join(DEMO_DIR, "students.csv")

# Writing CSV
students = [
    ["Name", "Age", "Grade", "GPA"],
    ["Alice", 20, "A", 3.9],
    ["Bob", 22, "B+", 3.4],
    ["Carol", 21, "A-", 3.7],
    ["Dave", 23, "B", 3.2],
]

with open(csv_path, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(students)

# Reading CSV
with open(csv_path, "r") as f:
    reader = csv.reader(f)
    header = next(reader)
    print(f"Header: {header}")
    for row in reader:
        print(f"  {row[0]:8s} Age: {row[1]}, Grade: {row[2]}, GPA: {row[3]}")

# =========================================================
# 📝 EXAMPLE 2: DictReader & DictWriter
# =========================================================
print("\n=== DictReader / DictWriter ===")

dict_csv_path = os.path.join(DEMO_DIR, "employees.csv")

employees = [
    {"name": "Alice", "dept": "Engineering", "salary": 85000},
    {"name": "Bob", "dept": "Marketing", "salary": 72000},
    {"name": "Carol", "dept": "Engineering", "salary": 90000},
    {"name": "Dave", "dept": "HR", "salary": 68000},
]

# Write with DictWriter
fieldnames = ["name", "dept", "salary"]
with open(dict_csv_path, "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(employees)

# Read with DictReader
with open(dict_csv_path, "r") as f:
    reader = csv.DictReader(f)
    print(f"Fields: {reader.fieldnames}")
    for row in reader:
        print(f"  {row['name']:8s} | {row['dept']:12s} | ${int(row['salary']):,}")

# =========================================================
# 📝 EXAMPLE 3: JSON Basics
# =========================================================
print("\n=== JSON Basics ===")

json_path = os.path.join(DEMO_DIR, "config.json")

config = {
    "app_name": "TodoManager",
    "version": "1.0.0",
    "debug": True,
    "max_tasks": 100,
    "themes": ["light", "dark", "blue"],
    "database": {
        "host": "localhost",
        "port": 5432,
        "name": "todo_db"
    }
}

# Write JSON
with open(json_path, "w") as f:
    json.dump(config, f, indent=2)

# Read JSON
with open(json_path, "r") as f:
    loaded = json.load(f)

print(f"App: {loaded['app_name']} v{loaded['version']}")
print(f"Debug: {loaded['debug']}")
print(f"Themes: {loaded['themes']}")
print(f"DB Host: {loaded['database']['host']}")

# JSON ↔ string
json_str = json.dumps(config, indent=2)
print(f"\nJSON string (first 100 chars):\n{json_str[:100]}...")

parsed = json.loads(json_str)
print(f"Parsed back: {parsed['app_name']}")

# =========================================================
# 📝 EXAMPLE 4: Complex JSON — Nested Structures
# =========================================================
print("\n=== Nested JSON ===")

school_path = os.path.join(DEMO_DIR, "school.json")

school = {
    "school": "Python Academy",
    "year": 2024,
    "classes": [
        {
            "name": "Intro to Python",
            "teacher": "Dr. Smith",
            "students": [
                {"name": "Alice", "grade": 92},
                {"name": "Bob", "grade": 85},
            ]
        },
        {
            "name": "Advanced OOP",
            "teacher": "Prof. Jones",
            "students": [
                {"name": "Carol", "grade": 95},
                {"name": "Dave", "grade": 88},
            ]
        }
    ]
}

with open(school_path, "w") as f:
    json.dump(school, f, indent=2)

with open(school_path, "r") as f:
    data = json.load(f)

print(f"School: {data['school']}")
for cls in data["classes"]:
    avg = sum(s["grade"] for s in cls["students"]) / len(cls["students"])
    print(f"  📚 {cls['name']} (Teacher: {cls['teacher']}) — Avg: {avg:.1f}")
    for student in cls["students"]:
        print(f"     • {student['name']}: {student['grade']}")

# =========================================================
# 📝 EXAMPLE 5: CSV ↔ JSON Conversion
# =========================================================
print("\n=== CSV ↔ JSON Conversion ===")

# CSV → JSON (list of dicts)
with open(dict_csv_path, "r") as f:
    reader = csv.DictReader(f)
    csv_data = list(reader)

json_from_csv = os.path.join(DEMO_DIR, "employees.json")
with open(json_from_csv, "w") as f:
    json.dump(csv_data, f, indent=2)

print("CSV → JSON:")
with open(json_from_csv, "r") as f:
    print(f.read()[:200])

# JSON → CSV
csv_from_json = os.path.join(DEMO_DIR, "employees_copy.csv")
with open(json_from_csv, "r") as f:
    json_data = json.load(f)

with open(csv_from_json, "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=json_data[0].keys())
    writer.writeheader()
    writer.writerows(json_data)

print("\nJSON → CSV:")
with open(csv_from_json, "r") as f:
    print(f.read())

# =========================================================
# 📝 EXAMPLE 6: Custom JSON Serialization
# =========================================================
print("=== Custom JSON Serialization ===")

from datetime import datetime, date

class CustomEncoder(json.JSONEncoder):
    """Handle types JSON doesn't support natively."""
    def default(self, obj):
        if isinstance(obj, (datetime, date)):
            return obj.isoformat()
        if isinstance(obj, set):
            return list(obj)
        return super().default(obj)

event = {
    "name": "Python Meetup",
    "date": datetime(2024, 6, 15, 18, 30),
    "tags": {"python", "community", "learning"},
    "attendees": 42,
}

json_str = json.dumps(event, cls=CustomEncoder, indent=2)
print(json_str)

# Cleanup
import shutil
shutil.rmtree(DEMO_DIR)
print(f"\n🧹 Cleaned up demo directory")


# =========================================================
# ✏️  EXERCISE: exercise_file_io_csv_json.py
# =========================================================

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. csv.reader → lists, csv.DictReader → dicts with named keys
2. Always use newline="" when opening CSV files for writing
3. json.dump/load work with files; json.dumps/loads work with strings
4. Use indent=2 for human-readable JSON output
5. Custom JSONEncoder handles datetime, set, and other types
6. CSV is flat (tabular); JSON supports nested/hierarchical data
7. Converting CSV ↔ JSON is a common real-world task
"""

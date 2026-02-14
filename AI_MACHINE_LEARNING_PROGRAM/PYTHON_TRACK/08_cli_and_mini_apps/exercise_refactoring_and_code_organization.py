"""
===========================================================
✏️  EXERCISE 8.5: REFACTORING & CODE ORGANIZATION
===========================================================
Week 8 | Practice | 5 Tasks
Ref: refactoring_and_code_organization.py
===========================================================
"""

# ─────────────────────────────────────────────
# TASK 1 — Refactor Long Function
# ─────────────────────────────────────────────
# The function below does too many things. Refactor it into
# smaller, focused functions, then call them from a clean
# process_student_report() orchestrator.

def process_student_report_BAD(students_data):
    """Monolithic function — refactor this!"""
    results = []
    for s in students_data:
        name = s["name"]
        grades = s["grades"]
        total = sum(grades)
        avg = total / len(grades) if grades else 0
        if avg >= 90: letter = "A"
        elif avg >= 80: letter = "B"
        elif avg >= 70: letter = "C"
        elif avg >= 60: letter = "D"
        else: letter = "F"
        passed = letter != "F"
        highest = max(grades) if grades else 0
        lowest = min(grades) if grades else 0
        results.append({
            "name": name, "average": round(avg, 1),
            "letter_grade": letter, "passed": passed,
            "highest": highest, "lowest": lowest,
        })
    # Sort by average descending
    results.sort(key=lambda x: x["average"], reverse=True)
    # Stats
    class_avg = sum(r["average"] for r in results) / len(results) if results else 0
    pass_rate = sum(1 for r in results if r["passed"]) / len(results) * 100 if results else 0
    return {
        "students": results,
        "class_average": round(class_avg, 1),
        "pass_rate": round(pass_rate, 1),
    }

# YOUR REFACTORED CODE HERE
# Write at least 4 helper functions:
#   calculate_average(grades)
#   determine_letter_grade(average)
#   analyze_student(student_data) → dict
#   calculate_class_stats(results) → dict
# Then process_student_report() orchestrates them.


# ── Test ──
try:
    students = [
        {"name": "Alice", "grades": [95, 88, 92, 87]},
        {"name": "Bob", "grades": [72, 68, 75, 80]},
        {"name": "Charlie", "grades": [55, 60, 58, 62]},
        {"name": "Diana", "grades": [98, 95, 100, 97]},
    ]
    
    result = process_student_report(students)
    assert result["students"][0]["name"] == "Diana"  # highest avg first
    assert result["students"][0]["letter_grade"] == "A"
    assert result["class_average"] > 0
    assert 0 <= result["pass_rate"] <= 100
    assert result["students"][-1]["name"] == "Charlie"
    
    # Test helper functions exist
    assert calculate_average([80, 90, 100]) == 90.0
    assert determine_letter_grade(95) == "A"
    assert determine_letter_grade(55) == "F"
    
    print("✅ Task 1 passed!")
except Exception as e:
    print(f"❌ Task 1 failed: {e}")


# ─────────────────────────────────────────────
# TASK 2 — Extract Strategy Pattern
# ─────────────────────────────────────────────
# Refactor this if/elif chain into a strategy pattern:

def format_data_BAD(data, fmt):
    if fmt == "json":
        import json
        return json.dumps(data, indent=2)
    elif fmt == "csv":
        if isinstance(data, list) and data:
            headers = data[0].keys()
            lines = [",".join(headers)]
            for row in data:
                lines.append(",".join(str(row[h]) for h in headers))
            return "\n".join(lines)
    elif fmt == "table":
        if isinstance(data, list) and data:
            headers = list(data[0].keys())
            widths = [max(len(h), max(len(str(r.get(h, ""))) for r in data)) for h in headers]
            lines = ["  ".join(h.ljust(w) for h, w in zip(headers, widths))]
            lines.append("  ".join("-" * w for w in widths))
            for row in data:
                lines.append("  ".join(str(row.get(h, "")).ljust(w) for h, w in zip(headers, widths)))
            return "\n".join(lines)
    return str(data)

# YOUR CODE HERE
# Create a DataFormatter class with register_format() and format() methods.
# Use strategy pattern — each format is a callable.


# ── Test ──
try:
    formatter = DataFormatter()
    
    data = [
        {"name": "Alice", "age": 30},
        {"name": "Bob", "age": 25},
    ]
    
    json_out = formatter.format(data, "json")
    assert "Alice" in json_out
    assert '"name"' in json_out
    
    csv_out = formatter.format(data, "csv")
    assert "name" in csv_out
    assert "Alice" in csv_out
    
    table_out = formatter.format(data, "table")
    assert "Alice" in table_out
    
    # Should list available formats
    formats = formatter.available_formats()
    assert "json" in formats
    assert "csv" in formats
    
    print("✅ Task 2 passed!")
except Exception as e:
    print(f"❌ Task 2 failed: {e}")


# ─────────────────────────────────────────────
# TASK 3 — Pipeline Pattern
# ─────────────────────────────────────────────
# Write a Pipeline class that chains data transformations:
#   pipe = Pipeline()
#   pipe.add_step("clean", clean_data)
#   pipe.add_step("validate", validate_data)
#   pipe.add_step("transform", transform_data)
#   result = pipe.execute(raw_data)
#
# Each step receives the output of the previous step.
# Track execution: pipe.history → [(step_name, duration, status)]
# Support: pipe.remove_step(name), pipe.clear()
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    pipe = Pipeline()
    
    pipe.add_step("double", lambda x: [i * 2 for i in x])
    pipe.add_step("filter", lambda x: [i for i in x if i > 5])
    pipe.add_step("sort", lambda x: sorted(x, reverse=True))
    
    result = pipe.execute([1, 2, 3, 4, 5])
    assert result == [10, 8, 6]  # doubled then filtered >5 then sorted desc
    
    assert len(pipe.history) == 3
    assert pipe.history[0][0] == "double"
    
    pipe.remove_step("filter")
    result2 = pipe.execute([1, 2, 3])
    assert result2 == [6, 4, 2]  # doubled then sorted
    
    pipe.clear()
    assert len(pipe.history) == 0
    
    print("✅ Task 3 passed!")
except Exception as e:
    print(f"❌ Task 3 failed: {e}")


# ─────────────────────────────────────────────
# TASK 4 — Service Registry
# ─────────────────────────────────────────────
# Write ServiceRegistry (simple dependency injection):
#   registry = ServiceRegistry()
#   registry.register("logger", Logger)
#   registry.register("db", Database, depends=["logger"])
#   registry.register("api", ApiService, depends=["db", "logger"])
#
#   api = registry.resolve("api")
#   # Auto-resolves dependencies in correct order
#
#   registry.dependency_order() → ["logger", "db", "api"]
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    reg = ServiceRegistry()
    
    class MockLogger:
        name = "logger"
    
    class MockDB:
        def __init__(self, logger=None):
            self.logger = logger
            self.name = "db"
    
    class MockAPI:
        def __init__(self, db=None, logger=None):
            self.db = db
            self.logger = logger
            self.name = "api"
    
    reg.register("logger", MockLogger)
    reg.register("db", MockDB, depends=["logger"])
    reg.register("api", MockAPI, depends=["db", "logger"])
    
    order = reg.dependency_order()
    assert order.index("logger") < order.index("db")
    assert order.index("db") < order.index("api")
    
    api = reg.resolve("api")
    assert api.name == "api"
    
    print("✅ Task 4 passed!")
except Exception as e:
    print(f"❌ Task 4 failed: {e}")


# ─────────────────────────────────────────────
# TASK 5 — Code Metrics Analyzer
# ─────────────────────────────────────────────
# Write analyze_code(source_code) that returns metrics:
#   {
#     "total_lines": 100,
#     "code_lines": 75,
#     "comment_lines": 15,
#     "blank_lines": 10,
#     "functions": [{"name": ..., "line": ..., "params": ...}],
#     "classes": [{"name": ..., "line": ..., "methods": [...]}],
#     "imports": ["os", "sys"],
#     "complexity_score": 5,  # count of if/for/while/except
#   }
# Use string parsing (not ast for simplicity).
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    sample_code = '''
import os
import sys

# This is a module

class Calculator:
    """A simple calculator."""
    
    def add(self, a, b):
        return a + b
    
    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b

def helper(x):
    """Helper function."""
    for i in range(x):
        if i % 2 == 0:
            print(i)

# End of file
'''
    
    metrics = analyze_code(sample_code)
    assert metrics["total_lines"] > 0
    assert metrics["code_lines"] > 0
    assert metrics["blank_lines"] > 0
    assert metrics["comment_lines"] > 0
    assert len(metrics["functions"]) >= 1  # helper
    assert len(metrics["classes"]) >= 1    # Calculator
    assert "os" in metrics["imports"]
    assert metrics["complexity_score"] >= 3  # if, for, if
    
    print("✅ Task 5 passed!")
except Exception as e:
    print(f"❌ Task 5 failed: {e}")

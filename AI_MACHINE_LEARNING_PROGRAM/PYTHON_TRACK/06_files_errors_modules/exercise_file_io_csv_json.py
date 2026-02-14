"""
===========================================================
✏️  EXERCISE 6.2: FILE I/O — CSV & JSON
===========================================================
Week 6 | Practice | 5 Tasks
Ref: file_io_csv_json.py
===========================================================
"""

import csv
import json
import os
import tempfile

EXERCISE_DIR = tempfile.mkdtemp(prefix="ex6_csv_json_")
print(f"Working in: {EXERCISE_DIR}\n")

# ─────────────────────────────────────────────
# TASK 1 — CSV Statistics
# ─────────────────────────────────────────────
# Write csv_column_stats(filepath, column) that reads a CSV
# and returns stats for a numeric column:
#   {"min": ..., "max": ..., "mean": ..., "count": ...}
#
# Expected Output:
#   {"min": 50, "max": 95, "mean": 76.25, "count": 4}
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    csv_path = os.path.join(EXERCISE_DIR, "scores.csv")
    with open(csv_path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["name", "score", "grade"])
        w.writerows([["Alice", 95, "A"], ["Bob", 72, "B"],
                      ["Carol", 88, "B+"], ["Dave", 50, "D"]])
    
    stats = csv_column_stats(csv_path, "score")
    assert stats["min"] == 50
    assert stats["max"] == 95
    assert abs(stats["mean"] - 76.25) < 0.01
    assert stats["count"] == 4
    print("✅ Task 1 passed!")
except Exception as e:
    print(f"❌ Task 1 failed: {e}")


# ─────────────────────────────────────────────
# TASK 2 — CSV Filter & Transform
# ─────────────────────────────────────────────
# Write csv_filter(input_path, output_path, column, condition)
# where condition is a function that takes a value and returns bool.
# Copies only matching rows to output. Returns count of copied rows.
#
# Example: csv_filter("data.csv", "filtered.csv", "age", lambda x: int(x) > 25)
#
# Expected Output:
#   Filtered 2 rows where age > 25
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    in_path = os.path.join(EXERCISE_DIR, "people.csv")
    out_path = os.path.join(EXERCISE_DIR, "adults.csv")
    
    with open(in_path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["name", "age", "city"])
        w.writeheader()
        w.writerows([
            {"name": "Alice", "age": 30, "city": "NYC"},
            {"name": "Bob", "age": 17, "city": "LA"},
            {"name": "Carol", "age": 25, "city": "Chicago"},
            {"name": "Dave", "age": 15, "city": "Boston"},
        ])
    
    count = csv_filter(in_path, out_path, "age", lambda x: int(x) >= 25)
    assert count == 2
    
    with open(out_path, "r") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    assert len(rows) == 2
    assert rows[0]["name"] == "Alice"
    print("✅ Task 2 passed!")
except Exception as e:
    print(f"❌ Task 2 failed: {e}")


# ─────────────────────────────────────────────
# TASK 3 — JSON Config Manager
# ─────────────────────────────────────────────
# Write a ConfigManager class:
#   - __init__(filepath): loads JSON (creates empty dict if missing)
#   - get(key, default=None): get a value
#   - set(key, value): set a value (supports nested keys with dots)
#     e.g., set("database.host", "localhost")
#   - save(): writes current config to file
#   - all(): returns full config dict
#
# Expected Output:
#   config.get("app.name") → "MyApp"
#   config.get("database.host") → "localhost"
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    cfg_path = os.path.join(EXERCISE_DIR, "config.json")
    config = ConfigManager(cfg_path)
    
    config.set("app.name", "MyApp")
    config.set("app.version", "1.0")
    config.set("database.host", "localhost")
    config.set("database.port", 5432)
    config.set("debug", True)
    config.save()
    
    # Reload and verify
    config2 = ConfigManager(cfg_path)
    assert config2.get("app.name") == "MyApp"
    assert config2.get("database.port") == 5432
    assert config2.get("debug") == True
    assert config2.get("missing", "default") == "default"
    print("✅ Task 3 passed!")
except Exception as e:
    print(f"❌ Task 3 failed: {e}")


# ─────────────────────────────────────────────
# TASK 4 — CSV ↔ JSON Converter
# ─────────────────────────────────────────────
# Write two functions:
#   csv_to_json(csv_path, json_path): converts CSV → JSON array
#   json_to_csv(json_path, csv_path): converts JSON array → CSV
# Both return the number of records converted.
#
# Expected Output:
#   Converted 4 records from CSV to JSON
#   Converted 4 records from JSON to CSV
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    csv_in = os.path.join(EXERCISE_DIR, "data_in.csv")
    json_mid = os.path.join(EXERCISE_DIR, "data_mid.json")
    csv_out = os.path.join(EXERCISE_DIR, "data_out.csv")
    
    with open(csv_in, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["id", "name", "value"])
        w.writeheader()
        w.writerows([
            {"id": 1, "name": "A", "value": 100},
            {"id": 2, "name": "B", "value": 200},
            {"id": 3, "name": "C", "value": 300},
        ])
    
    n1 = csv_to_json(csv_in, json_mid)
    assert n1 == 3
    
    with open(json_mid, "r") as f:
        data = json.load(f)
    assert len(data) == 3
    assert data[0]["name"] == "A"
    
    n2 = json_to_csv(json_mid, csv_out)
    assert n2 == 3
    
    print("✅ Task 4 passed!")
except Exception as e:
    print(f"❌ Task 4 failed: {e}")


# ─────────────────────────────────────────────
# TASK 5 — Data Merge from Multiple Sources
# ─────────────────────────────────────────────
# Write merge_data_sources(csv_path, json_path, output_path):
#   - Reads students from CSV (name, grade)
#   - Reads extra info from JSON (name → {"email": ..., "club": ...})
#   - Merges by name, writing combined JSON output
#   - Returns list of merged records
#
# Expected Output:
#   [{"name": "Alice", "grade": "A", "email": "alice@test.com", "club": "Chess"}]
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    csv_src = os.path.join(EXERCISE_DIR, "students.csv")
    json_src = os.path.join(EXERCISE_DIR, "extras.json")
    output = os.path.join(EXERCISE_DIR, "merged.json")
    
    with open(csv_src, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["name", "grade"])
        w.writeheader()
        w.writerows([{"name": "Alice", "grade": "A"}, {"name": "Bob", "grade": "B"}])
    
    with open(json_src, "w") as f:
        json.dump({
            "Alice": {"email": "alice@test.com", "club": "Chess"},
            "Bob": {"email": "bob@test.com", "club": "Soccer"},
        }, f)
    
    result = merge_data_sources(csv_src, json_src, output)
    assert len(result) == 2
    assert result[0]["email"] == "alice@test.com"
    assert result[1]["grade"] == "B"
    print("✅ Task 5 passed!")
except Exception as e:
    print(f"❌ Task 5 failed: {e}")


# ── Cleanup ──
import shutil
shutil.rmtree(EXERCISE_DIR)
print(f"\n🧹 Cleaned up exercise directory")

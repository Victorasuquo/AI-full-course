"""
===========================================================
  📝 EXERCISE 9.3: DATA CLEANING AND TRANSFORMATION
===========================================================
Complete 5 tasks to practice cleaning messy data.
"""

# ─── TASK 1: Clean string data ───────────────
"""
Write a function `clean_names(names)` that takes a list of
messy name strings and returns cleaned names:
  - Strip whitespace
  - Title case
  - Remove extra internal spaces
  - Remove non-alpha characters (except spaces)
"""
# Expected:
#   clean_names(["  alice   SMITH ", "BOB jones", "charlie   brown123", "  diana_prince  "])
#   → ["Alice Smith", "Bob Jones", "Charlie Brown", "Diana Prince"]

# YOUR CODE HERE


# --- Test ---
try:
    result = clean_names(["  alice   SMITH ", "BOB jones", "charlie   brown123", "  diana_prince  "])
    assert result == ["Alice Smith", "Bob Jones", "Charlie Brown", "Diana Prince"]
    result2 = clean_names(["  john", "JANE  DOE  "])
    assert result2 == ["John", "Jane Doe"]
    print("✅ Task 1 passed!")
except Exception as e:
    print(f"❌ Task 1 failed: {e}")


# ─── TASK 2: Handle missing values ───────────
"""
Write a function `fill_missing(data, strategy="mean")` that:
  - Takes a list that may contain None values
  - strategy="mean": replace None with the mean of non-None values
  - strategy="median": replace None with the median
  - strategy="zero": replace None with 0
  - strategy="forward": replace None with the last valid value
  - Returns a new list (don't modify original)
  Round filled values to 2 decimal places.
"""
# Expected:
#   fill_missing([1, None, 3, None, 5], "mean") → [1, 3.0, 3, 3.0, 5]
#   fill_missing([1, None, 3, None, 5], "forward") → [1, 1, 3, 3, 5]

# YOUR CODE HERE


# --- Test ---
try:
    result = fill_missing([1, None, 3, None, 5], "mean")
    assert result == [1, 3.0, 3, 3.0, 5]
    result2 = fill_missing([10, None, None, 40], "forward")
    assert result2 == [10, 10, 10, 40]
    result3 = fill_missing([None, 2, None, 4], "zero")
    assert result3 == [0, 2, 0, 4]
    result4 = fill_missing([1, None, 3, None, 5], "median")
    assert result4 == [1, 3.0, 3, 3.0, 5]
    print("✅ Task 2 passed!")
except Exception as e:
    print(f"❌ Task 2 failed: {e}")


# ─── TASK 3: Detect and remove duplicates ────
"""
Write a function `deduplicate(records, key)` that:
  - Takes a list of dicts and a key field name
  - Removes duplicate records based on that key
  - Keeps the FIRST occurrence
  - Returns (cleaned_list, duplicate_count)
"""
# Expected:
#   deduplicate([{"id": 1, "name": "A"}, {"id": 2, "name": "B"}, {"id": 1, "name": "C"}], "id")
#   → ([{"id": 1, "name": "A"}, {"id": 2, "name": "B"}], 1)

# YOUR CODE HERE


# --- Test ---
try:
    records = [
        {"id": 1, "name": "Alice"},
        {"id": 2, "name": "Bob"},
        {"id": 1, "name": "Alice2"},
        {"id": 3, "name": "Charlie"},
        {"id": 2, "name": "Bob2"},
    ]
    cleaned, count = deduplicate(records, "id")
    assert len(cleaned) == 3
    assert count == 2
    assert cleaned[0]["name"] == "Alice"
    assert cleaned[1]["name"] == "Bob"
    print("✅ Task 3 passed!")
except Exception as e:
    print(f"❌ Task 3 failed: {e}")


# ─── TASK 4: Type conversion pipeline ────────
"""
Write a function `convert_types(records, schema)` that:
  - Takes a list of dicts (all string values) and a schema dict
  - schema maps column names to types: "int", "float", "bool", "str"
  - Returns converted records
  - For "bool": "true"/"yes"/"1" → True, others → False (case-insensitive)
  - If conversion fails, keep original string value
"""

raw_data = [
    {"age": "25", "score": "89.5", "active": "yes", "name": "Alice"},
    {"age": "30", "score": "invalid", "active": "no", "name": "Bob"},
    {"age": "abc", "score": "95.0", "active": "TRUE", "name": "Charlie"},
]
schema = {"age": "int", "score": "float", "active": "bool", "name": "str"}

# YOUR CODE HERE


# --- Test ---
try:
    result = convert_types(raw_data, schema)
    assert result[0]["age"] == 25
    assert result[0]["score"] == 89.5
    assert result[0]["active"] is True
    assert result[1]["active"] is False
    assert result[1]["score"] == "invalid"  # Failed conversion, keep original
    assert result[2]["age"] == "abc"  # Failed conversion
    assert result[2]["active"] is True
    print("✅ Task 4 passed!")
except Exception as e:
    print(f"❌ Task 4 failed: {e}")


# ─── TASK 5: Data validation report ──────────
"""
Write a function `validate_data(records, rules)` that:
  - Takes a list of dicts and a rules dict
  - rules: {column: {"type": "int"/"str"/"float", "min": N, "max": N, "required": True/False}}
  - Returns a dict:
    {
      "total_records": int,
      "valid_records": int,
      "errors": [{"row": int, "column": str, "error": str}, ...]
    }
Error types: "missing" (None when required), "type" (wrong type),
             "range" (below min or above max)
"""

test_records = [
    {"name": "Alice", "age": 30, "score": 95},
    {"name": None, "age": 25, "score": 85},
    {"name": "Charlie", "age": -5, "score": 110},
    {"name": "Diana", "age": 28, "score": 75},
]
rules = {
    "name": {"type": "str", "required": True},
    "age": {"type": "int", "required": True, "min": 0, "max": 120},
    "score": {"type": "int", "required": True, "min": 0, "max": 100},
}

# YOUR CODE HERE


# --- Test ---
try:
    report = validate_data(test_records, rules)
    assert report["total_records"] == 4
    assert report["valid_records"] == 2  # Alice and Diana
    assert len(report["errors"]) >= 3  # name missing, age<0, score>100
    error_cols = [e["column"] for e in report["errors"]]
    assert "name" in error_cols
    assert "age" in error_cols
    assert "score" in error_cols
    print("✅ Task 5 passed!")
except Exception as e:
    print(f"❌ Task 5 failed: {e}")


print("\n🎯 All tasks attempted! Review results above.")

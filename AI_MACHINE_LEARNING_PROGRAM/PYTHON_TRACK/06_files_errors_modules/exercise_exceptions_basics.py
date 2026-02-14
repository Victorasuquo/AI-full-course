"""
===========================================================
✏️  EXERCISE 6.3: EXCEPTIONS — BASICS
===========================================================
Week 6 | Practice | 5 Tasks
Ref: exceptions_basics.py
===========================================================
"""

# ─────────────────────────────────────────────
# TASK 1 — Safe Calculator
# ─────────────────────────────────────────────
# Write safe_calculate(expression_str) that:
#   - Parses simple expressions: "10 + 5", "8 / 0", "3 * abc"
#   - Supports: +, -, *, /, //, %, **
#   - Returns the result or an error message string starting with "Error:"
#   - Handle: ZeroDivisionError, ValueError, invalid operators
#
# Expected Output:
#   safe_calculate("10 + 5") → 15.0
#   safe_calculate("8 / 0") → "Error: Division by zero"
#   safe_calculate("3 * abc") → "Error: Invalid number"
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    assert safe_calculate("10 + 5") == 15.0
    assert safe_calculate("20 / 4") == 5.0
    assert safe_calculate("2 ** 10") == 1024.0
    assert "Error" in safe_calculate("8 / 0")
    assert "Error" in safe_calculate("3 * abc")
    assert "Error" in safe_calculate("5 @ 3")
    print("✅ Task 1 passed!")
except Exception as e:
    print(f"❌ Task 1 failed: {e}")


# ─────────────────────────────────────────────
# TASK 2 — Robust Data Converter
# ─────────────────────────────────────────────
# Write convert_values(data_list, target_type) that:
#   - Attempts to convert each item to target_type (int, float, str, bool)
#   - Returns a dict: {"converted": [...], "failed": [...]}
#   - Failed items stored as (original_value, error_message)
#
# Expected Output:
#   convert_values(["1", "2.5", "abc", "3"], int)
#   → {"converted": [1, 2, 3], "failed": [("2.5", "..."), ("abc", "...")]}
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    result = convert_values(["1", "2", "abc", "4.5", "5"], int)
    assert len(result["converted"]) >= 2
    assert len(result["failed"]) >= 1
    
    result2 = convert_values(["1.5", "abc", "3.14"], float)
    assert 1.5 in result2["converted"]
    assert 3.14 in result2["converted"]
    assert len(result2["failed"]) == 1
    print("✅ Task 2 passed!")
except Exception as e:
    print(f"❌ Task 2 failed: {e}")


# ─────────────────────────────────────────────
# TASK 3 — Nested Access Helper
# ─────────────────────────────────────────────
# Write safe_get(data, path, default=None) that safely
# accesses nested dicts/lists using a dot-separated path.
#   safe_get({"a": {"b": [1, 2, 3]}}, "a.b.1") → 2
#   safe_get({"a": 1}, "a.b.c") → None
#
# Path elements that are digits should be treated as list indices.
#
# Expected Output:
#   safe_get(data, "user.address.city") → "NYC"
#   safe_get(data, "user.phone") → None
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    data = {
        "user": {
            "name": "Alice",
            "address": {"city": "NYC", "zip": "10001"},
            "scores": [85, 92, 78]
        }
    }
    
    assert safe_get(data, "user.name") == "Alice"
    assert safe_get(data, "user.address.city") == "NYC"
    assert safe_get(data, "user.scores.1") == 92
    assert safe_get(data, "user.phone") is None
    assert safe_get(data, "user.phone", "N/A") == "N/A"
    assert safe_get(data, "user.scores.10") is None
    print("✅ Task 3 passed!")
except Exception as e:
    print(f"❌ Task 3 failed: {e}")


# ─────────────────────────────────────────────
# TASK 4 — Input Validator Pipeline
# ─────────────────────────────────────────────
# Write a validate(value, *validators) function that:
#   - Runs value through each validator function
#   - Validators raise ValueError if invalid
#   - Returns (True, value) if all pass
#   - Returns (False, error_message) on first failure
#
# Write these validator functions:
#   not_empty(v): raises if v is empty string
#   is_numeric(v): raises if v can't be converted to float
#   in_range(min_v, max_v) → returns a validator function
#   matches_pattern(pattern) → returns a validator function
#
# Expected Output:
#   validate("42", not_empty, is_numeric, in_range(0, 100)) → (True, "42")
#   validate("", not_empty) → (False, "Value cannot be empty")
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    ok, val = validate("42", not_empty, is_numeric, in_range(0, 100))
    assert ok == True
    
    ok, msg = validate("", not_empty)
    assert ok == False
    
    ok, msg = validate("abc", not_empty, is_numeric)
    assert ok == False
    
    ok, msg = validate("150", not_empty, is_numeric, in_range(0, 100))
    assert ok == False
    
    print("✅ Task 4 passed!")
except Exception as e:
    print(f"❌ Task 4 failed: {e}")


# ─────────────────────────────────────────────
# TASK 5 — Transaction Processor with Rollback
# ─────────────────────────────────────────────
# Write a Transaction class that:
#   - __init__(): starts with empty operations list and committed=False
#   - add(operation_func, rollback_func): queues an operation
#   - execute(): runs all operations; if any fails, rollback all
#     completed operations in reverse order
#   - Returns (True, results) on success
#   - Returns (False, error, rolled_back_count) on failure
#
# Expected Output:
#   Transaction succeeded: [result1, result2, result3]
#   Transaction failed: rolled back 2 operations
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    # Successful transaction
    log = []
    t1 = Transaction()
    t1.add(lambda: log.append("op1") or "r1", lambda: log.append("rollback1"))
    t1.add(lambda: log.append("op2") or "r2", lambda: log.append("rollback2"))
    success, results = t1.execute()
    assert success == True
    assert len(results) == 2
    
    # Failed transaction
    log2 = []
    t2 = Transaction()
    t2.add(lambda: log2.append("op1") or "r1", lambda: log2.append("rb1"))
    t2.add(lambda: log2.append("op2") or "r2", lambda: log2.append("rb2"))
    t2.add(lambda: (_ for _ in ()).throw(ValueError("Boom")), lambda: log2.append("rb3"))
    success, error, rb_count = t2.execute()
    assert success == False
    assert rb_count == 2  # Rolled back op1 and op2
    assert "rb1" in log2 and "rb2" in log2
    
    print("✅ Task 5 passed!")
except Exception as e:
    print(f"❌ Task 5 failed: {e}")

"""
===========================================================
  📝 EXERCISE 9.1: BASIC STATS IN PYTHON
===========================================================
Complete 5 tasks to practice statistics with Python.
"""

# ─── TASK 1: Implement descriptive stats ──────
"""
Write a function `describe(data)` that returns a dict:
  {"count": ..., "mean": ..., "median": ..., "std_dev": ..., "min": ..., "max": ...}
All values rounded to 2 decimal places.
"""
# Expected:
#   describe([10, 20, 30, 40, 50])
#   → {"count": 5, "mean": 30.0, "median": 30, "std_dev": 15.81, "min": 10, "max": 50}

# YOUR CODE HERE


# --- Test ---
try:
    r = describe([10, 20, 30, 40, 50])
    assert r["count"] == 5
    assert r["mean"] == 30.0
    assert r["median"] == 30
    assert abs(r["std_dev"] - 15.81) < 0.1
    assert r["min"] == 10
    assert r["max"] == 50
    # Single element
    r2 = describe([42])
    assert r2["count"] == 1 and r2["mean"] == 42.0 and r2["std_dev"] == 0.0
    print("✅ Task 1 passed!")
except Exception as e:
    print(f"❌ Task 1 failed: {e}")


# ─── TASK 2: Frequency distribution ──────────
"""
Write a function `frequency_distribution(data, bins=5)` that:
  - Divides [min, max] into `bins` equal-width buckets
  - Returns list of tuples: [(low, high, count), ...]
"""
# Expected:
#   frequency_distribution([1,2,3,4,5,6,7,8,9,10], bins=5)
#   → [(1.0, 2.8, 2), (2.8, 4.6, 2), (4.6, 6.4, 2), (6.4, 8.2, 2), (8.2, 10.0, 2)]

# YOUR CODE HERE


# --- Test ---
try:
    result = frequency_distribution([1,2,3,4,5,6,7,8,9,10], bins=5)
    assert len(result) == 5
    assert all(len(t) == 3 for t in result)
    total = sum(t[2] for t in result)
    assert total == 10
    print("✅ Task 2 passed!")
except Exception as e:
    print(f"❌ Task 2 failed: {e}")


# ─── TASK 3: Percentile calculator ───────────
"""
Write a function `percentile(data, p)` that returns
the p-th percentile using linear interpolation.
  p is between 0 and 100.
"""
# Expected:
#   percentile([15, 20, 35, 40, 50], 50) → 35
#   percentile([15, 20, 35, 40, 50], 25) → 20
#   percentile([15, 20, 35, 40, 50], 75) → 40

# YOUR CODE HERE


# --- Test ---
try:
    data = [15, 20, 35, 40, 50]
    assert percentile(data, 50) == 35
    assert percentile(data, 0) == 15
    assert percentile(data, 100) == 50
    print("✅ Task 3 passed!")
except Exception as e:
    print(f"❌ Task 3 failed: {e}")


# ─── TASK 4: Correlation matrix ──────────────
"""
Write a function `correlation_matrix(dataset)` that
takes a dict of {name: [values]} and returns a dict of dicts
with Pearson correlation coefficients (rounded to 4 decimals).

Example:
  data = {"x": [1,2,3,4,5], "y": [2,4,6,8,10]}
  correlation_matrix(data)
  → {"x": {"x": 1.0, "y": 1.0}, "y": {"x": 1.0, "y": 1.0}}
"""

# YOUR CODE HERE


# --- Test ---
try:
    data = {"x": [1,2,3,4,5], "y": [2,4,6,8,10], "z": [5,4,3,2,1]}
    cm = correlation_matrix(data)
    assert cm["x"]["y"] == 1.0
    assert cm["x"]["z"] == -1.0
    assert cm["y"]["z"] == -1.0
    assert cm["x"]["x"] == 1.0
    print("✅ Task 4 passed!")
except Exception as e:
    print(f"❌ Task 4 failed: {e}")


# ─── TASK 5: Moving average ──────────────────
"""
Write a function `moving_average(data, window)` that
returns a list of simple moving averages.
Length of result = len(data) - window + 1.
Round each average to 2 decimal places.
"""
# Expected:
#   moving_average([1,2,3,4,5,6,7], 3) → [2.0, 3.0, 4.0, 5.0, 6.0]

# YOUR CODE HERE


# --- Test ---
try:
    result = moving_average([1,2,3,4,5,6,7], 3)
    assert result == [2.0, 3.0, 4.0, 5.0, 6.0]
    result2 = moving_average([10, 20, 30, 40], 2)
    assert result2 == [15.0, 25.0, 35.0]
    print("✅ Task 5 passed!")
except Exception as e:
    print(f"❌ Task 5 failed: {e}")


print("\n🎯 All tasks attempted! Review results above.")

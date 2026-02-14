"""
===========================================================
  📝 EXERCISE 9.5: SIMPLE VISUALIZATION (MATPLOTLIB)
===========================================================
Complete 5 tasks to practice building text-based charts.
These exercises work without matplotlib installed.
"""

# ─── TASK 1: Horizontal bar chart ────────────
"""
Write a function `horizontal_bar(data, max_width=30, symbol="█")`
that takes a dict {label: value} and returns a multi-line string
of a horizontal bar chart.

Each line format: "  label │████████ value"
  - Labels right-aligned to longest label
  - Bars scaled proportionally (max value = max_width bars)
"""
# Expected output for {"A": 10, "B": 5, "C": 20}:
#   A │███████████████ 10
#   B │███████ 5
#   C │██████████████████████████████ 20

# YOUR CODE HERE


# --- Test ---
try:
    result = horizontal_bar({"A": 10, "B": 5, "C": 20})
    lines = result.strip().split("\n")
    assert len(lines) == 3
    assert "20" in lines[2]
    assert "A" in lines[0]
    # Longest bar should be for C (value 20)
    c_bar = lines[2].split("│")[1].count("█")
    a_bar = lines[0].split("│")[1].count("█")
    assert c_bar > a_bar
    print("✅ Task 1 passed!")
except Exception as e:
    print(f"❌ Task 1 failed: {e}")


# ─── TASK 2: Sparkline generator ─────────────
"""
Write a function `sparkline(data)` that returns a string
using Unicode block characters to represent the data as
a mini inline chart.

Characters (from low to high): ▁▂▃▄▅▆▇█
Scale values to 0-7 index range.
"""
# Expected:
#   sparkline([1, 3, 5, 7, 5, 3, 1]) → "▁▃▅█▅▃▁"

# YOUR CODE HERE


# --- Test ---
try:
    result = sparkline([1, 3, 5, 7, 5, 3, 1])
    assert len(result) == 7
    assert result[3] == "█"  # Max value
    assert result[0] == result[6]  # Symmetric
    assert result == "▁▃▅█▅▃▁"
    # All same
    r2 = sparkline([5, 5, 5])
    assert len(r2) == 3
    print("✅ Task 2 passed!")
except Exception as e:
    print(f"❌ Task 2 failed: {e}")


# ─── TASK 3: ASCII table formatter ───────────
"""
Write a function `ascii_table(headers, rows, align="left")`
that returns a formatted ASCII table string.

align can be "left", "right", or "center".

Example:
  ┌──────┬─────┬───────┐
  │ Name │ Age │ Score │
  ├──────┼─────┼───────┤
  │ Alice│  30 │  95.5 │
  │ Bob  │  25 │  87.0 │
  └──────┴─────┴───────┘
"""

# YOUR CODE HERE


# --- Test ---
try:
    result = ascii_table(
        ["Name", "Age", "Score"],
        [["Alice", 30, 95.5], ["Bob", 25, 87.0]]
    )
    lines = result.strip().split("\n")
    assert len(lines) == 6  # top border, header, separator, 2 rows, bottom
    assert "Alice" in result
    assert "Bob" in result
    assert "┌" in lines[0] and "┐" in lines[0]
    assert "└" in lines[-1] and "┘" in lines[-1]
    print("✅ Task 3 passed!")
except Exception as e:
    print(f"❌ Task 3 failed: {e}")


# ─── TASK 4: Text-based histogram ────────────
"""
Write a function `text_histogram(data, bins=5)` that:
  - Takes a list of numbers
  - Groups into `bins` equal-width buckets
  - Returns a multi-line string showing vertical(!) bars

Example for bins=5:
   ██
   ██      ██
   ██  ██  ██
   ██  ██  ██  ██
   ██  ██  ██  ██  ██
   ─────────────────
   0-2 2-4 4-6 6-8 8+

Each column is 4 chars wide.
Bars grow upward.
"""

# YOUR CODE HERE


# --- Test ---
try:
    data = [1,1,1,2,3,3,4,5,5,5,5,6,7,8]
    result = text_histogram(data, bins=4)
    assert isinstance(result, str)
    lines = result.strip().split("\n")
    assert len(lines) >= 2  # At least bars + labels
    print("✅ Task 4 passed!")
except Exception as e:
    print(f"❌ Task 4 failed: {e}")


# ─── TASK 5: Multi-series comparison chart ───
"""
Write a function `comparison_chart(series_dict, width=30)`
that takes {"series_name": [values]} and displays
grouped bars for each index position.

series_dict = {
    "2022": [10, 20, 30],
    "2023": [15, 25, 28],
}
labels = ["Q1", "Q2", "Q3"]

Returns a string showing side-by-side bars for each quarter.

Format each group:
  Q1:
    2022 │██████████ 10
    2023 │███████████████ 15
  Q2:
    2022 │████████████████████ 20
    2023 │█████████████████████████ 25
"""

# YOUR CODE HERE


# --- Test ---
try:
    result = comparison_chart(
        {"2022": [10, 20, 30], "2023": [15, 25, 28]},
        labels=["Q1", "Q2", "Q3"]
    )
    assert "Q1" in result
    assert "Q2" in result
    assert "Q3" in result
    assert "2022" in result
    assert "2023" in result
    print("✅ Task 5 passed!")
except Exception as e:
    print(f"❌ Task 5 failed: {e}")


print("\n🎯 All tasks attempted! Review results above.")

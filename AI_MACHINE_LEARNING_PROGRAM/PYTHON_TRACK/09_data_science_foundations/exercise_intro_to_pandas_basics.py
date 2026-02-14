"""
===========================================================
  📝 EXERCISE 9.2: INTRO TO PANDAS BASICS
===========================================================
Complete 5 tasks to practice DataFrames and Series.
NOTE: These exercises work with OR without pandas
      using a lightweight DataFrame simulator.
"""

# ─── Mini DataFrame class (works without pandas) ───
class MiniSeries:
    """Minimal Series for practice."""
    def __init__(self, data, name=""):
        self.data = list(data)
        self.name = name
    
    def __repr__(self):
        lines = [f"{i}  {v}" for i, v in enumerate(self.data)]
        header = f"Name: {self.name}" if self.name else ""
        return "\n".join(lines) + (f"\n{header}" if header else "")
    
    def __len__(self):
        return len(self.data)
    
    def __getitem__(self, key):
        if isinstance(key, slice):
            return MiniSeries(self.data[key], self.name)
        return self.data[key]
    
    def mean(self):
        nums = [x for x in self.data if isinstance(x, (int, float))]
        return sum(nums) / len(nums) if nums else 0
    
    def sum(self):
        return sum(x for x in self.data if isinstance(x, (int, float)))
    
    def unique(self):
        seen = []
        for v in self.data:
            if v not in seen:
                seen.append(v)
        return seen
    
    def value_counts(self):
        counts = {}
        for v in self.data:
            counts[v] = counts.get(v, 0) + 1
        return dict(sorted(counts.items(), key=lambda x: -x[1]))


class MiniDataFrame:
    """Minimal DataFrame for practice."""
    def __init__(self, data):
        if isinstance(data, dict):
            self.columns = list(data.keys())
            length = max(len(v) for v in data.values())
            self._data = {}
            for col in self.columns:
                vals = list(data[col])
                vals.extend([None] * (length - len(vals)))
                self._data[col] = vals
            self._nrows = length
        elif isinstance(data, list) and data and isinstance(data[0], dict):
            self.columns = list(data[0].keys())
            self._data = {col: [row.get(col) for row in data] for col in self.columns}
            self._nrows = len(data)
    
    def __repr__(self):
        widths = {c: max(len(str(c)), max(len(str(v)) for v in self._data[c])) for c in self.columns}
        header = "  ".join(f"{c:>{widths[c]}}" for c in self.columns)
        lines = [header, "-" * len(header)]
        for i in range(min(self._nrows, 10)):
            row = "  ".join(f"{str(self._data[c][i]):>{widths[c]}}" for c in self.columns)
            lines.append(row)
        if self._nrows > 10:
            lines.append(f"... ({self._nrows} rows)")
        return "\n".join(lines)
    
    def __len__(self):
        return self._nrows
    
    def __getitem__(self, col):
        if isinstance(col, str):
            return MiniSeries(self._data[col], name=col)
        if isinstance(col, list):
            return MiniDataFrame({c: self._data[c] for c in col})
    
    def head(self, n=5):
        return MiniDataFrame({c: self._data[c][:n] for c in self.columns})
    
    def shape(self):
        return (self._nrows, len(self.columns))
    
    def add_column(self, name, values):
        self._data[name] = list(values)
        if name not in self.columns:
            self.columns.append(name)
    
    def filter_rows(self, condition_fn):
        indices = [i for i in range(self._nrows) if condition_fn(
            {c: self._data[c][i] for c in self.columns}
        )]
        return MiniDataFrame({c: [self._data[c][i] for i in indices] for c in self.columns})
    
    def sort_by(self, col, reverse=False):
        indices = sorted(range(self._nrows), key=lambda i: self._data[col][i], reverse=reverse)
        return MiniDataFrame({c: [self._data[c][i] for i in indices] for c in self.columns})
    
    def groupby_agg(self, group_col, agg_col, func):
        groups = {}
        for i in range(self._nrows):
            key = self._data[group_col][i]
            groups.setdefault(key, []).append(self._data[agg_col][i])
        return {k: func(v) for k, v in groups.items()}
    
    def to_dicts(self):
        return [{c: self._data[c][i] for c in self.columns} for i in range(self._nrows)]


# ─── TASK 1: Create and explore a DataFrame ──
"""
Create a MiniDataFrame from this data and write a function
`summarize(df)` that returns a dict with:
  - "rows": number of rows
  - "cols": number of columns
  - "columns": list of column names
  - "avg_age": mean of the "age" column (rounded to 1 decimal)
"""

employees = MiniDataFrame({
    "name": ["Alice", "Bob", "Charlie", "Diana", "Eve"],
    "age": [30, 25, 35, 28, 32],
    "dept": ["Engineering", "Marketing", "Engineering", "HR", "Marketing"],
    "salary": [95000, 65000, 105000, 72000, 70000],
})

# YOUR CODE HERE


# --- Test ---
try:
    s = summarize(employees)
    assert s["rows"] == 5
    assert s["cols"] == 4
    assert s["columns"] == ["name", "age", "dept", "salary"]
    assert s["avg_age"] == 30.0
    print("✅ Task 1 passed!")
except Exception as e:
    print(f"❌ Task 1 failed: {e}")


# ─── TASK 2: Filter and sort ─────────────────
"""
Write a function `high_earners(df, threshold)` that:
  1. Filters employees with salary >= threshold
  2. Sorts by salary descending
  3. Returns list of names
"""
# Expected: high_earners(employees, 70000) → ["Charlie", "Alice", "Diana", "Eve"]

# YOUR CODE HERE


# --- Test ---
try:
    result = high_earners(employees, 70000)
    assert result == ["Charlie", "Alice", "Diana", "Eve"]
    result2 = high_earners(employees, 100000)
    assert result2 == ["Charlie"]
    print("✅ Task 2 passed!")
except Exception as e:
    print(f"❌ Task 2 failed: {e}")


# ─── TASK 3: Group-by aggregation ────────────
"""
Write a function `dept_stats(df)` that groups by "dept"
and returns a dict: {dept: {"count": n, "avg_salary": x}}
Round avg_salary to 0 decimal places (as int).
"""
# Expected:
#   dept_stats(employees)
#   → {"Engineering": {"count": 2, "avg_salary": 100000},
#      "Marketing": {"count": 2, "avg_salary": 67500},
#      "HR": {"count": 1, "avg_salary": 72000}}

# YOUR CODE HERE


# --- Test ---
try:
    result = dept_stats(employees)
    assert result["Engineering"]["count"] == 2
    assert result["Engineering"]["avg_salary"] == 100000
    assert result["Marketing"]["count"] == 2
    assert result["HR"]["avg_salary"] == 72000
    print("✅ Task 3 passed!")
except Exception as e:
    print(f"❌ Task 3 failed: {e}")


# ─── TASK 4: Add computed column ─────────────
"""
Write a function `add_bonus_column(df, bonus_pct)` that:
  - Adds a "bonus" column = salary * bonus_pct / 100
  - Returns the modified DataFrame
  (Modify in place and return it.)
"""

# YOUR CODE HERE


# --- Test ---
try:
    import copy
    test_df = MiniDataFrame({
        "name": ["A", "B"], "age": [30, 25],
        "dept": ["X", "Y"], "salary": [100000, 80000]
    })
    result = add_bonus_column(test_df, 10)
    bonus_col = result["bonus"]
    assert bonus_col[0] == 10000.0
    assert bonus_col[1] == 8000.0
    print("✅ Task 4 passed!")
except Exception as e:
    print(f"❌ Task 4 failed: {e}")


# ─── TASK 5: DataFrame from CSV string ───────
"""
Write a function `parse_csv_to_df(csv_string)` that:
  - Takes a CSV string (first line = headers, comma-separated)
  - Returns a MiniDataFrame
  - Numeric values should be converted to int or float
"""

sample_csv = """name,age,score
Alice,30,95.5
Bob,25,87.0
Charlie,35,92.3"""

# YOUR CODE HERE


# --- Test ---
try:
    df = parse_csv_to_df(sample_csv)
    assert len(df) == 3
    assert df.columns == ["name", "age", "score"]
    assert df["age"][0] == 30
    assert df["score"][2] == 92.3
    assert df["name"][1] == "Bob"
    print("✅ Task 5 passed!")
except Exception as e:
    print(f"❌ Task 5 failed: {e}")


print("\n🎯 All tasks attempted! Review results above.")

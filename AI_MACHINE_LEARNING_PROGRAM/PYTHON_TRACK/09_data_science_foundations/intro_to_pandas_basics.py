"""
===========================================================
  📘 LESSON 9.2: INTRO TO PANDAS BASICS
===========================================================
Week 9 · Day 2 · ~60 min · Intermediate
===========================================================

Learning Objectives:
  1. Create Series and DataFrames from various sources
  2. Select, filter, and slice data
  3. Handle missing values (NaN)
  4. Aggregate with groupby
  5. Read/write CSV files
  6. Perform basic data exploration
  
NOTE: Install pandas first — pip install pandas
"""

# ─── 1. SERIES & DATAFRAME CREATION ────────────

print("=== Example 1: Creating DataFrames ===")

try:
    import pandas as pd
    import numpy as np
    PANDAS_AVAILABLE = True
except ImportError:
    PANDAS_AVAILABLE = False
    print("⚠️  pandas not installed. Run: pip install pandas numpy")
    print("   Examples below show expected output.\n")

if PANDAS_AVAILABLE:
    # From dictionary
    data = {
        "name": ["Alice", "Bob", "Charlie", "Diana", "Eve"],
        "age": [28, 34, 45, 23, 31],
        "city": ["NYC", "LA", "NYC", "Chicago", "LA"],
        "salary": [75000, 82000, 95000, 62000, 78000],
    }
    df = pd.DataFrame(data)
    print(df)
    print(f"\nShape: {df.shape}")
    print(f"Columns: {list(df.columns)}")
    print(f"Dtypes:\n{df.dtypes}")

    # Series
    ages = pd.Series([28, 34, 45, 23, 31], name="age")
    print(f"\nSeries:\n{ages}")


# ─── 2. SELECTION & INDEXING ───────────────────

if PANDAS_AVAILABLE:
    print("\n=== Example 2: Selection & indexing ===")
    
    # Column selection
    print("Names:", list(df["name"]))
    print("Name + City:\n", df[["name", "city"]])
    
    # Row selection with .loc (label) and .iloc (integer)
    print("\nRow 0:\n", df.iloc[0])
    print("\nRows 1-3:\n", df.iloc[1:4])
    
    # Boolean filtering
    high_salary = df[df["salary"] > 75000]
    print(f"\nSalary > 75k:\n{high_salary}")
    
    nyc = df[df["city"] == "NYC"]
    print(f"\nNYC employees:\n{nyc}")
    
    # Multiple conditions
    senior_nyc = df[(df["age"] > 30) & (df["city"] == "NYC")]
    print(f"\n30+ in NYC:\n{senior_nyc}")


# ─── 3. DATA EXPLORATION ──────────────────────

if PANDAS_AVAILABLE:
    print("\n=== Example 3: Exploring data ===")
    
    print(df.describe())
    print(f"\nInfo:")
    print(f"  Rows: {len(df)}")
    print(f"  Columns: {len(df.columns)}")
    print(f"  Memory: ~{df.memory_usage(deep=True).sum()} bytes")
    
    print(f"\nValue counts for city:\n{df['city'].value_counts()}")
    print(f"\nUnique cities: {df['city'].nunique()}")


# ─── 4. HANDLING MISSING DATA ──────────────────

if PANDAS_AVAILABLE:
    print("\n=== Example 4: Missing values ===")
    
    df_missing = pd.DataFrame({
        "name": ["Alice", "Bob", "Charlie", "Diana"],
        "score": [85, None, 72, 91],
        "grade": ["A", "B", None, "A"],
    })
    
    print("With NaN:\n", df_missing)
    print(f"\nNull counts:\n{df_missing.isnull().sum()}")
    
    # Fill missing values
    filled = df_missing.fillna({"score": df_missing["score"].mean(), "grade": "N/A"})
    print(f"\nFilled:\n{filled}")
    
    # Drop rows with any NaN
    dropped = df_missing.dropna()
    print(f"\nDropped NaN rows:\n{dropped}")


# ─── 5. GROUPBY & AGGREGATION ─────────────────

if PANDAS_AVAILABLE:
    print("\n=== Example 5: GroupBy ===")
    
    sales = pd.DataFrame({
        "region": ["East", "West", "East", "West", "East", "West"],
        "product": ["A", "A", "B", "B", "A", "B"],
        "revenue": [100, 150, 200, 180, 130, 220],
        "units": [10, 15, 20, 18, 13, 22],
    })
    
    print("Sales data:\n", sales)
    
    # Group by region
    by_region = sales.groupby("region")["revenue"].agg(["sum", "mean", "count"])
    print(f"\nRevenue by region:\n{by_region}")
    
    # Group by multiple columns
    by_both = sales.groupby(["region", "product"])["revenue"].sum()
    print(f"\nRevenue by region & product:\n{by_both}")
    
    # Custom aggregation
    agg_result = sales.groupby("region").agg({
        "revenue": ["sum", "mean", "max"],
        "units": "sum",
    })
    print(f"\nCustom aggregation:\n{agg_result}")


# ─── 6. ADDING & TRANSFORMING COLUMNS ─────────

if PANDAS_AVAILABLE:
    print("\n=== Example 6: Column operations ===")
    
    df["bonus"] = df["salary"] * 0.10
    df["senior"] = df["age"] >= 30
    df["name_lower"] = df["name"].str.lower()
    
    print(df)
    
    # Apply custom function
    def salary_tier(salary):
        if salary >= 90000:
            return "High"
        elif salary >= 70000:
            return "Mid"
        return "Entry"
    
    df["tier"] = df["salary"].apply(salary_tier)
    print(f"\nWith tier:\n{df[['name', 'salary', 'tier']]}")
    
    # Sorting
    sorted_df = df.sort_values("salary", ascending=False)
    print(f"\nSorted by salary:\n{sorted_df[['name', 'salary']]}")


# ─── PURE PYTHON FALLBACK ─────────────────────

if not PANDAS_AVAILABLE:
    print("=== Pandas not available — pure Python examples ===")
    
    data = [
        {"name": "Alice", "age": 28, "salary": 75000},
        {"name": "Bob", "age": 34, "salary": 82000},
        {"name": "Charlie", "age": 45, "salary": 95000},
    ]
    
    # Filter
    high = [r for r in data if r["salary"] > 75000]
    print(f"High salary: {[r['name'] for r in high]}")
    
    # Aggregate
    avg_salary = sum(r["salary"] for r in data) / len(data)
    print(f"Avg salary: {avg_salary:.0f}")


# ─── KEY TAKEAWAYS ──────────────────────────────
"""
📌 KEY TAKEAWAYS:
 • DataFrame = 2D table; Series = 1D column
 • df[col], df[[cols]], df.iloc[], df.loc[] for selection
 • Boolean indexing: df[df["col"] > val]
 • .describe() for quick statistical summary
 • .fillna(), .dropna() handle missing values
 • .groupby().agg() for powerful aggregations
 • .apply(func) transforms columns with custom logic

Next: exercise_intro_to_pandas_basics.py
"""

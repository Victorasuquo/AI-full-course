"""
===========================================================
  📘 LESSON 9.3: DATA CLEANING & TRANSFORMATION
===========================================================
Week 9 · Day 3 · ~60 min · Intermediate
===========================================================

Learning Objectives:
  1. Identify and handle dirty data (duplicates, outliers, inconsistencies)
  2. Clean strings (strip, case, normalize)
  3. Parse and convert data types
  4. Merge/join datasets
  5. Reshape data (pivot, melt, stack)
  6. Build a reusable data cleaning pipeline
"""

import re
import statistics
from collections import Counter

# ─── 1. IDENTIFYING DIRTY DATA ─────────────────

print("=== Example 1: Spotting data problems ===")

raw_records = [
    {"name": "  Alice  ", "age": "28", "email": "ALICE@EXAMPLE.COM", "city": "new york"},
    {"name": "Bob", "age": "34", "email": "bob@example.com", "city": "New York"},
    {"name": "bob", "age": "34", "email": "bob@example.com", "city": "new york"},  # duplicate
    {"name": "Charlie", "age": "N/A", "email": "charlie@", "city": "LA"},
    {"name": "", "age": "29", "email": "diana@test.com", "city": "Chicago"},
    {"name": "Eve", "age": "-5", "email": "eve@example.com", "city": "San Francisco"},
    {"name": "Frank", "age": "250", "email": "frank@example.com", "city": "SF"},
]

# Check for issues
issues = []
for i, rec in enumerate(raw_records):
    if not rec["name"].strip():
        issues.append(f"Row {i}: empty name")
    if rec["age"] in ("N/A", "", None):
        issues.append(f"Row {i}: missing age")
    elif rec["age"].lstrip("-").isdigit():
        age = int(rec["age"])
        if age < 0 or age > 150:
            issues.append(f"Row {i}: invalid age ({age})")
    if "@" in rec["email"] and "." not in rec["email"].split("@")[-1]:
        issues.append(f"Row {i}: invalid email ({rec['email']})")

print(f"Found {len(issues)} issues:")
for issue in issues:
    print(f"  ⚠️  {issue}")


# ─── 2. STRING CLEANING ────────────────────────

print("\n=== Example 2: Cleaning strings ===")

def clean_string(s):
    """Standardize a string: strip, title case, normalize spaces."""
    if not s:
        return ""
    s = s.strip()
    s = re.sub(r"\s+", " ", s)  # collapse whitespace
    return s.title()

def clean_email(email):
    """Normalize email: lowercase, strip, validate."""
    email = email.strip().lower()
    if "@" in email and "." in email.split("@")[-1]:
        return email
    return None

def normalize_city(city):
    """Normalize city names using a mapping."""
    city_map = {
        "new york": "New York",
        "nyc": "New York",
        "ny": "New York",
        "la": "Los Angeles",
        "sf": "San Francisco",
        "san francisco": "San Francisco",
        "chicago": "Chicago",
    }
    return city_map.get(city.lower().strip(), city.strip().title())

for rec in raw_records[:3]:
    print(f"  '{rec['name']}' → '{clean_string(rec['name'])}'")
    print(f"  '{rec['city']}' → '{normalize_city(rec['city'])}'")
    print(f"  '{rec['email']}' → '{clean_email(rec['email'])}'")
    print()


# ─── 3. TYPE CONVERSION & VALIDATION ──────────

print("=== Example 3: Type conversion ===")

def safe_int(value, default=None):
    """Convert to int safely."""
    if value is None:
        return default
    try:
        return int(value)
    except (ValueError, TypeError):
        return default

def safe_float(value, default=None):
    """Convert to float, handling common formats."""
    if value is None:
        return default
    if isinstance(value, str):
        value = value.strip().replace(",", "").replace("$", "")
    try:
        return float(value)
    except (ValueError, TypeError):
        return default

# Demo conversions
test_values = ["42", "3.14", "N/A", "", "$1,234.56", "-5", "abc", None]
for v in test_values:
    print(f"  '{v}' → int={safe_int(v, 'X')}, float={safe_float(v, 'X')}")


# ─── 4. DUPLICATE DETECTION & REMOVAL ─────────

print("\n=== Example 4: Handling duplicates ===")

def find_duplicates(records, key_fields):
    """Find duplicate records based on key fields."""
    seen = {}
    duplicates = []
    
    for i, rec in enumerate(records):
        key = tuple(str(rec.get(f, "")).lower().strip() for f in key_fields)
        if key in seen:
            duplicates.append((i, seen[key], key))
        else:
            seen[key] = i
    
    return duplicates

def deduplicate(records, key_fields, strategy="first"):
    """Remove duplicates, keeping first or last occurrence."""
    seen = {}
    result = []
    
    for rec in records:
        key = tuple(str(rec.get(f, "")).lower().strip() for f in key_fields)
        if key not in seen:
            seen[key] = rec
            result.append(rec)
        elif strategy == "last":
            # Replace previous occurrence
            for j, r in enumerate(result):
                rkey = tuple(str(r.get(f, "")).lower().strip() for f in key_fields)
                if rkey == key:
                    result[j] = rec
                    break
    
    return result

dupes = find_duplicates(raw_records, ["name", "email"])
print(f"Found {len(dupes)} duplicates:")
for idx, orig, key in dupes:
    print(f"  Row {idx} duplicates row {orig}: {key}")

cleaned = deduplicate(raw_records, ["name", "email"])
print(f"After dedup: {len(raw_records)} → {len(cleaned)} records")


# ─── 5. OUTLIER DETECTION ─────────────────────

print("\n=== Example 5: Outlier detection ===")

def detect_outliers_iqr(values, multiplier=1.5):
    """Detect outliers using IQR method."""
    sorted_vals = sorted(values)
    n = len(sorted_vals)
    q1 = sorted_vals[n // 4]
    q3 = sorted_vals[3 * n // 4]
    iqr = q3 - q1
    lower = q1 - multiplier * iqr
    upper = q3 + multiplier * iqr
    
    outliers = [(i, v) for i, v in enumerate(values) if v < lower or v > upper]
    return outliers, lower, upper

def detect_outliers_zscore(values, threshold=2.0):
    """Detect outliers using Z-score method."""
    mean = statistics.mean(values)
    std = statistics.stdev(values)
    if std == 0:
        return []
    
    outliers = []
    for i, v in enumerate(values):
        z = abs((v - mean) / std)
        if z > threshold:
            outliers.append((i, v, z))
    return outliers

salaries = [45000, 52000, 48000, 55000, 51000, 49000, 200000, 47000, 53000, 5000]
print(f"Data: {salaries}")

iqr_outliers, lower, upper = detect_outliers_iqr(salaries)
print(f"\nIQR method (bounds: {lower:.0f} – {upper:.0f}):")
for idx, val in iqr_outliers:
    print(f"  Index {idx}: {val}")

z_outliers = detect_outliers_zscore(salaries)
print(f"\nZ-score method:")
for idx, val, z in z_outliers:
    print(f"  Index {idx}: {val} (z={z:.2f})")


# ─── 6. DATA CLEANING PIPELINE ────────────────

print("\n=== Example 6: Complete cleaning pipeline ===")

class DataCleaner:
    """Reusable data cleaning pipeline."""
    
    def __init__(self, records):
        self.records = [dict(r) for r in records]  # deep copy
        self.log = []
    
    def strip_strings(self, fields=None):
        """Strip whitespace from string fields."""
        count = 0
        for rec in self.records:
            for key in (fields or rec.keys()):
                if key in rec and isinstance(rec[key], str):
                    cleaned = rec[key].strip()
                    if cleaned != rec[key]:
                        count += 1
                    rec[key] = cleaned
        self.log.append(f"Stripped {count} values")
        return self
    
    def normalize_case(self, fields, case="lower"):
        """Normalize string case."""
        for rec in self.records:
            for f in fields:
                if f in rec and isinstance(rec[f], str):
                    if case == "lower":
                        rec[f] = rec[f].lower()
                    elif case == "upper":
                        rec[f] = rec[f].upper()
                    elif case == "title":
                        rec[f] = rec[f].title()
        self.log.append(f"Normalized {fields} to {case}")
        return self
    
    def fill_missing(self, field, value):
        """Fill empty/None values with a default."""
        count = 0
        for rec in self.records:
            if not rec.get(field):
                rec[field] = value
                count += 1
        self.log.append(f"Filled {count} missing '{field}' values")
        return self
    
    def convert_type(self, field, converter, default=None):
        """Convert a field to a new type."""
        for rec in self.records:
            try:
                rec[field] = converter(rec[field])
            except (ValueError, TypeError):
                rec[field] = default
        self.log.append(f"Converted '{field}' type")
        return self
    
    def remove_duplicates(self, key_fields):
        """Remove duplicate records."""
        before = len(self.records)
        self.records = deduplicate(self.records, key_fields)
        removed = before - len(self.records)
        self.log.append(f"Removed {removed} duplicates")
        return self
    
    def filter_rows(self, predicate):
        """Keep only rows matching predicate."""
        before = len(self.records)
        self.records = [r for r in self.records if predicate(r)]
        removed = before - len(self.records)
        self.log.append(f"Filtered out {removed} rows")
        return self
    
    def result(self):
        """Return cleaned records and log."""
        return self.records, self.log

# Use the pipeline
cleaned_data, log = (
    DataCleaner(raw_records)
    .strip_strings()
    .normalize_case(["email"], "lower")
    .normalize_case(["name"], "title")
    .fill_missing("name", "Unknown")
    .convert_type("age", int, default=None)
    .remove_duplicates(["name", "email"])
    .filter_rows(lambda r: r.get("age") is not None and 0 <= r["age"] <= 150)
    .result()
)

print("Cleaning log:")
for entry in log:
    print(f"  📝 {entry}")

print(f"\nCleaned records ({len(cleaned_data)}):")
for rec in cleaned_data:
    print(f"  {rec}")


# ─── KEY TAKEAWAYS ──────────────────────────────
"""
📌 KEY TAKEAWAYS:
 • Always inspect data first: nulls, types, duplicates, outliers
 • Clean strings: strip, normalize case, fix whitespace
 • safe_int/safe_float prevent crashes on bad data
 • Detect duplicates with key fields, choose first/last strategy
 • IQR & Z-score methods catch statistical outliers
 • Chain cleaning steps in a pipeline (fluent interface)
 • Keep a log of all transformations for reproducibility

Next: exercise_data_cleaning_and_transformation.py
"""

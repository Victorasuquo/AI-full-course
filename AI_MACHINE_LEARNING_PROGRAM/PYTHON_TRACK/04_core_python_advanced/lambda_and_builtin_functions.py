"""
===========================================================
📘 LESSON 4.2: LAMBDA & BUILT-IN FUNCTIONS
===========================================================
Week 4 | Day 1 | Estimated Time: 45-55 minutes
Level: Intermediate
===========================================================

🎯 LEARNING OBJECTIVES:
    1. Write concise lambda expressions
    2. Master map(), filter(), sorted() with key functions
    3. Use all(), any(), zip(), enumerate() effectively
    4. Apply itertools for advanced iteration
    5. Know when lambda is appropriate vs a named function

📚 THEORY:
    LAMBDA SYNTAX:
    ─────────────────────────────────────────────
    lambda parameters: expression
    
    - Anonymous (unnamed) function
    - Single expression only (no statements)
    - Returns the expression result automatically
    - Best for short, throwaway functions
===========================================================
"""

# =========================================================
# 📝 EXAMPLE 1: Lambda Basics
# =========================================================
print("=== Lambda Basics ===")

# Lambda vs regular function
square = lambda x: x ** 2
# Equivalent to:
# def square(x): return x ** 2

print(f"square(5) = {square(5)}")

# Multi-parameter lambda
add = lambda a, b: a + b
full_name = lambda first, last: f"{first} {last}"

print(f"add(3, 7) = {add(3, 7)}")
print(f"full_name('John', 'Doe') = {full_name('John', 'Doe')}")

# Conditional lambda
grade = lambda score: "Pass" if score >= 60 else "Fail"
print(f"grade(75) = {grade(75)}")
print(f"grade(45) = {grade(45)}")

# =========================================================
# 📝 EXAMPLE 2: map() and filter()
# =========================================================
print("\n=== map() & filter() ===")

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# map — apply function to each element
doubled = list(map(lambda x: x * 2, numbers))
print(f"Doubled: {doubled}")

# Equivalent list comprehension (often preferred)
doubled_lc = [x * 2 for x in numbers]

# filter — keep elements where function returns True
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Evens: {evens}")

# Chaining map and filter
result = list(map(lambda x: x ** 2, filter(lambda x: x % 2 != 0, numbers)))
print(f"Odd numbers squared: {result}")

# map with multiple iterables
names = ["alice", "bob", "charlie"]
ages = [25, 30, 35]
profiles = list(map(lambda n, a: f"{n.title()} ({a})", names, ages))
print(f"Profiles: {profiles}")

# =========================================================
# 📝 EXAMPLE 3: sorted() with key Functions
# =========================================================
print("\n=== sorted() with key ===")

# Sort strings by length
words = ["banana", "pie", "apple", "kiwi", "strawberry"]
by_length = sorted(words, key=lambda w: len(w))
print(f"By length: {by_length}")

# Sort by last character
by_last = sorted(words, key=lambda w: w[-1])
print(f"By last char: {by_last}")

# Sort complex data
students = [
    {"name": "Alice", "gpa": 3.8, "age": 22},
    {"name": "Bob", "gpa": 3.2, "age": 20},
    {"name": "Charlie", "gpa": 3.9, "age": 21},
    {"name": "Diana", "gpa": 3.5, "age": 23},
]

by_gpa = sorted(students, key=lambda s: s["gpa"], reverse=True)
print(f"\nBy GPA (desc):")
for s in by_gpa:
    print(f"  {s['name']}: {s['gpa']}")

# Multi-level sort: by GPA desc, then name asc
by_multi = sorted(students, key=lambda s: (-s["gpa"], s["name"]))
print(f"\nBy GPA desc, name asc:")
for s in by_multi:
    print(f"  {s['name']}: {s['gpa']}")

# min/max with key
oldest = max(students, key=lambda s: s["age"])
print(f"\nOldest: {oldest['name']} ({oldest['age']})")

# =========================================================
# 📝 EXAMPLE 4: all(), any(), zip(), enumerate()
# =========================================================
print("\n=== all(), any(), zip(), enumerate() ===")

scores = [85, 92, 78, 95, 88]

# all — True if ALL elements are truthy
all_passing = all(s >= 70 for s in scores)
print(f"All passing (≥70): {all_passing}")

# any — True if ANY element is truthy
any_perfect = any(s == 100 for s in scores)
has_above_90 = any(s > 90 for s in scores)
print(f"Any perfect score: {any_perfect}")
print(f"Any above 90: {has_above_90}")

# Practical: validate all fields
user = {"name": "Alice", "email": "a@b.com", "age": 25}
all_filled = all(user.values())
print(f"\nAll fields filled: {all_filled}")

# zip — combine iterables
subjects = ["Math", "Science", "English"]
scores = [92, 88, 95]
grades = ["A", "B+", "A"]

report = dict(zip(subjects, scores))
print(f"\nReport: {report}")

# zip to create dict from two lists
keys = ["name", "age", "city"]
values = ["Alice", 25, "NYC"]
person = dict(zip(keys, values))
print(f"Person: {person}")

# enumerate with custom start
print("\nTop Scores:")
for rank, (name, score) in enumerate(zip(["Alice", "Bob", "Charlie"], [95, 88, 92]), 1):
    print(f"  #{rank}: {name} — {score}")

# =========================================================
# 📝 EXAMPLE 5: itertools Essentials
# =========================================================
print("\n=== itertools ===")

import itertools

# chain — combine multiple iterables
list1 = [1, 2, 3]
list2 = [4, 5, 6]
list3 = [7, 8, 9]
combined = list(itertools.chain(list1, list2, list3))
print(f"chain: {combined}")

# groupby — group consecutive elements
data = [
    ("fruit", "apple"), ("fruit", "banana"),
    ("veggie", "carrot"), ("veggie", "broccoli"),
    ("fruit", "cherry"),
]
# Note: groupby requires data sorted by key
sorted_data = sorted(data, key=lambda x: x[0])
for key, group in itertools.groupby(sorted_data, key=lambda x: x[0]):
    items = [item[1] for item in group]
    print(f"  {key}: {items}")

# product — cartesian product
colors = ["red", "blue"]
sizes = ["S", "M", "L"]
combos = list(itertools.product(colors, sizes))
print(f"\nProduct: {combos}")

# combinations and permutations
items = ["A", "B", "C", "D"]
print(f"Combinations(2): {list(itertools.combinations(items, 2))}")
print(f"Permutations(2): {list(itertools.permutations(items, 2))}")

# accumulate — running totals
nums = [1, 2, 3, 4, 5]
running = list(itertools.accumulate(nums))
print(f"\nAccumulate: {running}")

# =========================================================
# 📝 EXAMPLE 6: When NOT to Use Lambda
# =========================================================
print("\n=== Lambda Best Practices ===")

# ✅ Good: simple, inline, throwaway
sorted_names = sorted(["bob", "Alice", "CHARLIE"], key=lambda s: s.lower())
print(f"Case-insensitive sort: {sorted_names}")

# ❌ Bad: complex lambda (use a named function instead)
# BAD:  key=lambda x: (x.split()[1], -int(x.split()[2]))
# GOOD:
def parse_record(record):
    """Parse and return sort key for a record."""
    parts = record.split()
    return parts[1], -int(parts[2])

records = ["ID Alice 95", "ID Bob 87", "ID Alice 92"]
sorted_records = sorted(records, key=parse_record)
print(f"Sorted records: {sorted_records}")

# ❌ Bad: assigning lambda to a variable for reuse
# BAD:  double = lambda x: x * 2
# GOOD: def double(x): return x * 2


# =========================================================
# ✏️  EXERCISE: exercise_lambda_and_builtin_functions.py
# =========================================================

# =========================================================
# 📋 ASSIGNMENT:
# =========================================================
"""
BUILD: Data Transformer Toolkit

Create functions using map, filter, sorted, and itertools:
  1. Sort employees by department, then salary
  2. Find all employees earning above department average
  3. Generate all possible team combinations (size 3)
  4. Create a pipeline: filter → transform → aggregate
"""

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. Lambda: anonymous, single-expression functions
2. map() transforms, filter() selects, sorted() orders
3. Use key= parameter for custom sorting
4. all() / any() for boolean aggregation
5. itertools: chain, groupby, product, combinations
6. List comprehensions often preferred over map/filter
7. Use named functions for complex logic, lambda for simple
"""

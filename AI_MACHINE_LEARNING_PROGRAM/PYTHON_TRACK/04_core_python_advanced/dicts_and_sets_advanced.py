"""
===========================================================
📘 LESSON 4.4: DICTIONARIES & SETS — ADVANCED
===========================================================
Week 4 | Day 2 | Estimated Time: 50-60 minutes
Level: Intermediate
===========================================================

🎯 LEARNING OBJECTIVES:
    1. Master dict methods (get, setdefault, update, pop)
    2. Use defaultdict, Counter, OrderedDict from collections
    3. Understand set operations (union, intersection, etc.)
    4. Build real-world data structures with dicts
    5. Optimize lookups with sets

📚 THEORY:
    DICT: key-value mapping, O(1) lookup
    SET:  unordered unique elements, O(1) membership
    
    collections module extras:
    ─────────────────────────────────────────────
    defaultdict  → auto-create missing keys
    Counter      → count occurrences
    OrderedDict  → remember insertion order
    ChainMap     → search multiple dicts
===========================================================
"""

# =========================================================
# 📝 EXAMPLE 1: Dict Methods Deep Dive
# =========================================================
print("=== Dict Methods ===")

user = {"name": "Alice", "age": 25, "city": "NYC"}

# get() — safe access with default
email = user.get("email", "not set")
print(f"Email: {email}")

# setdefault() — set only if key doesn't exist
user.setdefault("email", "alice@mail.com")
user.setdefault("name", "SHOULD NOT CHANGE")
print(f"After setdefault: {user}")

# update() — merge dicts
user.update({"age": 26, "phone": "555-1234"})
print(f"After update: {user}")

# pop() — remove and return
phone = user.pop("phone")
missing = user.pop("address", "N/A")
print(f"Popped phone: {phone}, missing: {missing}")

# Merge operator (Python 3.9+)
defaults = {"theme": "dark", "lang": "en", "font_size": 14}
overrides = {"theme": "light", "font_size": 16}
settings = defaults | overrides  # overrides win
print(f"Merged settings: {settings}")

# =========================================================
# 📝 EXAMPLE 2: collections.defaultdict & Counter
# =========================================================
print("\n=== defaultdict & Counter ===")

from collections import defaultdict, Counter

# defaultdict — auto-creates missing keys
word_index = defaultdict(list)
text = "the cat sat on the mat the cat in the hat"
for i, word in enumerate(text.split()):
    word_index[word].append(i)
print(f"Word index: {dict(word_index)}")

# Grouping with defaultdict
students = [
    ("Math", "Alice"), ("Science", "Bob"), ("Math", "Charlie"),
    ("Science", "Diana"), ("English", "Eve"), ("Math", "Frank"),
]
by_dept = defaultdict(list)
for dept, name in students:
    by_dept[dept].append(name)
print(f"\nBy department: {dict(by_dept)}")

# Counter — count anything
text = "mississippi"
letter_count = Counter(text)
print(f"\nCounter('{text}'): {letter_count}")
print(f"Most common 3: {letter_count.most_common(3)}")

# Counter arithmetic
inventory1 = Counter({"apples": 5, "oranges": 3, "bananas": 2})
inventory2 = Counter({"apples": 2, "oranges": 5, "grapes": 4})
combined = inventory1 + inventory2
difference = inventory1 - inventory2
print(f"\nCombined inventory: {combined}")
print(f"Difference: {difference}")

# =========================================================
# 📝 EXAMPLE 3: Set Operations
# =========================================================
print("\n=== Set Operations ===")

python_devs = {"Alice", "Bob", "Charlie", "Diana"}
js_devs = {"Bob", "Diana", "Eve", "Frank"}
rust_devs = {"Charlie", "Eve", "Grace"}

# Union — developers who know ANY language
all_devs = python_devs | js_devs | rust_devs
print(f"All devs: {all_devs}")

# Intersection — know BOTH Python AND JS
both_py_js = python_devs & js_devs
print(f"Python & JS: {both_py_js}")

# Difference — Python only (not JS)
py_only = python_devs - js_devs
print(f"Python only: {py_only}")

# Symmetric difference — one OR the other, not both
exclusive = python_devs ^ js_devs
print(f"Exclusive (py XOR js): {exclusive}")

# Subset / superset
frontend = {"HTML", "CSS", "JavaScript"}
web_basics = {"HTML", "CSS"}
print(f"\nweb_basics ⊂ frontend: {web_basics < frontend}")
print(f"frontend ⊃ web_basics: {frontend > web_basics}")

# Practical: find common interests
user1_interests = {"python", "music", "hiking", "cooking"}
user2_interests = {"python", "gaming", "hiking", "reading"}
common = user1_interests & user2_interests
unique_to_u1 = user1_interests - user2_interests
print(f"\nCommon interests: {common}")
print(f"Unique to user1: {unique_to_u1}")

# =========================================================
# 📝 EXAMPLE 4: Nested Dicts & Real Data Structures
# =========================================================
print("\n=== Nested Dicts ===")

# School database
school = {
    "CS101": {
        "name": "Intro to CS",
        "instructor": "Dr. Smith",
        "students": {
            "A001": {"name": "Alice", "grade": 92},
            "A002": {"name": "Bob", "grade": 85},
            "A003": {"name": "Charlie", "grade": 78},
        }
    },
    "MATH201": {
        "name": "Linear Algebra",
        "instructor": "Dr. Jones",
        "students": {
            "A001": {"name": "Alice", "grade": 88},
            "A004": {"name": "Diana", "grade": 95},
        }
    }
}

# Navigate nested structure
for code, course in school.items():
    avg = sum(s["grade"] for s in course["students"].values()) / len(course["students"])
    print(f"{code} ({course['name']}): avg={avg:.1f}")

# Find students in multiple courses
all_students = defaultdict(list)
for code, course in school.items():
    for sid in course["students"]:
        all_students[sid].append(code)

multi_course = {sid: courses for sid, courses in all_students.items() if len(courses) > 1}
print(f"\nStudents in multiple courses: {multi_course}")

# =========================================================
# 📝 EXAMPLE 5: Dict as Cache / Lookup Table
# =========================================================
print("\n=== Dict as Cache ===")

# Memoization cache
def fibonacci_cached(n, cache={}):
    """Fibonacci with dict cache."""
    if n in cache:
        return cache[n]
    if n < 2:
        return n
    cache[n] = fibonacci_cached(n-1, cache) + fibonacci_cached(n-2, cache)
    return cache[n]

import time
start = time.time()
result = fibonacci_cached(100)
elapsed = time.time() - start
print(f"fib(100) = {result} ({elapsed:.6f}s)")

# Lookup table for computation
roman_values = {
    'I': 1, 'V': 5, 'X': 10, 'L': 50,
    'C': 100, 'D': 500, 'M': 1000
}

def roman_to_int(roman):
    """Convert Roman numeral to integer using lookup."""
    total = 0
    for i, char in enumerate(roman):
        value = roman_values[char]
        # Subtractive notation: IV=4, IX=9, etc.
        if i + 1 < len(roman) and value < roman_values[roman[i+1]]:
            total -= value
        else:
            total += value
    return total

tests = ["III", "IV", "IX", "XLII", "MCMXCIV"]
for r in tests:
    print(f"  {r} = {roman_to_int(r)}")

# =========================================================
# 📝 EXAMPLE 6: Set-Based Algorithms
# =========================================================
print("\n=== Set Algorithms ===")

# Two-sum problem (find pairs that sum to target)
def two_sum(numbers, target):
    """Find all unique pairs summing to target. O(n) with set."""
    seen = set()
    pairs = set()
    for num in numbers:
        complement = target - num
        if complement in seen:
            pair = (min(num, complement), max(num, complement))
            pairs.add(pair)
        seen.add(num)
    return pairs

nums = [2, 7, 11, 15, 1, 8, 3, 6]
print(f"Pairs summing to 9: {two_sum(nums, 9)}")

# Find duplicates in O(n)
def find_duplicates(items):
    """Find duplicates using set."""
    seen = set()
    dupes = set()
    for item in items:
        if item in seen:
            dupes.add(item)
        seen.add(item)
    return dupes

data = [1, 3, 5, 3, 7, 1, 9, 5, 5]
print(f"Duplicates: {find_duplicates(data)}")


# =========================================================
# ✏️  EXERCISE: exercise_dicts_and_sets_advanced.py
# =========================================================

# =========================================================
# 📋 ASSIGNMENT:
# =========================================================
"""
BUILD: Inventory Management System

Using dicts, defaultdict, Counter, and sets:
  - Track products: name, category, price, stock, tags
  - add/remove/update products
  - Search by tag (set intersection)
  - Stock alerts (low stock report)
  - Sales analytics with Counter
  - Category summaries with defaultdict
"""

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. dict.get() for safe access; setdefault() for lazy init
2. defaultdict auto-creates values for missing keys
3. Counter counts occurrences and supports arithmetic
4. Set operations: | (union), & (intersection), - (difference)
5. Sets provide O(1) membership testing
6. Nested dicts model complex data; use defaultdict for building
7. Dicts as caches give huge performance wins (memoization)
"""

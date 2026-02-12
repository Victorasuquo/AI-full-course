"""
===========================================================
📘 LESSON 2.5: TUPLES AND RANGES
===========================================================
Week 2 | Day 3 | Estimated Time: 45-55 minutes
Level: Beginner
===========================================================

🎯 LEARNING OBJECTIVES:
    1. Understand tuples as immutable sequences
    2. Master tuple packing and unpacking
    3. Know when to use tuples vs lists
    4. Use range() for generating number sequences
    5. Apply range() in for loops and list creation

📚 THEORY:
    TUPLES — Immutable Sequences
    ─────────────────────────────────────────────
    A tuple is an ordered, IMMUTABLE sequence.
    Like a list, but you CANNOT change it after creation.
    
    Syntax: my_tuple = (1, 2, 3)  or  my_tuple = 1, 2, 3
    
    WHY USE TUPLES?
    - Faster than lists (less memory overhead)
    - Safe from accidental modification
    - Can be dictionary keys (lists cannot!)
    - Signal intent: "this data should not change"
    - Used for function return values
    
    TUPLE vs LIST:
    ─────────────────────────────────────────────
    Tuple: immutable, (), faster, hashable, for fixed data
    List:  mutable, [], flexible, not hashable, for collections

    RANGE — Lazy Number Sequences
    ─────────────────────────────────────────────
    range(stop)             → 0, 1, 2, ..., stop-1
    range(start, stop)      → start, start+1, ..., stop-1
    range(start, stop, step)→ start, start+step, ..., < stop
    
    range() is LAZY: it generates numbers on demand,
    doesn't store them all in memory. Very efficient!
===========================================================
"""

# =========================================================
# 📝 EXAMPLE 1: Creating Tuples
# =========================================================
print("=== Creating Tuples ===")

# Different ways to create tuples
coordinates = (10, 20)
rgb_color = (255, 128, 0)
mixed = (1, "hello", 3.14, True)
empty = ()
single = (42,)      # Note the comma! (42) is just an int

print(f"Coordinates: {coordinates}")
print(f"RGB Color:   {rgb_color}")
print(f"Mixed:       {mixed}")
print(f"Single:      {single}, type: {type(single).__name__}")
print(f"Without comma: {type((42)).__name__}")  # int, not tuple!

# Tuple packing (parentheses optional)
point = 5, 10, 15   # Same as (5, 10, 15)
print(f"\nPacked: {point}, type: {type(point).__name__}")

# Create from other iterables
from_list = tuple([1, 2, 3])
from_string = tuple("Python")
from_range = tuple(range(5))
print(f"From list:   {from_list}")
print(f"From string: {from_string}")
print(f"From range:  {from_range}")

# =========================================================
# 📝 EXAMPLE 2: Accessing Tuple Elements
# =========================================================
print("\n=== Accessing Elements ===")

months = ("Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")

print(f"First month:  {months[0]}")      # Jan
print(f"Last month:   {months[-1]}")     # Dec
print(f"Q1 months:    {months[:3]}")     # ('Jan', 'Feb', 'Mar')
print(f"Summer:       {months[5:8]}")    # ('Jun', 'Jul', 'Aug')
print(f"Every 3rd:    {months[::3]}")    # ('Jan', 'Apr', 'Jul', 'Oct')
print(f"Length:       {len(months)}")     # 12
print(f"'Mar' in months: {'Mar' in months}")  # True

# Tuple methods (only 2!)
numbers = (3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5)
print(f"\ncount(5): {numbers.count(5)}")   # 3
print(f"index(9): {numbers.index(9)}")     # 5

# =========================================================
# 📝 EXAMPLE 3: Tuple Unpacking (VERY Pythonic!)
# =========================================================
print("\n=== Tuple Unpacking ===")

# Basic unpacking — assign tuple elements to variables
point = (10, 20, 30)
x, y, z = point
print(f"Point: {point} → x={x}, y={y}, z={z}")

# Swap variables elegantly
a, b = 1, 2
print(f"\nBefore swap: a={a}, b={b}")
a, b = b, a
print(f"After swap:  a={a}, b={b}")

# Unpacking with * (star) — collect remaining items
first, *middle, last = [1, 2, 3, 4, 5]
print(f"\nfirst={first}, middle={middle}, last={last}")
# first=1, middle=[2, 3, 4], last=5

head, *tail = [10, 20, 30, 40]
print(f"head={head}, tail={tail}")

# Unpacking in loops
students = [("Alice", 92), ("Bob", 78), ("Charlie", 95)]
print("\nStudent Scores:")
for name, score in students:
    status = "Pass" if score >= 80 else "Fail"
    print(f"  {name}: {score} ({status})")

# Function returning multiple values (as tuple)
def min_max_avg(numbers):
    """Return min, max, and average of a list."""
    return min(numbers), max(numbers), sum(numbers) / len(numbers)

scores = [85, 92, 78, 95, 88]
lo, hi, avg = min_max_avg(scores)
print(f"\nScores: {scores}")
print(f"Min: {lo}, Max: {hi}, Avg: {avg:.1f}")

# =========================================================
# 📝 EXAMPLE 4: Tuples as Dictionary Keys & Immutability
# =========================================================
print("\n=== Tuples as Dict Keys ===")

# Tuples CAN be dictionary keys (lists cannot!)
# Great for coordinate-based lookups
grid = {
    (0, 0): "Start",
    (0, 1): "Wall",
    (1, 0): "Path",
    (1, 1): "Treasure",
}

for coord, value in grid.items():
    print(f"  {coord} → {value}")

# Immutability demo
point = (10, 20)
# point[0] = 15   # ❌ TypeError: tuples are immutable!

# But if a tuple contains a mutable object...
tricky = ([1, 2], [3, 4])
tricky[0].append(99)   # The LIST inside can change!
print(f"\nTricky tuple: {tricky}")  # ([1, 2, 99], [3, 4])

# =========================================================
# 📝 EXAMPLE 5: Named Tuples (Readable Tuples)
# =========================================================
print("\n=== Named Tuples ===")

from collections import namedtuple

# Define a named tuple type
Student = namedtuple("Student", ["name", "age", "gpa", "major"])

# Create instances
alice = Student("Alice", 20, 3.9, "Computer Science")
bob = Student(name="Bob", age=22, gpa=3.5, major="Math")

# Access by name (readable!) or index
print(f"Name: {alice.name}, GPA: {alice.gpa}")
print(f"Also: {alice[0]}, GPA: {alice[2]}")

# Still a tuple — immutable and iterable
print(f"Type: {type(alice).__name__}")
print(f"As tuple: {tuple(alice)}")
print(f"As dict:  {alice._asdict()}")

# Replace values (creates new named tuple)
alice_updated = alice._replace(gpa=4.0)
print(f"Updated GPA: {alice_updated}")

# =========================================================
# 📝 EXAMPLE 6: range() Basics
# =========================================================
print("\n=== range() Function ===")

# range(stop) — 0 to stop-1
print(f"range(5):       {list(range(5))}")        # [0,1,2,3,4]

# range(start, stop) — start to stop-1
print(f"range(1, 6):    {list(range(1, 6))}")     # [1,2,3,4,5]

# range(start, stop, step)
print(f"range(0,10,2):  {list(range(0, 10, 2))}")  # [0,2,4,6,8]
print(f"range(10,0,-1): {list(range(10, 0, -1))}") # [10,9,...,1]
print(f"range(0,50,10): {list(range(0, 50, 10))}")  # [0,10,20,30,40]

# range() is lazy — very memory efficient
r = range(1_000_000)
print(f"\nrange(1M) size in memory: {r.__sizeof__()} bytes")
# vs list(range(1M)) would be millions of bytes!

# Properties of range
r = range(1, 10, 2)
print(f"\nrange(1,10,2): start={r.start}, stop={r.stop}, step={r.step}")
print(f"Length: {len(r)}")
print(f"5 in range: {5 in r}")
print(f"6 in range: {6 in r}")

# =========================================================
# 📝 EXAMPLE 7: range() in Loops (Most Common Usage)
# =========================================================
print("\n=== range() in Loops ===")

# Count from 1 to 5
print("Counting:")
for i in range(1, 6):
    print(f"  {i}", end=" ")
print()

# Iterate with index
fruits = ["apple", "banana", "cherry", "date"]
print("\nFruits with index:")
for i in range(len(fruits)):
    print(f"  [{i}] {fruits[i]}")

# Better way — enumerate() (preview!)
print("\nWith enumerate:")
for i, fruit in enumerate(fruits, start=1):
    print(f"  {i}. {fruit}")

# Multiplication table
print("\nMultiplication Table (1-5):")
print("    ", end="")
for i in range(1, 6):
    print(f"{i:4}", end="")
print()
print("   " + "─" * 20)
for i in range(1, 6):
    print(f"{i:2} │", end="")
    for j in range(1, 6):
        print(f"{i*j:4}", end="")
    print()

# Sum of first N natural numbers
n = 100
total = sum(range(1, n + 1))
print(f"\nSum of 1 to {n}: {total}")  # 5050 (Gauss's formula: n*(n+1)/2)

# =========================================================
# 📝 EXAMPLE 8: Practical Tuple & Range Patterns
# =========================================================
print("\n=== Practical Patterns ===")

# Pattern 1: Multiple return values
def analyze_text(text):
    """Return word count, char count, and unique words."""
    words = text.lower().split()
    return len(words), len(text), len(set(words))

w, c, u = analyze_text("the quick brown fox jumps over the lazy dog")
print(f"Words: {w}, Chars: {c}, Unique: {u}")

# Pattern 2: Tuple comparison (lexicographic)
print(f"\n(1,2,3) < (1,2,4): {(1,2,3) < (1,2,4)}")  # True
print(f"(1,2) < (1,2,0):   {(1,2) < (1,2,0)}")      # True (shorter)

# Pattern 3: Zip with range for indexed pairs
names = ["Alice", "Bob", "Charlie"]
scores = [95, 87, 92]
for rank, (name, score) in enumerate(zip(names, scores), 1):
    print(f"  #{rank}: {name} — {score}")


# =========================================================
# ✏️  EXERCISE (Complete in exercise_tuples_and_ranges.py):
# =========================================================
"""
1. Store 3D coordinates as tuples and calculate distance
2. Unpack student records and compute statistics
3. Generate a range-based pattern (triangle of numbers)
4. Build a simple coordinate calculator
"""

# =========================================================
# 📋 ASSIGNMENT:
# =========================================================
"""
BUILD: Coordinate Distance Calculator

Features:
  - Store points as named tuples (x, y, z)
  - Calculate distance between any two points
  - Find the closest and farthest pair of points
  - Calculate centroid of all points
  - Display results in a formatted table
  - Use range() to generate test points
"""

# =========================================================
# ✅ CHECKLIST:
# =========================================================
"""
□ Can create tuples (with and without parentheses)
□ Remembers the single-element tuple comma: (42,)
□ Masters tuple unpacking with * operator
□ Uses named tuples for readable code
□ Understands range(stop), range(start,stop), range(start,stop,step)
□ Uses range() effectively in for loops
□ Knows when to use tuple vs list
"""

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. Tuples are immutable sequences — (1, 2, 3)
2. Single-element tuple needs a comma: (42,) not (42)
3. Tuple unpacking: x, y, z = (1, 2, 3)
4. Star unpacking: first, *rest = [1, 2, 3, 4]
5. Named tuples add readability: Point(x=1, y=2)
6. range() is lazy — generates numbers on demand
7. range(start, stop, step) — stop is EXCLUSIVE
8. Tuples can be dict keys; lists cannot
"""

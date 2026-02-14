"""
===========================================================
📘 LESSON 3.4: FOR LOOPS & ITERATION
===========================================================
Week 3 | Day 2 | Estimated Time: 50-60 minutes
Level: Beginner
===========================================================

🎯 LEARNING OBJECTIVES:
    1. Master for loop syntax with sequences
    2. Use range(), enumerate(), zip(), reversed()
    3. Understand nested loops and loop patterns
    4. Build practical iteration solutions
    5. Know when to use for vs while

📚 THEORY:
    FOR LOOP STRUCTURE:
    ─────────────────────────────────────────────
    for variable in iterable:
        body
    else:
        runs_if_no_break
    
    BUILT-IN ITERATION TOOLS:
    ─────────────────────────────────────────────
    range(stop)           → 0, 1, 2, ..., stop-1
    range(start, stop)    → start, ..., stop-1
    range(start, stop, step) → with custom step
    enumerate(iterable)   → (index, value) pairs
    zip(iter1, iter2)     → parallel iteration
    reversed(sequence)    → iterate backwards
    sorted(iterable)      → iterate in sorted order
===========================================================
"""

# =========================================================
# 📝 EXAMPLE 1: Basic For Loops
# =========================================================
print("=== Basic For Loops ===")

# Iterate over a list
fruits = ["apple", "banana", "cherry", "date"]
for fruit in fruits:
    print(f"  🍎 {fruit}")

# Iterate over a string
print("\nCharacters in 'Python':")
for char in "Python":
    print(f"  [{char}]", end=" ")
print()

# Iterate over a dictionary
student = {"name": "Alice", "age": 20, "grade": "A"}
print("\nStudent info:")
for key, value in student.items():
    print(f"  {key}: {value}")

# =========================================================
# 📝 EXAMPLE 2: range() Mastery
# =========================================================
print("\n=== range() ===")

# range(stop) — 0 to stop-1
print("range(5):", list(range(5)))

# range(start, stop)
print("range(2, 8):", list(range(2, 8)))

# range(start, stop, step)
print("range(0, 20, 3):", list(range(0, 20, 3)))

# Countdown
print("range(10, 0, -2):", list(range(10, 0, -2)))

# Multiplication table for 7
print("\n7 × table:")
for i in range(1, 11):
    print(f"  7 × {i} = {7 * i}")

# =========================================================
# 📝 EXAMPLE 3: enumerate() and zip()
# =========================================================
print("\n=== enumerate() & zip() ===")

# enumerate — get index and value
languages = ["Python", "JavaScript", "Rust", "Go"]
print("Languages (with index):")
for idx, lang in enumerate(languages, start=1):
    print(f"  {idx}. {lang}")

# zip — parallel iteration
names = ["Alice", "Bob", "Charlie"]
scores = [95, 87, 92]
grades = ["A", "B+", "A-"]

print("\nStudent Results:")
for name, score, grade in zip(names, scores, grades):
    print(f"  {name}: {score} ({grade})")

# zip stops at shortest — use itertools.zip_longest for longest
print(f"\nzip lengths differ: {list(zip([1,2,3], ['a','b']))}")

# =========================================================
# 📝 EXAMPLE 4: Nested Loops & Patterns
# =========================================================
print("\n=== Nested Loops ===")

# Multiplication table
print("Multiplication Table (1-5):")
print("     ", end="")
for j in range(1, 6):
    print(f"{j:4}", end="")
print("\n    " + "─" * 20)

for i in range(1, 6):
    print(f"  {i} |", end="")
    for j in range(1, 6):
        print(f"{i*j:4}", end="")
    print()

# Triangle pattern
print("\nRight Triangle:")
for i in range(1, 6):
    print("  " + "* " * i)

# Diamond pattern
n = 5
print("Diamond:")
for i in range(1, n + 1):
    print(" " * (n - i) + "* " * i)
for i in range(n - 1, 0, -1):
    print(" " * (n - i) + "* " * i)

# =========================================================
# 📝 EXAMPLE 5: For-Else and Loop Control
# =========================================================
print("\n=== For-Else ===")

# for-else: else runs when loop completes WITHOUT break
def is_prime(n):
    """Check if n is prime using for-else."""
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False     # Not prime → else won't run
    else:
        return True          # Completed loop → prime!

primes = [n for n in range(2, 50) if is_prime(n)]
print(f"Primes under 50: {primes}")

# Practical: Search with for-else
def find_first_negative(numbers):
    """Find first negative number or report none found."""
    for i, num in enumerate(numbers):
        if num < 0:
            return f"First negative: {num} at index {i}"
    else:
        return "No negative numbers found!"

print(find_first_negative([3, 7, 2, -4, 8]))
print(find_first_negative([3, 7, 2, 4, 8]))

# =========================================================
# 📝 EXAMPLE 6: Practical Loop Patterns
# =========================================================
print("\n=== Practical Patterns ===")

# 1. Flatten a nested list
nested = [[1, 2, 3], [4, 5], [6, 7, 8, 9]]
flat = []
for sublist in nested:
    for item in sublist:
        flat.append(item)
print(f"Flattened: {flat}")

# 2. Count character frequency
text = "mississippi"
freq = {}
for char in text:
    freq[char] = freq.get(char, 0) + 1
print(f"\nChar frequency in '{text}': {freq}")

# 3. Running total / cumulative sum
data = [10, 20, 30, 40, 50]
running = []
total = 0
for val in data:
    total += val
    running.append(total)
print(f"Running totals: {running}")

# 4. Group items by category
items = [
    ("apple", "fruit"), ("carrot", "vegetable"),
    ("banana", "fruit"), ("broccoli", "vegetable"),
    ("cherry", "fruit"), ("celery", "vegetable"),
]
groups = {}
for name, category in items:
    if category not in groups:
        groups[category] = []
    groups[category].append(name)
print(f"\nGrouped: {groups}")

# 5. Transpose a matrix
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]
transposed = []
for col in range(len(matrix[0])):
    new_row = []
    for row in range(len(matrix)):
        new_row.append(matrix[row][col])
    transposed.append(new_row)
print(f"\nOriginal:   {matrix}")
print(f"Transposed: {transposed}")

# =========================================================
# 📝 EXAMPLE 7: Performance Tips
# =========================================================
print("\n=== Performance Tips ===")

# ✅ Use 'in' for membership checks (O(1) for sets)
big_set = set(range(100000))
big_list = list(range(100000))

import time

start = time.time()
for _ in range(1000):
    99999 in big_set
set_time = time.time() - start

start = time.time()
for _ in range(1000):
    99999 in big_list
list_time = time.time() - start

print(f"Set lookup:  {set_time:.6f}s")
print(f"List lookup: {list_time:.6f}s")
print(f"Set is ~{list_time/set_time:.0f}x faster!")


# =========================================================
# ✏️  EXERCISE (Complete in exercise_for_loops_and_iteration.py):
# =========================================================
"""
1. Build a gradebook analyzer with nested loops
2. Create ASCII art patterns using nested for loops
3. Implement matrix operations (add, multiply)
"""

# =========================================================
# 📋 ASSIGNMENT:
# =========================================================
"""
BUILD: Text Analyzer

Read a multi-line text and produce:
  - Word count, character count, sentence count
  - Top 10 most frequent words
  - Average word length
  - Longest and shortest words
  - Word length distribution histogram (ASCII bar chart)
"""

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. for loops iterate over ANY iterable (list, str, dict, range)
2. range() generates number sequences efficiently
3. enumerate() gives index + value; zip() pairs iterables
4. Nested loops: outer × inner iterations (watch complexity)
5. for-else runs only when loop completes without break
6. Use sets for fast membership checking in loops
7. Build up results with accumulators (sum, list, dict)
"""

"""
===========================================================
📘 LESSON 4.3: LIST COMPREHENSIONS & MORE
===========================================================
Week 4 | Day 2 | Estimated Time: 45-55 minutes
Level: Intermediate
===========================================================

🎯 LEARNING OBJECTIVES:
    1. Master list comprehension syntax and patterns
    2. Use conditional filtering in comprehensions
    3. Build nested comprehensions for 2D data
    4. Apply dict and set comprehensions
    5. Use generator expressions for memory efficiency

📚 THEORY:
    COMPREHENSION SYNTAX:
    ─────────────────────────────────────────────
    [expression for item in iterable]
    [expression for item in iterable if condition]
    [expr for item in iter1 for sub in iter2]
    
    {key: value for item in iterable}   ← dict
    {expression for item in iterable}   ← set
    (expression for item in iterable)   ← generator
===========================================================
"""

# =========================================================
# 📝 EXAMPLE 1: List Comprehension Basics
# =========================================================
print("=== List Comprehension Basics ===")

# Simple transformation
squares = [x**2 for x in range(1, 11)]
print(f"Squares 1-10: {squares}")

# String manipulation
names = ["alice", "bob", "charlie", "diana"]
titled = [name.title() for name in names]
print(f"Titled: {titled}")

# Type conversion
str_nums = ["10", "20", "30", "40"]
int_nums = [int(s) for s in str_nums]
print(f"Converted: {int_nums}")

# With function calls
import math
roots = [round(math.sqrt(n), 2) for n in range(1, 11)]
print(f"Square roots: {roots}")

# =========================================================
# 📝 EXAMPLE 2: Conditional Comprehensions
# =========================================================
print("\n=== Conditional Filtering ===")

numbers = list(range(1, 21))

# Filter with if
evens = [n for n in numbers if n % 2 == 0]
print(f"Evens: {evens}")

# Filter + transform
even_squares = [n**2 for n in numbers if n % 2 == 0]
print(f"Even squares: {even_squares}")

# if-else (ternary in expression)
labels = ["even" if n % 2 == 0 else "odd" for n in range(1, 11)]
print(f"Labels: {labels}")

# Multiple conditions
fizzbuzz = [
    "FizzBuzz" if n % 15 == 0 else
    "Fizz" if n % 3 == 0 else
    "Buzz" if n % 5 == 0 else
    str(n)
    for n in range(1, 21)
]
print(f"FizzBuzz: {fizzbuzz}")

# Filter with complex condition
words = ["Python", "is", "an", "amazing", "language", "for", "AI"]
long_words = [w for w in words if len(w) > 3 and w[0].islower()]
print(f"Long lowercase words: {long_words}")

# =========================================================
# 📝 EXAMPLE 3: Nested Comprehensions
# =========================================================
print("\n=== Nested Comprehensions ===")

# Flatten a 2D list
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [num for row in matrix for num in row]
print(f"Flattened: {flat}")

# Create a 2D matrix
zeros = [[0 for _ in range(4)] for _ in range(3)]
print(f"3×4 zeros: {zeros}")

# Multiplication table
mult_table = [[i * j for j in range(1, 6)] for i in range(1, 6)]
print("Multiplication table:")
for row in mult_table:
    print(f"  {row}")

# Transpose a matrix
transposed = [[row[i] for row in matrix] for i in range(len(matrix[0]))]
print(f"\nOriginal:   {matrix}")
print(f"Transposed: {transposed}")

# Cartesian product
colors = ["red", "green", "blue"]
sizes = ["S", "M", "L"]
products = [(c, s) for c in colors for s in sizes]
print(f"\nAll combinations: {products}")

# =========================================================
# 📝 EXAMPLE 4: Dict & Set Comprehensions
# =========================================================
print("\n=== Dict & Set Comprehensions ===")

# Dict comprehension
names = ["Alice", "Bob", "Charlie", "Diana"]
name_lengths = {name: len(name) for name in names}
print(f"Name lengths: {name_lengths}")

# Swap keys and values
original = {"a": 1, "b": 2, "c": 3}
swapped = {v: k for k, v in original.items()}
print(f"Swapped: {swapped}")

# Filter dict
scores = {"Alice": 95, "Bob": 67, "Charlie": 82, "Diana": 91, "Eve": 58}
passing = {name: score for name, score in scores.items() if score >= 70}
print(f"Passing: {passing}")

# Word frequency counter
text = "the cat sat on the mat the cat"
word_freq = {word: text.split().count(word) for word in set(text.split())}
print(f"Word freq: {word_freq}")

# Set comprehension (unique values)
numbers = [1, 2, 2, 3, 3, 3, 4, 4, 5]
unique_squares = {n**2 for n in numbers}
print(f"\nUnique squares: {unique_squares}")

# Unique first letters
words = ["apple", "avocado", "banana", "blueberry", "cherry", "coconut"]
first_letters = {w[0] for w in words}
print(f"First letters: {first_letters}")

# =========================================================
# 📝 EXAMPLE 5: Generator Expressions
# =========================================================
print("\n=== Generator Expressions ===")

import sys

# Generator vs list — memory comparison
list_comp = [x**2 for x in range(1000)]
gen_expr = (x**2 for x in range(1000))

print(f"List size:      {sys.getsizeof(list_comp)} bytes")
print(f"Generator size: {sys.getsizeof(gen_expr)} bytes")

# Use generators with aggregate functions
total = sum(x**2 for x in range(1, 101))
print(f"\nSum of squares 1-100: {total}")

max_len = max(len(w) for w in ["hello", "world", "python", "programming"])
print(f"Longest word length: {max_len}")

any_neg = any(x < 0 for x in [1, 2, -3, 4])
print(f"Any negative: {any_neg}")

# Generator for large data processing
def process_large_file_sim():
    """Simulate processing a large file line by line."""
    lines = [f"Log entry {i}: status={'OK' if i % 3 else 'ERROR'}" for i in range(100)]
    error_count = sum(1 for line in lines if "ERROR" in line)
    return error_count

errors = process_large_file_sim()
print(f"Error lines: {errors}")

# =========================================================
# 📝 EXAMPLE 6: Practical Patterns
# =========================================================
print("\n=== Practical Patterns ===")

# 1. Data cleaning pipeline
raw_data = ["  Alice ", "BOB", "  charlie  ", "", "  Diana  ", None, "eve"]
cleaned = [
    name.strip().title()
    for name in raw_data
    if name and name.strip()
]
print(f"Cleaned names: {cleaned}")

# 2. Parsing structured data
csv_data = "Alice,95\nBob,87\nCharlie,92\nDiana,78"
records = [
    {"name": line.split(",")[0], "score": int(line.split(",")[1])}
    for line in csv_data.strip().split("\n")
]
print(f"Parsed: {records}")

# 3. Group by first letter
words = ["apple", "avocado", "banana", "cherry", "coconut", "apricot"]
grouped = {
    letter: [w for w in words if w[0] == letter]
    for letter in {w[0] for w in words}
}
print(f"Grouped: {grouped}")

# 4. Matrix operations
A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]
added = [[A[i][j] + B[i][j] for j in range(2)] for i in range(2)]
print(f"\nMatrix A + B = {added}")

# 5. Walrus operator (:=) in comprehensions (Python 3.8+)
import math
# Filter AND use computed value
values = [2, 16, 25, 49, 100, 81]
roots = [(n, r) for n in values if (r := math.sqrt(n)) == int(r)]
print(f"Perfect squares: {roots}")


# =========================================================
# ✏️  EXERCISE: exercise_list_comprehensions.py
# =========================================================

# =========================================================
# 📋 ASSIGNMENT:
# =========================================================
"""
BUILD: Data Processing Engine

Using only comprehensions (no explicit loops):
  1. Parse a CSV string into list of dicts
  2. Filter by multiple criteria
  3. Transform and aggregate results
  4. Generate a summary report dict
"""

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. [expr for x in iter] — transform each element
2. [expr for x in iter if cond] — filter elements
3. [expr_if_true if cond else expr_if_false for x in iter] — ternary
4. Nested: outer loop first, inner loop second
5. Dict/set comprehensions: {k:v for ...}, {expr for ...}
6. Generator expressions: (expr for ...) — lazy, memory efficient
7. Use generators with sum(), any(), all(), max(), min()
8. Don't overuse: if a comprehension is hard to read, use a loop
"""

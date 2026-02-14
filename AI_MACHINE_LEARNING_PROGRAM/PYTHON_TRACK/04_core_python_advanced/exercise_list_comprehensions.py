"""
===========================================================
✏️  EXERCISE 4.3: LIST COMPREHENSIONS
===========================================================
Complete each task using ONLY comprehensions (no explicit loops).
===========================================================
"""

# =========================================================
# TASK 1: Comprehension Basics
# =========================================================
"""
Using list comprehensions:
a) Generate first 20 Fibonacci numbers
b) Extract all vowels from a sentence
c) Create a list of (number, square, cube) tuples for 1-10
d) Flatten a 3D list to 1D
"""

print("=== Task 1: Basics ===")

# a) Fibonacci (hint: build iteratively first, or use a helper)
fibs = None  # YOUR CODE
print(f"  Fibonacci: {fibs}")

# b) Vowels
sentence = "The Quick Brown Fox Jumps Over The Lazy Dog"
vowels = None  # YOUR CODE
print(f"  Vowels: {vowels}")

# c) Number tuples
num_tuples = None  # YOUR CODE
print(f"  Tuples: {num_tuples[:5]}...")

# d) Flatten 3D
cube = [[[1,2],[3,4]], [[5,6],[7,8]], [[9,10],[11,12]]]
flat = None  # YOUR CODE
print(f"  Flattened 3D: {flat}")


# =========================================================
# TASK 2: Dict Comprehension Challenges
# =========================================================
"""
a) Invert a dict (swap keys and values)
b) Create a dict mapping letters to their positions (a=1, b=2...)
c) Word length histogram from a sentence
d) Group numbers by their last digit
"""

print("\n=== Task 2: Dict Comprehensions ===")

# a) Invert
original = {"a": 1, "b": 2, "c": 3, "d": 4}
inverted = None  # YOUR CODE
print(f"  Inverted: {inverted}")

# b) Letter positions
import string
letter_pos = None  # YOUR CODE (hint: enumerate)
print(f"  Letter positions: a={letter_pos.get('a') if letter_pos else '?'}, "
      f"z={letter_pos.get('z') if letter_pos else '?'}")

# c) Word length histogram
text = "the quick brown fox jumps over the lazy dog"
histogram = None  # YOUR CODE: {word: len(word)}
print(f"  Histogram: {histogram}")

# d) Group by last digit
numbers = [12, 35, 47, 22, 95, 81, 43, 67, 72, 18]
grouped = None  # YOUR CODE: {last_digit: [numbers]}
print(f"  By last digit: {grouped}")


# =========================================================
# TASK 3: Nested Comprehension Patterns
# =========================================================
"""
a) Generate a 5×5 identity matrix
b) Pascal's triangle (first 6 rows)
c) All pythagorean triples where a,b,c ≤ 30
"""

print("\n=== Task 3: Nested ===")

# a) Identity matrix
identity = None  # YOUR CODE: [[1 if i==j else 0 ...] ...]
if identity:
    print("  Identity matrix:")
    for row in identity:
        print(f"    {row}")

# b) Pascal's triangle (hint: use previous row)
# Start: [[1], [1,1], [1,2,1], [1,3,3,1], ...]
pascal = None  # YOUR CODE (this one may need a loop to build)
if pascal:
    print("  Pascal's triangle:")
    for row in pascal:
        print(f"    {row}")

# c) Pythagorean triples
triples = None  # YOUR CODE: (a,b,c) where a²+b²=c², a<b<c≤30
if triples:
    print(f"  Pythagorean triples (≤30): {len(triples)} found")
    print(f"    First 5: {triples[:5]}")


# =========================================================
# TASK 4: Data Processing with Comprehensions
# =========================================================
"""
Process this CSV-like data using only comprehensions:

a) Parse into list of dicts
b) Filter employees with salary > 60000
c) Calculate department averages
d) Find the highest-paid employee per department
"""

csv_data = """name,department,salary
Alice,Engineering,85000
Bob,Marketing,55000
Charlie,Engineering,92000
Diana,Marketing,62000
Eve,Engineering,78000
Frank,HR,48000
Grace,HR,52000
Henry,Marketing,71000"""

print("\n=== Task 4: Data Processing ===")

# a) Parse CSV
lines = csv_data.strip().split("\n")
headers = lines[0].split(",")
employees = None  # YOUR CODE: list of dicts
if employees:
    print(f"  Parsed {len(employees)} employees")
    print(f"  First: {employees[0]}")

# b) Filter high earners
high_earners = None  # YOUR CODE
if high_earners:
    print(f"  Salary > 60K: {[e['name'] for e in high_earners]}")

# c) Dept averages
dept_avg = None  # YOUR CODE: {dept: avg_salary}
print(f"  Dept averages: {dept_avg}")

# d) Highest per dept
# YOUR CODE
highest_per_dept = None
print(f"  Highest per dept: {highest_per_dept}")


# =========================================================
# TASK 5: Generator Expression Optimization
# =========================================================
"""
Solve these using generator expressions (not list comps):

a) Sum of squares of even numbers from 1 to 1,000,000
b) Find first number > 1000 whose digit sum is 25
c) Check if any 3-digit number is a palindrome AND divisible by 7
"""

print("\n=== Task 5: Generators ===")

# a) Sum of even squares (should be memory-efficient)
total = None  # YOUR CODE: sum(... for ... )
print(f"  Sum of even squares (1-1M): {total}")

# b) First with digit sum = 25
first_25 = None  # YOUR CODE: next(... for ... if ...)
print(f"  First n>1000 with digit sum 25: {first_25}")

# c) Palindrome AND divisible by 7
has_special = None  # YOUR CODE: any(... for ...)
print(f"  3-digit palindrome div by 7 exists: {has_special}")


# =========================================================
# 🧪 TEST YOURSELF — Run this file!
# =========================================================
print("\n" + "=" * 50)
print("Review the output above to check your work!")
print("=" * 50)

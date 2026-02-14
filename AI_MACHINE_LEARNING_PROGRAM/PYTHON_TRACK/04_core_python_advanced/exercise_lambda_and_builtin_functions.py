"""
===========================================================
✏️  EXERCISE 4.2: LAMBDA & BUILT-IN FUNCTIONS
===========================================================
Complete each task. Run the file to test your solutions.
===========================================================
"""

# =========================================================
# TASK 1: Sorting Challenges
# =========================================================
"""
Sort these data structures using sorted() with lambda keys:

a) Sort strings by their last character
b) Sort tuples by second element descending
c) Sort dicts by nested value
d) Natural sort: ["item2", "item10", "item1"] → ["item1", "item2", "item10"]
"""

print("=== Task 1: Sorting ===")

# a) Sort by last character
words = ["hello", "world", "python", "code", "data"]
by_last = None  # YOUR CODE: sorted(words, key=...)
print(f"  By last char: {by_last}")

# b) Sort tuples by 2nd element descending
pairs = [(1, 5), (3, 2), (2, 8), (4, 1), (5, 6)]
by_second_desc = None  # YOUR CODE
print(f"  By 2nd desc: {by_second_desc}")

# c) Sort by nested value
people = [
    {"name": "Alice", "scores": {"math": 90}},
    {"name": "Bob", "scores": {"math": 75}},
    {"name": "Charlie", "scores": {"math": 95}},
]
by_math = None  # YOUR CODE
print(f"  By math score: {[p['name'] for p in (by_math or [])]}")

# d) Natural sort
import re
items = ["item10", "item2", "item1", "item20", "item3"]
natural_sorted = None  # YOUR CODE (hint: extract the number)
print(f"  Natural sort: {natural_sorted}")


# =========================================================
# TASK 2: Map/Filter Pipelines
# =========================================================
"""
Using map() and filter() (no list comprehensions):

a) Extract domain names from emails
   ["alice@gmail.com", "bob@yahoo.com"] → ["gmail.com", "yahoo.com"]

b) Filter and transform: keep even numbers, cube them
   [1,2,3,4,5,6] → [8, 64, 216]

c) Convert temperatures: Celsius to Fahrenheit, keep only > 100°F
   [20, 30, 40, 50, 60] → [104.0, 122.0, 140.0]
"""

print("\n=== Task 2: Map/Filter ===")

# a) Extract domains
emails = ["alice@gmail.com", "bob@yahoo.com", "charlie@outlook.com"]
domains = None  # YOUR CODE
print(f"  Domains: {domains}")

# b) Even cubes
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
even_cubes = None  # YOUR CODE
print(f"  Even cubes: {even_cubes}")

# c) Hot temperatures
celsius = [20, 30, 35, 40, 45, 50, 60]
hot_f = None  # YOUR CODE: C*9/5+32, keep > 100
print(f"  Hot temps (°F): {hot_f}")


# =========================================================
# TASK 3: itertools Challenges
# =========================================================
"""
a) Generate all 3-letter combinations from "ABCDE" (no repeats)
b) Group consecutive equal elements
   [1,1,2,2,2,3,1,1] → [(1,[1,1]), (2,[2,2,2]), (3,[3]), (1,[1,1])]
c) Create a round-robin scheduler from 3 lists
   cycle through [A,B,C], [1,2,3], [x,y,z] → A,1,x,B,2,y,C,3,z
"""
import itertools

print("\n=== Task 3: itertools ===")

# a) 3-letter combos from ABCDE
combos = None  # YOUR CODE
if combos:
    print(f"  3-letter combos: {len(combos)} total, first 5: {combos[:5]}")

# b) Group consecutive
data = [1, 1, 2, 2, 2, 3, 1, 1]
groups = None  # YOUR CODE
print(f"  Grouped: {groups}")

# c) Round-robin
lists = [['A','B','C'], [1,2,3], ['x','y','z']]
robin = None  # YOUR CODE
print(f"  Round-robin: {robin}")


# =========================================================
# TASK 4: Reduce Challenges
# =========================================================
"""
Using functools.reduce:

a) Find the longest string in a list
b) Compute factorial using reduce
c) Flatten a list of lists
d) Build a nested dict from a path: ["a","b","c"] → {"a":{"b":{"c":{}}}}
"""
from functools import reduce

print("\n=== Task 4: Reduce ===")

# a) Longest string
words = ["hello", "magnificent", "world", "extraordinary", "python"]
longest = None  # YOUR CODE
print(f"  Longest: {longest}")

# b) Factorial
def factorial_reduce(n):
    # YOUR CODE
    pass

print(f"  factorial(6) = {factorial_reduce(6)}")

# c) Flatten
nested = [[1,2], [3,4], [5,6], [7,8]]
flat = None  # YOUR CODE
print(f"  Flattened: {flat}")

# d) Nested dict from path
def path_to_dict(path):
    # YOUR CODE
    pass

result = path_to_dict(["users", "alice", "settings"])
print(f"  Path dict: {result}")


# =========================================================
# TASK 5: all() / any() Real-World Checks
# =========================================================
"""
Implement these validation functions using all() and any():

a) is_valid_password(pwd) — at least 8 chars, has upper, lower, digit, special
b) all_positive(numbers) — all numbers > 0
c) has_winner(board) — check 3×3 tic-tac-toe board for winner
   board is list of 9 elements: "X", "O", or ""
"""

print("\n=== Task 5: all()/any() ===")

def is_valid_password(pwd):
    # YOUR CODE using all() with multiple conditions
    pass

def all_positive(numbers):
    # YOUR CODE
    pass

def has_winner(board):
    """Check if tic-tac-toe board has a winner."""
    # YOUR CODE — check rows, columns, diagonals
    pass

# Test
pwd_tests = [("Str0ng!Pwd", True), ("weak", False), ("NoDigits!", False)]
for pwd, exp in pwd_tests:
    r = is_valid_password(pwd)
    print(f"  {'✅' if r == exp else '❌'} valid_pwd('{pwd}') = {r}")

pos_r = all_positive([1, 2, 3, 4])
neg_r = all_positive([1, -2, 3])
print(f"  all_positive([1,2,3,4]) = {pos_r} {'✅' if pos_r else '❌'}")
print(f"  all_positive([1,-2,3]) = {neg_r} {'✅' if not neg_r else '❌'}")

board_win = ["X","X","X", "O","O","", "", "O",""]
board_no = ["X","O","X", "O","X","O", "O","X","O"]
w1 = has_winner(board_win)
print(f"  has_winner (X top row) = {w1} {'✅' if w1 else '❌'}")


# =========================================================
# 🧪 TEST YOURSELF — Run this file!
# =========================================================
print("\n" + "=" * 50)
print("Review the output above to check your work!")
print("=" * 50)

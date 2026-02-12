"""
===========================================================
✏️  EXERCISE 2.5: TUPLES AND RANGES
===========================================================
Week 2 | Lesson: tuples_and_ranges.py
Difficulty: ⭐⭐ (Beginner+)
Estimated Time: 25-30 minutes
===========================================================
"""
import math

# ─────────────────────────────────────────────────────────
# TASK 1: 3D Distance Calculator
# ─────────────────────────────────────────────────────────
# Store 3D points as tuples: (x, y, z)
# Calculate the distance between two points:
# d = √((x2-x1)² + (y2-y1)² + (z2-z1)²)
# EXPECTED: distance between (1,2,3) and (4,6,3) = 5.0
print("--- Task 1: 3D Distance ---")

point_a = (1, 2, 3)
point_b = (4, 6, 3)
# YOUR CODE HERE (unpack tuples and calculate)


# ─────────────────────────────────────────────────────────
# TASK 2: Student Record Unpacking
# ─────────────────────────────────────────────────────────
# Each tuple is (name, age, grade1, grade2, grade3)
# Unpack each, calculate average grade, find top student
print("\n--- Task 2: Student Records ---")

students = [
    ("Alice", 20, 88, 92, 95),
    ("Bob", 22, 72, 78, 85),
    ("Charlie", 21, 95, 91, 98),
    ("Diana", 23, 80, 85, 82),
]
# YOUR CODE HERE — unpack, calculate averages, print table


# ─────────────────────────────────────────────────────────
# TASK 3: Number Triangle with range()
# ─────────────────────────────────────────────────────────
# Print this pattern using nested range() loops:
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5
print("\n--- Task 3: Number Triangle ---")

# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# TASK 4: FizzBuzz with range()
# ─────────────────────────────────────────────────────────
# For numbers 1-30, print:
#   "Fizz" if divisible by 3
#   "Buzz" if divisible by 5
#   "FizzBuzz" if divisible by both
#   The number otherwise
# Use range() to generate the numbers
print("\n--- Task 4: FizzBuzz ---")

# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# TASK 5: Tuple Swap & Sort
# ─────────────────────────────────────────────────────────
# Given a list of (name, score) tuples:
#   a) Sort by score (descending)
#   b) Sort by name (alphabetical)
#   c) Find the student with the highest score
# Use sorted() with a key function
print("\n--- Task 5: Tuple Sort ---")

grades = [("Alice", 85), ("Bob", 92), ("Charlie", 78),
          ("Diana", 95), ("Eve", 88)]
# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# TASK 6: Coordinate Grid Generator
# ─────────────────────────────────────────────────────────
# Using range(), generate all (x, y) coordinate pairs
# for a 5x5 grid (0-4), store as list of tuples
# Then find which point is closest to (2.5, 2.5)
print("\n--- Task 6: Coordinate Grid ---")

# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# 🧪 TEST / 📤 SUBMISSION:
# ─────────────────────────────────────────────────────────
"""
Run: python exercise_tuples_and_ranges.py
Save as: exercise_tuples_and_ranges_YOURNAME.py
Push to GitHub and submit
"""

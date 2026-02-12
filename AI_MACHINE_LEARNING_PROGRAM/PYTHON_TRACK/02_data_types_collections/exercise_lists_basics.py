"""
===========================================================
✏️  EXERCISE 2.4: LISTS BASICS
===========================================================
Week 2 | Lesson: lists_basics.py
Difficulty: ⭐⭐ (Beginner+)
Estimated Time: 30-40 minutes
===========================================================
"""

# ─────────────────────────────────────────────────────────
# TASK 1: Grocery List Manager
# ─────────────────────────────────────────────────────────
# Start with this list, then perform these operations in order:
# 1. Add "eggs" and "bread" to the end
# 2. Insert "butter" at position 2
# 3. Remove "banana" from the list
# 4. Sort the list alphabetically
# 5. Print the final list and its length
# Print the list after EACH step
print("--- Task 1: Grocery List ---")

grocery = ["milk", "banana", "apple", "cheese"]
# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# TASK 2: Second Largest Number (WITHOUT sorting)
# ─────────────────────────────────────────────────────────
# Find the second largest number in the list
# CONSTRAINT: Do NOT use sort() or sorted()
# EXPECTED OUTPUT: Second largest = 42
print("\n--- Task 2: Second Largest ---")

numbers = [15, 42, 8, 55, 23, 55, 31]
# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# TASK 3: List Rotation
# ─────────────────────────────────────────────────────────
# Rotate a list by n positions to the right
# INPUT: [1,2,3,4,5], n=2
# EXPECTED: [4,5,1,2,3]
# Hint: Use slicing!
print("\n--- Task 3: List Rotation ---")

def rotate_list(lst, n):
    """Rotate list by n positions to the right."""
    # YOUR CODE HERE
    pass

print(f"Rotate [1,2,3,4,5] by 2: {rotate_list([1,2,3,4,5], 2)}")
print(f"Rotate [1,2,3,4,5] by 0: {rotate_list([1,2,3,4,5], 0)}")
print(f"Rotate [1,2,3,4,5] by 5: {rotate_list([1,2,3,4,5], 5)}")


# ─────────────────────────────────────────────────────────
# TASK 4: Merge Sorted Lists
# ─────────────────────────────────────────────────────────
# Merge two ALREADY SORTED lists into one sorted list
# Do NOT simply concatenate and sort!
# INPUT: [1, 3, 5, 7] and [2, 4, 6, 8]
# EXPECTED: [1, 2, 3, 4, 5, 6, 7, 8]
print("\n--- Task 4: Merge Sorted Lists ---")

def merge_sorted(list1, list2):
    """Merge two sorted lists into one sorted list."""
    # YOUR CODE HERE (use two pointers)
    pass

print(f"Merge: {merge_sorted([1,3,5,7], [2,4,6,8])}")
print(f"Merge: {merge_sorted([1,2,3], [4,5,6])}")
print(f"Merge: {merge_sorted([], [1,2,3])}")


# ─────────────────────────────────────────────────────────
# TASK 5: List Comprehension Practice
# ─────────────────────────────────────────────────────────
# Create these lists using ONLY list comprehensions:
# a) Squares of 1-20: [1, 4, 9, 16, ..., 400]
# b) Even numbers 1-50: [2, 4, 6, ..., 50]
# c) Words longer than 4 chars from the sentence
# d) First letter of each word, uppercased
print("\n--- Task 5: List Comprehensions ---")

sentence = "the quick brown fox jumps over the lazy dog"
# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# TASK 6: Matrix Operations
# ─────────────────────────────────────────────────────────
# Given this 3x3 matrix (nested list):
# a) Print it in formatted rows
# b) Calculate the sum of each row
# c) Calculate the sum of each column
# d) Calculate the sum of the main diagonal
# e) Flatten it into a 1D list
print("\n--- Task 6: Matrix Operations ---")

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# 🧪 TEST YOURSELF:
# ─────────────────────────────────────────────────────────
"""
Verify all 6 tasks produce correct output.
BONUS: Implement a function to transpose the matrix.
"""

# ─────────────────────────────────────────────────────────
# 📤 SUBMISSION:
# ─────────────────────────────────────────────────────────
"""
Save as: exercise_lists_basics_YOURNAME.py
Push to GitHub and submit
"""

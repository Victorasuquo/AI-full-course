"""
===========================================================
✏️  EXERCISE 2.3: BOOLEANS AND COMPARISONS
===========================================================
Week 2 | Lesson: booleans_and_comparisons.py
Difficulty: ⭐⭐ (Beginner+)
Estimated Time: 25-35 minutes
===========================================================
"""

# ─────────────────────────────────────────────────────────
# TASK 1: Access Control System
# ─────────────────────────────────────────────────────────
# Determine if a user can access a resource based on:
#   - age >= 18  AND
#   - (is_member OR has_guest_pass)  AND
#   - NOT is_banned
# Print "ACCESS GRANTED" or "ACCESS DENIED" with reason
print("--- Task 1: Access Control ---")

users = [
    {"name": "Alice", "age": 25, "is_member": True,  "has_guest_pass": False, "is_banned": False},
    {"name": "Bob",   "age": 16, "is_member": True,  "has_guest_pass": False, "is_banned": False},
    {"name": "Charlie","age": 30, "is_member": False, "has_guest_pass": False, "is_banned": False},
    {"name": "Diana", "age": 22, "is_member": True,  "has_guest_pass": False, "is_banned": True},
    {"name": "Eve",   "age": 20, "is_member": False, "has_guest_pass": True,  "is_banned": False},
]
# YOUR CODE HERE — loop through users and check access


# ─────────────────────────────────────────────────────────
# TASK 2: Eligibility Checker
# ─────────────────────────────────────────────────────────
# For a given age, check eligibility for:
#   - Voting: age >= 18
#   - Driving: age >= 16
#   - Drinking (US): age >= 21
#   - Senior discount: age >= 65
#   - President: 35 <= age <= 80
# Display a report for each age
print("\n--- Task 2: Eligibility ---")

test_ages = [12, 17, 20, 35, 65, 85]
# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# TASK 3: Truthy/Falsy Identifier
# ─────────────────────────────────────────────────────────
# For each value, print whether it's truthy or falsy
# AND explain WHY (e.g., "0 is Falsy because it's zero")
print("\n--- Task 3: Truthy/Falsy ---")

values = [0, 1, -1, "", "hello", [], [0], {}, {"a": 1}, None, True, False, 0.0, 0.1]
# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# TASK 4: Grade Calculator with Logical Conditions
# ─────────────────────────────────────────────────────────
# Given a score (0-100), assign a letter grade:
#   90-100 → A    80-89 → B    70-79 → C
#   60-69 → D     0-59 → F    >100 or <0 → Invalid
# Use chained comparisons
print("\n--- Task 4: Grade Calculator ---")

scores = [95, 87, 73, 62, 45, 100, -5, 105]
# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# TASK 5: Short-Circuit Defaults
# ─────────────────────────────────────────────────────────
# Use 'or' to provide default values for these variables:
#   username = ""          → should default to "Anonymous"
#   theme = None           → should default to "light"
#   items_per_page = 0     → should default to 10
#   greeting = "Hi there!" → should stay as "Hi there!"
print("\n--- Task 5: Default Values ---")

username = ""
theme = None
items_per_page = 0
greeting = "Hi there!"
# YOUR CODE HERE — use 'or' to set defaults


# ─────────────────────────────────────────────────────────
# TASK 6: Comparison Puzzle
# ─────────────────────────────────────────────────────────
# Predict the output of each (write your guess, then verify):
print("\n--- Task 6: Prediction Puzzle ---")

# Predict True or False for each, then uncomment to check:
# a) 5 > 3 and 2 < 4
# b) not (5 > 3 and 2 > 4)
# c) "python" > "Python"
# d) 1 == True and 0 == False
# e) [] == False
# f) bool([]) == bool(False)
# g) None is None
# h) 10 < 20 < 15

# YOUR CODE HERE — print each expression with its result


# ─────────────────────────────────────────────────────────
# 🧪 TEST YOURSELF:
# ─────────────────────────────────────────────────────────
"""
Run: python exercise_booleans_and_comparisons.py
Verify all outputs match expectations.
Try additional edge cases.
"""

# ─────────────────────────────────────────────────────────
# 📤 SUBMISSION:
# ─────────────────────────────────────────────────────────
"""
Save as: exercise_booleans_and_comparisons_YOURNAME.py
Push to GitHub and submit
"""

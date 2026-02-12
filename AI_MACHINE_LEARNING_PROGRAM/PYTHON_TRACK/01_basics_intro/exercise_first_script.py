"""
===========================================================
✏️  EXERCISE 1.2: YOUR FIRST REAL SCRIPT
===========================================================
Week 1 | Lesson: first_script.py
Difficulty: ⭐⭐ (Beginner+)
Estimated Time: 25-35 minutes
===========================================================

📋 INSTRUCTIONS:
    Build a simple calculator that takes two numbers from
    the user and performs basic math operations.

📌 INPUT:  Two numbers from the user (use input())
📌 OUTPUT: Sum, difference, product, quotient in a table
===========================================================
"""

# ─────────────────────────────────────────────────────────
# TASK 1: Get two numbers from the user
# ─────────────────────────────────────────────────────────
# Ask the user for two numbers and convert them to float
# Remember: input() always returns a string!
#
# EXPECTED INTERACTION:
#   Enter first number: 15
#   Enter second number: 4

# YOUR CODE HERE
# num1 = ...
# num2 = ...


# ─────────────────────────────────────────────────────────
# TASK 2: Calculate all operations
# ─────────────────────────────────────────────────────────
# Calculate: sum, difference, product, quotient,
#            floor division, modulo, and power

# YOUR CODE HERE
# addition = ...
# subtraction = ...
# multiplication = ...
# division = ...
# floor_div = ...
# modulo = ...
# power = ...


# ─────────────────────────────────────────────────────────
# TASK 3: Display results in a formatted table
# ─────────────────────────────────────────────────────────
# EXPECTED OUTPUT (for inputs 15 and 4):
#   ╔════════════════════════════════════╗
#   ║       CALCULATOR RESULTS          ║
#   ╠════════════════════════════════════╣
#   ║  15.0 + 4.0  =  19.0             ║
#   ║  15.0 - 4.0  =  11.0             ║
#   ║  15.0 × 4.0  =  60.0             ║
#   ║  15.0 ÷ 4.0  =  3.75             ║
#   ║  15.0 // 4.0 =  3.0              ║
#   ║  15.0 % 4.0  =  3.0              ║
#   ║  15.0 ** 4.0 =  50625.0          ║
#   ╚════════════════════════════════════╝

# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# TASK 4: Display the type of each result
# ─────────────────────────────────────────────────────────
# Use type() to show what data type each result is
# EXPECTED: "19.0 is of type float"

# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# TASK 5: Type conversion challenge
# ─────────────────────────────────────────────────────────
# a) Convert the sum to an integer and print it
# b) Convert the product to a string and concatenate with " items"
# c) Check if the modulo result is zero (bool conversion)
# d) Print the type of each converted value

# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# 🧪 TEST YOURSELF with these inputs:
# ─────────────────────────────────────────────────────────
"""
Test Case 1: num1=15, num2=4
Test Case 2: num1=100, num2=7
Test Case 3: num1=0, num2=5 (what happens with zero?)
Test Case 4: num1=10, num2=0 (what happens with division by zero? 🤔)

BONUS CHALLENGE:
  - Add error handling for division by zero
  - Add support for negative numbers
  - Display results to exactly 2 decimal places
"""

# ─────────────────────────────────────────────────────────
# 📤 SUBMISSION:
# ─────────────────────────────────────────────────────────
"""
1. Save as: exercise_first_script_YOURNAME.py
2. Test with at least 3 different input pairs
3. Push to GitHub and submit the link
"""

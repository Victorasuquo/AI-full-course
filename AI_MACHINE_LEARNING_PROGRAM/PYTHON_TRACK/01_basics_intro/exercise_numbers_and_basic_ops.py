"""
===========================================================
✏️  EXERCISE 1.4: NUMBERS AND BASIC OPERATIONS
===========================================================
Week 1 | Lesson: numbers_and_basic_ops.py
Difficulty: ⭐⭐ (Beginner+)
Estimated Time: 30-40 minutes
===========================================================

📋 INSTRUCTIONS:
    Complete each mathematical task below. Use the correct
    operators and functions from the math module.

📌 RULES:
    - Show your calculations clearly
    - Format all output to 2 decimal places where appropriate
    - Use the math module where specified
===========================================================
"""
import math

# ─────────────────────────────────────────────────────────
# TASK 1: Circle Calculations
# ─────────────────────────────────────────────────────────
# Given radius = 7, calculate:
#   a) Area = π × r²
#   b) Circumference = 2 × π × r
#   c) Diameter = 2 × r
#
# EXPECTED OUTPUT:
#   Circle (radius=7):
#     Area:          153.94
#     Circumference: 43.98
#     Diameter:      14
print("--- Task 1: Circle ---")

radius = 7
# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# TASK 2: Temperature Conversions
# ─────────────────────────────────────────────────────────
# a) Convert 98.6°F to Celsius:   C = (F - 32) × 5/9
# b) Convert 37.0°C to Fahrenheit: F = C × 9/5 + 32
# c) Convert 100°C to Kelvin:     K = C + 273.15
#
# EXPECTED OUTPUT:
#   98.6°F = 37.00°C
#   37.0°C = 98.60°F
#   100°C  = 373.15K
print("\n--- Task 2: Temperature ---")

# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# TASK 3: BMI Calculator
# ─────────────────────────────────────────────────────────
# Given: weight = 70 kg, height = 1.75 m
# Formula: BMI = weight / height²
# Print the BMI value and the category:
#   < 18.5     → Underweight
#   18.5 - 24.9 → Normal weight
#   25.0 - 29.9 → Overweight
#   >= 30.0     → Obese
#
# EXPECTED OUTPUT:
#   Weight: 70 kg, Height: 1.75 m
#   BMI: 22.86
#   Category: Normal weight
print("\n--- Task 3: BMI ---")

weight = 70
height = 1.75
# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# TASK 4: Pythagorean Theorem
# ─────────────────────────────────────────────────────────
# Given: side_a = 3, side_b = 4
# Formula: c = √(a² + b²)
# Use math.sqrt() for the square root
#
# EXPECTED OUTPUT:
#   Triangle sides: a=3, b=4
#   Hypotenuse c = 5.00
print("\n--- Task 4: Pythagorean Theorem ---")

side_a = 3
side_b = 4
# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# TASK 5: Compound Interest
# ─────────────────────────────────────────────────────────
# Given: principal=$5000, rate=8%, years=10, compounds=4 (quarterly)
# Formula: A = P(1 + r/n)^(nt)
# Calculate: final amount and total interest earned
#
# EXPECTED OUTPUT:
#   Principal: $5,000.00
#   Rate: 8.0%
#   Period: 10 years (compounded quarterly)
#   Final Amount: $10,955.62
#   Interest Earned: $5,955.62
print("\n--- Task 5: Compound Interest ---")

principal = 5000
rate = 0.08
years = 10
n = 4  # quarterly
# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# TASK 6: Number Properties
# ─────────────────────────────────────────────────────────
# Given the list: numbers = [23, -7, 45, 12, -3, 67, 8, -15, 34, 56]
# Calculate and print:
#   a) The sum of all numbers
#   b) The average (mean)
#   c) The minimum and maximum
#   d) The range (max - min)
#   e) How many numbers are positive vs negative
#
# EXPECTED OUTPUT:
#   Numbers: [23, -7, 45, 12, -3, 67, 8, -15, 34, 56]
#   Sum:      220
#   Average:  22.00
#   Min:      -15, Max: 67
#   Range:    82
#   Positive: 7, Negative: 3
print("\n--- Task 6: Number Properties ---")

numbers = [23, -7, 45, 12, -3, 67, 8, -15, 34, 56]
# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# TASK 7: Math Module Challenge
# ─────────────────────────────────────────────────────────
# Using the math module:
#   a) Calculate the factorial of 10 (10!)
#   b) Find the GCD of 48 and 18
#   c) Calculate log base 2 of 1024
#   d) Find the ceiling and floor of 7.3
#   e) Calculate sin(30°) — remember to convert to radians!
print("\n--- Task 7: Math Module ---")

# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# TASK 8: Floating Point Precision
# ─────────────────────────────────────────────────────────
# Demonstrate the floating point issue and fix it:
#   a) Show that 0.1 + 0.2 != 0.3
#   b) Fix it using round()
#   c) Fix it using math.isclose()
#   d) Fix it using Decimal
print("\n--- Task 8: Floating Point ---")

# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# 🧪 TEST YOURSELF:
# ─────────────────────────────────────────────────────────
"""
Run: python exercise_numbers_and_basic_ops.py

Verify each task produces the expected output.
Try changing input values and verify results make sense.

BONUS CHALLENGES:
  1. Calculate the distance between two points (x1,y1) and (x2,y2)
     using: d = √((x2-x1)² + (y2-y1)²)
  2. Convert between number bases (binary, octal, hex)
  3. Implement a loan payment calculator:
     Monthly = P × [r(1+r)^n] / [(1+r)^n - 1]
"""

# ─────────────────────────────────────────────────────────
# 📤 SUBMISSION:
# ─────────────────────────────────────────────────────────
"""
1. Save as: exercise_numbers_and_basic_ops_YOURNAME.py
2. All 8 tasks must produce correct output
3. Push to GitHub and submit
"""

"""
===========================================================
📘 LESSON 1.4: NUMBERS AND BASIC OPERATIONS
===========================================================
Week 1 | Day 2 | Estimated Time: 45-60 minutes
Level: Absolute Beginner
===========================================================

🎯 LEARNING OBJECTIVES:
    After this lesson, you will be able to:
    1. Work with integers, floats, and complex numbers
    2. Perform all arithmetic operations
    3. Understand operator precedence (PEMDAS/BODMAS)
    4. Use the math module for advanced calculations
    5. Handle common number pitfalls (floating point errors)

📚 THEORY:
    NUMERIC TYPES IN PYTHON:
    ─────────────────────────────────────────────
    int   → Whole numbers: 42, -7, 0, 1_000_000
    float → Decimals: 3.14, -0.5, 2.0, 1e6 (scientific)
    complex → Complex numbers: 3+4j (used in engineering)

    Python integers have UNLIMITED precision — they can be
    as large as your memory allows. No overflow!

    ARITHMETIC OPERATORS:
    ─────────────────────────────────────────────
    +   Addition         5 + 3  = 8
    -   Subtraction      5 - 3  = 2
    *   Multiplication   5 * 3  = 15
    /   Division         5 / 3  = 1.6667 (always float!)
    //  Floor Division   5 // 3 = 1      (rounds down)
    %   Modulo           5 % 3  = 2      (remainder)
    **  Exponentiation   5 ** 3 = 125    (power)

    OPERATOR PRECEDENCE (highest to lowest):
    ─────────────────────────────────────────────
    1. ()   Parentheses (always first)
    2. **   Exponentiation
    3. * / // %  Multiplication, Division, Floor, Modulo
    4. + -  Addition, Subtraction
    
    Memory aid: PEMDAS — Parentheses, Exponents,
    Multiplication/Division, Addition/Subtraction
===========================================================
"""

# =========================================================
# 📝 EXAMPLE 1: Number Types
# =========================================================
print("=== Number Types ===")

# Integers (int) — whole numbers
students = 42
temperature = -5
big_number = 1_000_000  # Underscores for readability!
binary = 0b1010         # Binary literal = 10
hexadecimal = 0xFF      # Hex literal = 255
octal = 0o17            # Octal literal = 15

print(f"Students: {students} (type: {type(students).__name__})")
print(f"Big number: {big_number:,}")  # Formatted with commas
print(f"Binary 0b1010 = {binary}")
print(f"Hex 0xFF = {hexadecimal}")

# Floats (float) — decimal numbers
pi = 3.14159
price = 19.99
scientific = 6.022e23   # 6.022 × 10²³ (Avogadro's number)
tiny = 1.6e-19          # 1.6 × 10⁻¹⁹ (electron charge)

print(f"\nPi: {pi}")
print(f"Scientific: {scientific}")
print(f"Tiny: {tiny}")

# Python integers are unlimited!
huge = 2 ** 100
print(f"\n2^100 = {huge}")  # 1267650600228229401496703205376

# =========================================================
# 📝 EXAMPLE 2: All Arithmetic Operators
# =========================================================
print("\n=== Arithmetic Operators ===")

a, b = 17, 5

print(f"{a} + {b}  = {a + b}")     # 22  Addition
print(f"{a} - {b}  = {a - b}")     # 12  Subtraction
print(f"{a} * {b}  = {a * b}")     # 85  Multiplication
print(f"{a} / {b}  = {a / b}")     # 3.4 True division (ALWAYS float)
print(f"{a} // {b} = {a // b}")    # 3   Floor division (rounds down)
print(f"{a} % {b}  = {a % b}")     # 2   Modulo (remainder)
print(f"{a} ** {b} = {a ** b}")    # 1419857  Exponentiation

# Key insight: / always returns float, // always rounds DOWN
print(f"\n7 / 2  = {7 / 2}")      # 3.5
print(f"7 // 2 = {7 // 2}")       # 3
print(f"-7 // 2 = {-7 // 2}")     # -4 (floors toward negative!)

# =========================================================
# 📝 EXAMPLE 3: Operator Precedence (Order of Operations)
# =========================================================
print("\n=== Operator Precedence ===")

# Without parentheses — follows PEMDAS
result1 = 2 + 3 * 4      # 14 (not 20!) — multiplication first
result2 = 2 ** 3 ** 2     # 512 (not 64!) — right-to-left for **

# With parentheses — explicit control
result3 = (2 + 3) * 4    # 20 — parentheses override
result4 = (2 ** 3) ** 2   # 64

print(f"2 + 3 * 4     = {result1}  (multiplication first)")
print(f"(2 + 3) * 4   = {result3}  (parentheses override)")
print(f"2 ** 3 ** 2   = {result2}  (right-to-left exponent)")
print(f"(2 ** 3) ** 2 = {result4}  (parentheses override)")

# Real-world example: Compound interest
# A = P(1 + r/n)^(nt)
principal = 10000
rate = 0.05
compounds_per_year = 12
years = 10

amount = principal * (1 + rate / compounds_per_year) ** (compounds_per_year * years)
print(f"\n💰 ${principal:,.2f} at {rate:.0%} for {years} years = ${amount:,.2f}")

# =========================================================
# 📝 EXAMPLE 4: Assignment Operators (Shortcuts)
# =========================================================
print("\n=== Assignment Operators ===")

score = 100
print(f"Starting score: {score}")

score += 10   # Same as: score = score + 10
print(f"After +=10: {score}")   # 110

score -= 25   # Same as: score = score - 25
print(f"After -=25: {score}")   # 85

score *= 2    # Same as: score = score * 2
print(f"After *=2:  {score}")   # 170

score //= 3   # Same as: score = score // 3
print(f"After //=3: {score}")   # 56

score %= 10   # Same as: score = score % 10
print(f"After %=10: {score}")   # 6

score **= 3   # Same as: score = score ** 3
print(f"After **=3: {score}")   # 216

# =========================================================
# 📝 EXAMPLE 5: Useful Number Functions
# =========================================================
print("\n=== Built-in Number Functions ===")

numbers = [15, -3, 42, 7, -10, 28]

print(f"abs(-42)         = {abs(-42)}")       # 42  Absolute value
print(f"round(3.14159,2) = {round(3.14159, 2)}")  # 3.14
print(f"min({numbers})   = {min(numbers)}")   # -10
print(f"max({numbers})   = {max(numbers)}")   # 42
print(f"sum({numbers})   = {sum(numbers)}")   # 79
print(f"pow(2, 10)       = {pow(2, 10)}")     # 1024
print(f"divmod(17, 5)    = {divmod(17, 5)}")  # (3, 2) = (quotient, remainder)

# =========================================================
# 📝 EXAMPLE 6: The math Module
# =========================================================
import math

print("\n=== Math Module ===")

print(f"math.pi      = {math.pi}")           # 3.14159265...
print(f"math.e       = {math.e}")             # 2.71828182...
print(f"math.sqrt(16)= {math.sqrt(16)}")      # 4.0
print(f"math.ceil(3.1)  = {math.ceil(3.1)}")  # 4  (round up)
print(f"math.floor(3.9) = {math.floor(3.9)}") # 3  (round down)
print(f"math.log(100, 10) = {math.log(100, 10)}")  # 2.0
print(f"math.factorial(5) = {math.factorial(5)}")   # 120
print(f"math.gcd(48, 18)  = {math.gcd(48, 18)}")   # 6

# Trigonometry
angle = math.radians(45)  # Convert degrees to radians
print(f"sin(45°) = {math.sin(angle):.4f}")   # 0.7071
print(f"cos(45°) = {math.cos(angle):.4f}")   # 0.7071

# =========================================================
# 📝 EXAMPLE 7: Floating Point Gotchas
# =========================================================
print("\n=== ⚠️ Floating Point Gotchas ===")

# This is a FAMOUS computer science issue — not a Python bug!
print(f"0.1 + 0.2 = {0.1 + 0.2}")         # 0.30000000000000004 😱
print(f"0.1 + 0.2 == 0.3? {0.1 + 0.2 == 0.3}")  # False!

# Solution 1: round()
print(f"round(0.1 + 0.2, 1) == 0.3? {round(0.1 + 0.2, 1) == 0.3}")  # True

# Solution 2: math.isclose()
print(f"math.isclose(0.1+0.2, 0.3)? {math.isclose(0.1 + 0.2, 0.3)}")  # True

# Solution 3: Decimal module (for financial calculations)
from decimal import Decimal
print(f"Decimal: {Decimal('0.1') + Decimal('0.2')}")  # 0.3 exactly!

# =========================================================
# 📝 EXAMPLE 8: Number Formatting
# =========================================================
print("\n=== Number Formatting ===")

value = 1234567.89123

print(f"Default:     {value}")
print(f"Commas:      {value:,.2f}")        # 1,234,567.89
print(f"Percentage:  {0.856:.1%}")         # 85.6%
print(f"Scientific:  {value:.2e}")         # 1.23e+06
print(f"Binary:      {42:b}")              # 101010
print(f"Hex:         {255:x}")             # ff
print(f"Octal:       {8:o}")               # 10
print(f"Padded:      {42:05d}")            # 00042
print(f"Left align:  '{42:<10d}'")         # '42        '
print(f"Right align: '{42:>10d}'")         # '        42'
print(f"Center:      '{42:^10d}'")         # '    42    '


# =========================================================
# ✏️  EXERCISE (Complete in exercise_numbers_and_basic_ops.py):
# =========================================================
"""
1. Calculate the area and circumference of a circle (radius = 7)
2. Convert temperature: 98.6°F to Celsius  → C = (F - 32) × 5/9
3. Calculate BMI given weight=70kg, height=1.75m → BMI = weight / height²
4. Find the hypotenuse of a right triangle (a=3, b=4) using Pythagorean theorem
"""

# =========================================================
# 📋 ASSIGNMENT:
# =========================================================
"""
BUILD: Advanced Calculator with Unit Conversions

Create 'unit_converter.py' that:
  1. Converts between: km↔miles, kg↔lbs, °C↔°F, liters↔gallons
  2. Calculates compound interest with user inputs
  3. Finds GCD and LCM of two numbers
  4. Displays all results formatted to 2 decimal places
  5. Uses the math module for at least 3 functions

BONUS: Add a menu system:
  [1] Length Conversion
  [2] Weight Conversion
  [3] Temperature Conversion
  [4] Compound Interest Calculator
  [5] GCD/LCM Calculator
  [0] Exit
"""

# =========================================================
# ✅ CHECKLIST:
# =========================================================
"""
□ Correct use of all 7 arithmetic operators
□ Understands operator precedence (PEMDAS)
□ Uses math module functions (sqrt, ceil, floor, etc.)
□ Handles floating-point precision correctly
□ Numbers formatted cleanly in output
□ Assignment operators used where appropriate
"""

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. int = whole numbers (unlimited precision in Python)
2. float = decimals (beware of 0.1 + 0.2 ≠ 0.3)
3. / always returns float; // rounds down (floor division)
4. ** is exponentiation; % is modulo (remainder)
5. Use math module for sqrt, trig, log, factorial, etc.
6. Use Decimal for financial calculations
7. f-strings format numbers beautifully: {value:,.2f}
"""

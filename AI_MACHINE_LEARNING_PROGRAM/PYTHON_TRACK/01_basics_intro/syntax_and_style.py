"""
===========================================================
📘 LESSON 1.3: PYTHON SYNTAX AND STYLE (PEP 8)
===========================================================
Week 1 | Day 2 | Estimated Time: 45-60 minutes
Level: Absolute Beginner
===========================================================

🎯 LEARNING OBJECTIVES:
    After this lesson, you will be able to:
    1. Understand Python's indentation rules
    2. Follow PEP 8 — Python's official style guide
    3. Write clean, readable, professional code
    4. Avoid common syntax errors beginners make
    5. Use linters and formatters (Black, Flake8)

📚 THEORY:
    PEP 8 — THE STYLE GUIDE FOR PYTHON CODE
    ─────────────────────────────────────────────
    PEP = Python Enhancement Proposal
    PEP 8 is the official style guide that the entire Python
    community follows. Writing "PEP 8 compliant" code means
    your code looks professional and is easy for others to read.

    WHY STYLE MATTERS:
    - Code is read 10x more than it's written
    - Teams need consistent formatting
    - Clean code = fewer bugs
    - Interviews judge code style heavily

    THE GOLDEN RULES OF PEP 8:
    ─────────────────────────────────────────────
    1. INDENTATION: Use 4 spaces (NEVER tabs)
    2. LINE LENGTH: Max 79 characters per line
    3. BLANK LINES: 2 before functions/classes, 1 between methods
    4. IMPORTS: One per line, at the top of the file
    5. NAMING:
       - variables:    snake_case      (my_variable)
       - functions:    snake_case      (calculate_total)
       - classes:      PascalCase      (StudentRecord)
       - constants:    UPPER_SNAKE     (MAX_RETRIES)
       - private:      _leading_under  (_internal_value)
    6. SPACES:
       - Around operators: x = 5 + 3 (not x=5+3)
       - After commas: print(a, b) (not print(a,b))
       - NO space inside brackets: func(arg) (not func( arg ))
    7. STRINGS: Be consistent — pick ' or " and stick with it
    8. COMMENTS: Start with # and a space, be meaningful
===========================================================
"""

# =========================================================
# 📝 EXAMPLE 1: Indentation — Python's Superpower
# =========================================================
# Python uses indentation (whitespace) to define code blocks.
# Other languages use { } braces. Python uses spaces.
# ALWAYS use 4 spaces per level. NEVER mix tabs and spaces.

# ✅ CORRECT — consistent 4-space indentation
age = 20
if age >= 18:
    print("You are an adult")       # 4 spaces
    if age >= 21:
        print("Full legal age")     # 8 spaces (nested)
    else:
        print("Adult, but under 21")
else:
    print("You are a minor")

# ❌ WRONG — inconsistent indentation (DO NOT DO THIS):
# if age >= 18:
#   print("2 spaces")    # IndentationError!
#     print("6 spaces")  # IndentationError!

# =========================================================
# 📝 EXAMPLE 2: Naming Conventions
# =========================================================

# ✅ GOOD — snake_case for variables and functions
student_name = "Alice"
total_score = 95
is_passing = True
max_attempts = 3

def calculate_average(scores_list):
    """Calculate the average of a list of scores."""
    return sum(scores_list) / len(scores_list)

# ✅ GOOD — UPPER_SNAKE for constants
MAX_STUDENTS = 30
PI = 3.14159
DATABASE_URL = "localhost:5432"
API_KEY = "your-key-here"

# ✅ GOOD — PascalCase for classes
# class StudentRecord:
#     pass

# ❌ BAD — Don't do these:
# studentName = "Alice"     # camelCase (use in JavaScript, not Python)
# StudentName = "Alice"     # PascalCase is for classes only
# STUDENT_NAME = "Alice"    # UPPER is for constants only
# s = "Alice"               # Too short, not descriptive

# =========================================================
# 📝 EXAMPLE 3: Line Length and Continuation
# =========================================================

# ✅ GOOD — break long lines with parentheses (implicit continuation)
total = (
    first_semester_score
    + second_semester_score
    + third_semester_score
) if 'first_semester_score' in dir() else 0

# ✅ GOOD — break long strings
long_message = (
    "This is a very long message that would exceed "
    "the 79-character line limit if written on one line. "
    "Python automatically concatenates adjacent strings."
)
print(long_message)

# ✅ GOOD — break long function calls
# result = some_function(
#     argument_one,
#     argument_two,
#     argument_three,
#     keyword_arg="value",
# )

# =========================================================
# 📝 EXAMPLE 4: Spacing Rules
# =========================================================

# ✅ GOOD spacing
x = 5
y = x + 3
name = "Alice"
is_valid = True

my_list = [1, 2, 3, 4, 5]
my_dict = {"name": "Alice", "age": 25}

# ❌ BAD spacing
# x=5
# y = x+3
# my_list = [1,2,3,4,5]
# my_dict = {"name" : "Alice" , "age" : 25}
# print( "hello" )

# ✅ GOOD — spaces around operators
result = 10 + 5 * 2    # Correct
flag = x > 3 and y < 10

# ✅ GOOD — no spaces for keyword arguments or defaults
def greet(name="World", excited=False):
    if excited:
        print(f"Hello, {name}!!!")
    else:
        print(f"Hello, {name}.")

greet(name="Python", excited=True)

# =========================================================
# 📝 EXAMPLE 5: Comments Best Practices
# =========================================================

# ✅ GOOD COMMENTS — explain WHY, not WHAT
tax_rate = 0.075  # Nigerian VAT rate as of 2024

# Calculate compound interest using the standard formula
# A = P(1 + r/n)^(nt) where P=principal, r=rate, n=compounds, t=time
principal = 1000
rate = 0.05
years = 10
result = principal * (1 + rate) ** years

# ❌ BAD COMMENTS — stating the obvious
# x = 5           # Set x to 5 (DUH! We can see that)
# x = x + 1       # Add 1 to x  (Obvious — don't do this)

# ✅ GOOD — Docstrings for functions
def celsius_to_fahrenheit(celsius):
    """
    Convert temperature from Celsius to Fahrenheit.

    Args:
        celsius (float): Temperature in Celsius.

    Returns:
        float: Temperature in Fahrenheit.

    Example:
        >>> celsius_to_fahrenheit(100)
        212.0
    """
    return celsius * 9 / 5 + 32

print(f"100°C = {celsius_to_fahrenheit(100)}°F")

# =========================================================
# 📝 EXAMPLE 6: Import Style
# =========================================================

# ✅ GOOD — one import per line, grouped by category
import os              # Standard library
import sys             # Standard library
# import pandas as pd  # Third-party (install with pip)
# import numpy as np   # Third-party

# ❌ BAD
# import os, sys, json  # Multiple imports on one line

# =========================================================
# 📝 EXAMPLE 7: Common Syntax Errors to Avoid
# =========================================================
print("\n--- Common Mistakes Demo ---")

# 1. Missing colon after if/for/def/class
# ❌ if age > 18     # SyntaxError!
# ✅ if age > 18:

# 2. Inconsistent quotes
# ❌ print('Hello")  # SyntaxError!
# ✅ print('Hello')

# 3. Using = instead of == for comparison
x = 10
# ❌ if x = 10:      # SyntaxError!
if x == 10:           # ✅ Correct
    print("x is 10")

# 4. Forgetting to close brackets
# ❌ print("Hello"   # SyntaxError!
# ✅ print("Hello")

# 5. Indentation after colon
# ❌ if True:
# print("No indent")  # IndentationError!
if True:
    print("Properly indented")  # ✅


# =========================================================
# ✏️  EXERCISE (Complete in exercise_syntax_and_style.py):
# =========================================================
"""
You'll be given badly-formatted code to refactor into PEP 8 style.
"""

# =========================================================
# 📋 ASSIGNMENT:
# =========================================================
"""
BUILD: PEP 8 Code Reviewer

Take this BADLY FORMATTED code and refactor it to follow PEP 8:

BEFORE (ugly code):
─────────────────────────────────────────────
import os,sys,json
x=10;y=20;z=30
def MyFunction(A,B,C):
  result=A+B+C
  if result>50:
   print("big number")
  elif result>20:
   print( "medium" )
  else:
   print("small")
  return result
class my_class:
 def __init__(self,Name,AGE):
  self.Name=Name
  self.AGE=AGE
 def Display(self):
  print(self.Name+" is "+str(self.AGE)+" years old")
MyFunction(x,y,z)
obj=my_class("Alice",25)
obj.Display()
─────────────────────────────────────────────

AFTER: Rewrite with proper PEP 8 formatting:
- snake_case names
- 4-space indentation
- Spaces around operators
- One import per line
- Docstrings for functions and class
- Meaningful variable names
- Proper blank lines
"""

# =========================================================
# ✅ CHECKLIST:
# =========================================================
"""
□ 4-space indentation used consistently
□ Variables and functions use snake_case
□ Constants use UPPER_SNAKE_CASE
□ Spaces around all operators (=, +, >, etc.)
□ Comments explain WHY, not WHAT
□ No lines exceed 79 characters
□ Functions have docstrings
□ Code passes: python -m py_compile filename.py
"""

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. PEP 8 is the law of Python — follow it religiously
2. 4 spaces for indentation, NEVER tabs
3. snake_case for everything except classes (PascalCase)
4. Good comments explain WHY, not WHAT
5. Use a linter (flake8) and formatter (black) to automate style
6. Clean code = professional code = fewer bugs
"""

# =========================================================
# 🛠️ TOOLS TO INSTALL:
# =========================================================
"""
pip install black       # Auto-formatter
pip install flake8      # Linter (finds style errors)
pip install isort       # Sorts imports

USAGE:
  black my_script.py        # Auto-format the file
  flake8 my_script.py       # Check for style errors
  isort my_script.py        # Sort imports
"""

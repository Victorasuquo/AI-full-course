"""
===========================================================
📘 LESSON 1.1: INTRODUCTION TO PYTHON
===========================================================
Week 1 | Day 1 | Estimated Time: 45-60 minutes
Level: Absolute Beginner
===========================================================

🎯 LEARNING OBJECTIVES:
    After this lesson, you will be able to:
    1. Understand what Python is and why it's popular
    2. Write and run your first Python program
    3. Use the print() function with different arguments
    4. Understand the Python interpreter and REPL
    5. Work with comments and basic documentation

📚 THEORY:
    Python is a high-level, interpreted, general-purpose
    programming language created by Guido van Rossum in 1991.

    WHY PYTHON?
    ─────────────────────────────────────────────
    - Readable syntax (reads like English)
    - Massive ecosystem (300,000+ packages on PyPI)
    - Used in: Web dev, Data Science, AI/ML, Automation
    - Top language on GitHub, StackOverflow, and TIOBE Index
    - Companies: Google, Netflix, Instagram, Spotify, NASA

    HOW PYTHON WORKS:
    ─────────────────────────────────────────────
    1. You write code in a .py file (source code)
    2. Python interpreter reads the file top to bottom
    3. Each line is compiled to bytecode (.pyc files)
    4. The Python Virtual Machine (PVM) executes bytecode
    5. Output appears in your terminal/console

    KEY CONCEPTS:
    ─────────────────────────────────────────────
    - Interpreted: No separate compilation step (unlike C/Java)
    - Dynamically typed: Variables don't need type declarations
    - Indentation-based: Uses whitespace instead of braces {}
    - Case-sensitive: 'Name' and 'name' are different variables
===========================================================
"""

# =========================================================
# 📝 EXAMPLE 1: Your Very First Python Program
# =========================================================
# The print() function outputs text to the console.
# It's the most fundamental function in Python.

print("Hello, World!")
print("Welcome to the AI/ML Python Program!")

# =========================================================
# 📝 EXAMPLE 2: print() with Multiple Arguments
# =========================================================
# print() can take multiple arguments separated by commas.
# By default, it adds a space between each argument.

print("My name is", "Python", "and I am version", 3)

# Change the separator using the 'sep' parameter
print("2026", "02", "12", sep="-")       # Output: 2026-02-12
print("A", "B", "C", "D", sep=" → ")     # Output: A → B → C → D

# Change the ending character using 'end'
print("Loading", end="...")
print("Done!")                            # Output: Loading...Done!

# =========================================================
# 📝 EXAMPLE 3: Comments in Python
# =========================================================
# Single-line comments start with #
# They are IGNORED by the interpreter — for humans only!

# This is a single-line comment
print("Comments are ignored by Python")  # inline comment

"""
This is a multi-line comment (technically a docstring).
Use triple quotes for longer explanations.
Commonly used at the top of files, functions, and classes.
"""

# =========================================================
# 📝 EXAMPLE 4: The input() Function
# =========================================================
# input() pauses the program and waits for user input.
# It ALWAYS returns a string, even if you type a number.

# Uncomment the lines below to try interactive input:
# name = input("What is your name? ")
# print("Hello,", name, "! Welcome to Python!")

# =========================================================
# 📝 EXAMPLE 5: Escape Characters
# =========================================================
# Special characters that start with backslash \

print("Line 1\nLine 2")              # \n = new line
print("Column1\tColumn2")            # \t = tab
print("She said \"Hello!\"")         # \" = quote inside string
print("File path: C:\\Users\\Docs")  # \\ = literal backslash
print("Unicode: \u2764 \u2605")      # Unicode: ❤ ★

# =========================================================
# 📝 EXAMPLE 6: Python as a Calculator
# =========================================================
# Python can do math directly inside print()

print("Addition:       ", 5 + 3)     # 8
print("Subtraction:    ", 10 - 4)    # 6
print("Multiplication: ", 6 * 7)     # 42
print("Division:       ", 15 / 4)    # 3.75 (always float)
print("Integer Division:", 15 // 4)  # 3   (floor division)
print("Modulo (remainder):", 15 % 4) # 3
print("Exponent:       ", 2 ** 10)   # 1024


# =========================================================
# ✏️  EXERCISE (Complete in exercise_intro_to_python.py):
# =========================================================
"""
1. Print your full name
2. Print your age on a separate line
3. Print "I am learning Python in 2026!"
4. Print a decorative box:
       +-------------------+
       |  Hello, World!    |
       +-------------------+
5. Use sep and end parameters in at least one print statement
"""

# =========================================================
# 📋 ASSIGNMENT (Complete after the lesson):
# =========================================================
"""
BUILD: Personal Introduction Script

Create a script called 'my_intro.py' that:
  1. Prints a decorative header (use ═ or ★ characters)
  2. Displays your name, age, city, and favorite hobby
  3. Prints 3 reasons why you want to learn Python
  4. Uses at least: \n, \t, sep, end, and a multi-line string
  5. Ends with a motivational quote about programming

EXPECTED OUTPUT EXAMPLE:
    ═══════════════════════════════════════
    ★ ABOUT ME ★
    ═══════════════════════════════════════
    Name:    John Doe
    Age:     22
    City:    Lagos, Nigeria
    Hobby:   Playing Chess

    WHY I'M LEARNING PYTHON:
      1. To build AI applications
      2. To analyze data for my research
      3. To automate boring tasks

    "The best way to predict the future is to create it."
    ═══════════════════════════════════════
"""

# =========================================================
# ✅ CHECKLIST — A Good Solution Should Have:
# =========================================================
"""
□ Uses print() correctly with different argument types
□ Demonstrates sep and end parameters
□ Includes at least 2 escape characters (\n, \t, etc.)
□ Uses both single-line and multi-line comments
□ Code runs without errors
□ Output is clean, readable, and well-formatted
"""

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. print() is your primary output function
2. Comments (#) explain code — use them generously
3. Python reads code top-to-bottom, line-by-line
4. input() gets data from users (returns strings)
5. Escape characters (\n, \t, \\) add special formatting
6. Python is case-sensitive and indentation-sensitive
"""

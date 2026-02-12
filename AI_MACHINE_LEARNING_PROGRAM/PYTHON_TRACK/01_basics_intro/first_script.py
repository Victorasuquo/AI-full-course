"""
===========================================================
📘 LESSON 1.2: YOUR FIRST REAL PYTHON SCRIPT
===========================================================
Week 1 | Day 1 | Estimated Time: 45-60 minutes
Level: Absolute Beginner
===========================================================

🎯 LEARNING OBJECTIVES:
    After this lesson, you will be able to:
    1. Create and store data in variables
    2. Understand Python's basic data types (str, int, float, bool)
    3. Use the type() function to inspect variables
    4. Perform type conversion (casting)
    5. Build a simple interactive script

📚 THEORY:
    VARIABLES — Named Containers for Data
    ─────────────────────────────────────────────
    A variable is a name that refers to a value stored in memory.
    In Python, you create a variable by simply assigning a value:

        name = "Alice"      # str  (text)
        age = 25             # int  (whole number)
        height = 5.7         # float (decimal number)
        is_student = True    # bool (True or False)

    NAMING RULES:
    ─────────────────────────────────────────────
    ✅ Must start with a letter or underscore (_)
    ✅ Can contain letters, numbers, underscores
    ✅ Use snake_case for variables: my_variable_name
    ❌ Cannot start with a number: 1name ← INVALID
    ❌ Cannot use reserved words: if, for, class, True, etc.
    ❌ Cannot contain spaces or special characters: my-var ← INVALID

    PYTHON'S CORE DATA TYPES:
    ─────────────────────────────────────────────
    str     → "hello"    Text / strings
    int     → 42         Whole numbers (no decimal)
    float   → 3.14       Decimal numbers
    bool    → True/False Logical values
    None    → None       Represents "nothing" / absence of value

    DYNAMIC TYPING:
    ─────────────────────────────────────────────
    Python figures out the type automatically.
    You don't need to declare types like in Java or C.
        x = 10       # Python knows x is an int
        x = "hello"  # Now x is a str — totally fine!
===========================================================
"""

# =========================================================
# 📝 EXAMPLE 1: Creating Variables
# =========================================================

first_name = "Ada"
last_name = "Lovelace"
age = 36
gpa = 3.95
is_enrolled = True
middle_name = None  # We don't know it yet

print("Name:", first_name, last_name)
print("Age:", age)
print("GPA:", gpa)
print("Enrolled:", is_enrolled)
print("Middle Name:", middle_name)

# =========================================================
# 📝 EXAMPLE 2: The type() Function
# =========================================================
# type() tells you what kind of data a variable holds

print("\n--- Data Types ---")
print(type(first_name))   # <class 'str'>
print(type(age))           # <class 'int'>
print(type(gpa))           # <class 'float'>
print(type(is_enrolled))   # <class 'bool'>
print(type(middle_name))   # <class 'NoneType'>

# Pro tip: Use f-strings for cleaner output
print(f"\n'{first_name}' is of type {type(first_name).__name__}")
print(f"'{age}' is of type {type(age).__name__}")

# =========================================================
# 📝 EXAMPLE 3: Type Conversion (Casting)
# =========================================================
# Convert between types using: str(), int(), float(), bool()

print("\n--- Type Conversion ---")

# String to Integer
age_str = "25"
age_int = int(age_str)
print(f"String '{age_str}' → Integer {age_int}")
print(f"25 + 5 = {age_int + 5}")  # Now we can do math!

# Integer to String
score = 100
score_str = str(score)
print(f"Integer {score} → String '{score_str}'")

# String to Float
price = float("19.99")
print(f"Price as float: {price}")

# Float to Integer (truncates — does NOT round!)
pi = 3.14159
print(f"float {pi} → int {int(pi)}")  # 3, not 3.14

# Bool conversions
print(f"bool(1) = {bool(1)}")       # True
print(f"bool(0) = {bool(0)}")       # False
print(f"bool('') = {bool('')}")     # False (empty string)
print(f"bool('hi') = {bool('hi')}") # True  (non-empty string)

# =========================================================
# 📝 EXAMPLE 4: Multiple Assignment & Swapping
# =========================================================

print("\n--- Multiple Assignment ---")

# Assign multiple variables at once
x, y, z = 10, 20, 30
print(f"x={x}, y={y}, z={z}")

# Same value to multiple variables
a = b = c = 0
print(f"a={a}, b={b}, c={c}")

# Swap two variables (Python makes this elegant!)
x, y = y, x
print(f"After swap: x={x}, y={y}")  # x=20, y=10

# =========================================================
# 📝 EXAMPLE 5: String Concatenation vs print() Commas
# =========================================================

name = "Grace"
age = 28

# Method 1: Comma (auto-converts, adds space)
print("Hello,", name, "you are", age)

# Method 2: Concatenation (must convert manually)
print("Hello, " + name + " you are " + str(age))

# Method 3: f-strings (BEST — clean, powerful, modern)
print(f"Hello, {name} you are {age}")

# Method 4: .format() (older style, still works)
print("Hello, {} you are {}".format(name, age))

# =========================================================
# 📝 EXAMPLE 6: Building a Simple Interactive Script
# =========================================================
print("\n" + "=" * 40)
print("📝 SIMPLE PROFILE CARD GENERATOR")
print("=" * 40)

# Uncomment the block below to run interactively:
# user_name = input("Enter your name: ")
# user_age = input("Enter your age: ")     # Always returns string!
# user_city = input("Enter your city: ")
#
# # Convert age to int for math
# user_age = int(user_age)
# birth_year = 2026 - user_age
#
# print("\n┌──────────────────────────────┐")
# print(f"│ Name:  {user_name:<22}│")
# print(f"│ Age:   {user_age:<22}│")
# print(f"│ City:  {user_city:<22}│")
# print(f"│ Born:  ~{birth_year:<21}│")
# print("└──────────────────────────────┘")


# =========================================================
# ✏️  EXERCISE (Complete in exercise_first_script.py):
# =========================================================
"""
Build a "Simple Calculator" script:
1. Ask the user for two numbers (use input())
2. Convert them to float
3. Print the sum, difference, product, and quotient
4. Display results in a formatted table
"""

# =========================================================
# 📋 ASSIGNMENT:
# =========================================================
"""
BUILD: Student ID Card Generator

Create a script 'student_id.py' that:
  1. Asks for: name, student_id, department, year_of_study
  2. Generates an enrollment year (2026 - year_of_study)
  3. Creates an email: first_name.last_name@university.edu
  4. Prints a formatted ID card with borders

EXPECTED OUTPUT:
  ╔══════════════════════════════════╗
  ║      STUDENT IDENTITY CARD       ║
  ╠══════════════════════════════════╣
  ║ Name:       John Doe             ║
  ║ ID:         CS-2024-0042         ║
  ║ Department: Computer Science     ║
  ║ Year:       3rd Year             ║
  ║ Enrolled:   2023                 ║
  ║ Email:      john.doe@uni.edu     ║
  ╚══════════════════════════════════╝
"""

# =========================================================
# ✅ CHECKLIST — A Good Solution Should Have:
# =========================================================
"""
□ Variables with clear, descriptive names (snake_case)
□ Correct use of type conversion (int(), float(), str())
□ f-strings for formatted output
□ Comments explaining each section
□ input() for user interaction
□ Program runs without errors
"""

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. Variables store data — use descriptive snake_case names
2. Python has 4 core types: str, int, float, bool (+ None)
3. type() reveals a variable's data type
4. input() ALWAYS returns a string — cast as needed
5. f-strings are the cleanest way to format output
6. Python supports elegant multiple assignment and swapping
"""

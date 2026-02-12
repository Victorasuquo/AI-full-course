"""
===========================================================
📘 LESSON 2.3: BOOLEANS AND COMPARISONS
===========================================================
Week 2 | Day 2 | Estimated Time: 45-55 minutes
Level: Beginner
===========================================================

🎯 LEARNING OBJECTIVES:
    1. Understand the bool type and True/False values
    2. Master comparison operators (==, !=, <, >, <=, >=)
    3. Use logical operators (and, or, not)
    4. Understand truthy and falsy values
    5. Apply short-circuit evaluation
    6. Use identity operators (is, is not)

📚 THEORY:
    BOOLEANS
    ─────────────────────────────────────────────
    bool is Python's logical type with exactly 2 values:
    True and False (capitalized — Python is case-sensitive!)

    Booleans are the foundation of ALL decision-making in code:
    if/else, while loops, filtering, validation, etc.

    COMPARISON OPERATORS (return bool):
    ─────────────────────────────────────────────
    ==  Equal to           5 == 5   → True
    !=  Not equal to       5 != 3   → True
    <   Less than          3 < 5    → True
    >   Greater than       5 > 3    → True
    <=  Less than or equal 5 <= 5   → True
    >=  Greater/equal      5 >= 3   → True

    LOGICAL OPERATORS:
    ─────────────────────────────────────────────
    and  Both must be True     True and True  → True
    or   At least one True     True or False  → True
    not  Inverts the value     not True       → False

    TRUTHY AND FALSY VALUES:
    ─────────────────────────────────────────────
    FALSY (evaluate to False):
      False, 0, 0.0, "", [], {}, set(), None, 0j
    TRUTHY (everything else):
      True, 1, -1, "hello", [1], {a:1}, any non-zero/non-empty
===========================================================
"""

# =========================================================
# 📝 EXAMPLE 1: Boolean Basics
# =========================================================
print("=== Boolean Basics ===")

is_active = True
is_admin = False

print(f"is_active: {is_active} (type: {type(is_active).__name__})")
print(f"is_admin:  {is_admin}")

# Booleans are actually integers! True=1, False=0
print(f"\nTrue + True  = {True + True}")     # 2
print(f"True * 5     = {True * 5}")          # 5
print(f"False + True = {False + True}")      # 1
print(f"int(True)    = {int(True)}")         # 1
print(f"int(False)   = {int(False)}")        # 0

# =========================================================
# 📝 EXAMPLE 2: Comparison Operators
# =========================================================
print("\n=== Comparison Operators ===")

a, b = 10, 20

print(f"a = {a}, b = {b}")
print(f"a == b : {a == b}")    # False
print(f"a != b : {a != b}")    # True
print(f"a < b  : {a < b}")     # True
print(f"a > b  : {a > b}")     # False
print(f"a <= b : {a <= b}")    # True
print(f"a >= b : {a >= b}")    # False

# String comparisons (lexicographic — by ASCII/Unicode order)
print(f"\n'apple' < 'banana': {'apple' < 'banana'}")    # True (a < b)
print(f"'Python' < 'python': {'Python' < 'python'}")    # True (P=80 < p=112)
print(f"'abc' == 'abc':      {'abc' == 'abc'}")          # True
print(f"'abc' < 'abd':       {'abc' < 'abd'}")           # True (c < d)

# Chained comparisons (Pythonic!)
x = 15
print(f"\nx = {x}")
print(f"10 < x < 20: {10 < x < 20}")          # True (between 10 and 20)
print(f"1 < 5 < 10 < 20: {1 < 5 < 10 < 20}")  # True (ascending chain)
print(f"10 <= x <= 20: {10 <= x <= 20}")        # True

# =========================================================
# 📝 EXAMPLE 3: Logical Operators
# =========================================================
print("\n=== Logical Operators: and, or, not ===")

age = 25
has_license = True
has_insurance = False

# and — BOTH must be True
can_drive = age >= 18 and has_license
print(f"Can drive (age>=18 AND license): {can_drive}")  # True

can_drive_legally = age >= 18 and has_license and has_insurance
print(f"Can drive legally (all 3):       {can_drive_legally}")  # False

# or — at least ONE must be True
has_id = False
has_passport = True
can_travel = has_id or has_passport
print(f"\nCan travel (ID OR passport): {can_travel}")  # True

# not — inverts True↔False
is_banned = False
can_enter = not is_banned
print(f"Can enter (NOT banned):      {can_enter}")     # True

# TRUTH TABLES:
print("\n--- AND Truth Table ---")
for x in [True, False]:
    for y in [True, False]:
        print(f"  {str(x):5} and {str(y):5} = {x and y}")

print("\n--- OR Truth Table ---")
for x in [True, False]:
    for y in [True, False]:
        print(f"  {str(x):5} or  {str(y):5} = {x or y}")

print("\n--- NOT Truth Table ---")
for x in [True, False]:
    print(f"  not {str(x):5} = {not x}")

# =========================================================
# 📝 EXAMPLE 4: Truthy and Falsy Values
# =========================================================
print("\n=== Truthy & Falsy ===")

# ALL falsy values in Python:
falsy_values = [False, 0, 0.0, 0j, "", [], (), {}, set(), None]

print("Falsy values:")
for val in falsy_values:
    print(f"  bool({str(val):10}) = {bool(val)}")

# Truthy values — anything not in the falsy list
truthy_values = [True, 1, -1, 3.14, "hello", [1], (1,), {"a": 1}, {1}]

print("\nTruthy values:")
for val in truthy_values:
    print(f"  bool({str(val):15}) = {bool(val)}")

# Real-world: Use truthiness in conditions
name = ""
if name:
    print(f"Hello, {name}!")
else:
    print("Name is empty — please provide a name")

# This is Pythonic (instead of: if len(my_list) > 0)
my_list = [1, 2, 3]
if my_list:
    print(f"List has {len(my_list)} items")

# =========================================================
# 📝 EXAMPLE 5: Short-Circuit Evaluation
# =========================================================
print("\n=== Short-Circuit Evaluation ===")

# Python stops evaluating as soon as the result is determined

# 'and' stops at first False (returns it)
# 'or' stops at first True (returns it)

# This is why 'and' and 'or' return VALUES, not just True/False!
print(f"'' and 'hello':   {'repr: ' + repr('' and 'hello')}")     # '' (first falsy)
print(f"'hi' and 'hello': {'repr: ' + repr('hi' and 'hello')}")   # 'hello' (last truthy)
print(f"'' or 'hello':    {'repr: ' + repr('' or 'hello')}")      # 'hello' (first truthy)
print(f"'hi' or 'hello':  {'repr: ' + repr('hi' or 'hello')}")    # 'hi' (first truthy)

# Real-world: Default values using 'or'
username = ""
display_name = username or "Anonymous"
print(f"\nUsername: '{username}' → Display: '{display_name}'")

username = "Alice"
display_name = username or "Anonymous"
print(f"Username: '{username}' → Display: '{display_name}'")

# Real-world: Guard clause using 'and'
data = None
# result = data and data.upper()  # Won't crash if data is None!

# =========================================================
# 📝 EXAMPLE 6: Identity Operators (is, is not)
# =========================================================
print("\n=== Identity Operators: is, is not ===")

# == checks VALUE equality
# is checks IDENTITY (same object in memory)

a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(f"a == b: {a == b}")     # True  (same values)
print(f"a is b: {a is b}")     # False (different objects!)
print(f"a is c: {a is c}")     # True  (same object!)

print(f"\nid(a): {id(a)}")
print(f"id(b): {id(b)}")      # Different from a
print(f"id(c): {id(c)}")      # Same as a!

# ALWAYS use 'is' for None comparison
x = None
print(f"\nx is None:     {x is None}")        # ✅ Correct
print(f"x is not None: {x is not None}")      # ✅ Correct
# print(f"x == None: {x == None}")            # ❌ Works but BAD practice

# =========================================================
# 📝 EXAMPLE 7: Practical Examples
# =========================================================
print("\n=== Practical Examples ===")

# 1. Password validation
def validate_password(password):
    """Check if password meets requirements."""
    has_length = len(password) >= 8
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)

    is_valid = has_length and has_upper and has_lower and has_digit

    print(f"Password '{password}':")
    print(f"  Length >= 8: {has_length}")
    print(f"  Has upper:   {has_upper}")
    print(f"  Has lower:   {has_lower}")
    print(f"  Has digit:   {has_digit}")
    print(f"  VALID:       {is_valid}")
    return is_valid

validate_password("Py1234567")
print()
validate_password("weak")

# 2. Age group classifier
def classify_age(age):
    """Classify age into groups using chained comparisons."""
    if age < 0:
        return "Invalid"
    elif 0 <= age <= 12:
        return "Child"
    elif 13 <= age <= 17:
        return "Teenager"
    elif 18 <= age <= 64:
        return "Adult"
    else:
        return "Senior"

for test_age in [5, 15, 30, 70, -1]:
    print(f"Age {test_age}: {classify_age(test_age)}")


# =========================================================
# ✏️  EXERCISE (Complete in exercise_booleans_and_comparisons.py):
# =========================================================
"""
1. Build an access control checker (age + membership + ban status)
2. Create a truth table generator for any logical expression
3. Implement a simple eligibility checker (voting, driving, etc.)
"""

# =========================================================
# 📋 ASSIGNMENT:
# =========================================================
"""
BUILD: User Registration Validator

Validate these fields:
  - Username: 3-20 chars, alphanumeric only
  - Email: contains @, has domain, valid TLD
  - Password: 8+ chars, upper+lower+digit required
  - Age: 13-120, must be a number
  - Terms accepted: must be True

Print a detailed validation report for each field.
Show ALL errors, not just the first one.
"""

# =========================================================
# ✅ CHECKLIST:
# =========================================================
"""
□ Understands bool type (True/False)
□ Can use all 6 comparison operators
□ Masters and/or/not logical operators
□ Knows all falsy values in Python
□ Understands short-circuit evaluation
□ Uses 'is' for None checks (not ==)
□ Can chain comparisons (10 < x < 20)
"""

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. bool has exactly 2 values: True and False
2. Comparison operators return bool values
3. 'and' requires ALL True; 'or' requires ANY True
4. Falsy: False, 0, 0.0, "", [], {}, None (empty/zero/None)
5. Short-circuit: 'and'/'or' return values, not just bools
6. Use 'is' for None, use '==' for value comparison
7. Chained comparisons: 10 < x < 20 is Pythonic!
"""

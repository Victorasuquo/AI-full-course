"""
===========================================================
📘 LESSON 3.5: FUNCTIONS — INTRODUCTION
===========================================================
Week 3 | Day 3 | Estimated Time: 55-65 minutes
Level: Beginner
===========================================================

🎯 LEARNING OBJECTIVES:
    1. Define and call functions with def
    2. Understand parameters vs arguments
    3. Use return values effectively
    4. Master default, keyword, and *args/**kwargs
    5. Understand scope (local, global, nonlocal)
    6. Write clean, documented, testable functions

📚 THEORY:
    FUNCTION ANATOMY:
    ─────────────────────────────────────────────
    def function_name(param1, param2="default"):
        '''Docstring: what this function does.'''
        # function body
        return result
    
    PARAMETER TYPES:
    ─────────────────────────────────────────────
    Positional:   def f(a, b)        → f(1, 2)
    Default:      def f(a, b=10)     → f(1)
    Keyword:      def f(a, b)        → f(b=2, a=1)
    *args:        def f(*args)       → f(1, 2, 3)
    **kwargs:     def f(**kwargs)     → f(x=1, y=2)
    
    SCOPE RULES (LEGB):
    ─────────────────────────────────────────────
    L — Local (inside current function)
    E — Enclosing (outer function, if nested)
    G — Global (module level)
    B — Built-in (Python built-ins)
===========================================================
"""

# =========================================================
# 📝 EXAMPLE 1: Defining & Calling Functions
# =========================================================
print("=== Defining Functions ===")

# Simple function — no parameters, no return
def greet():
    """Print a greeting message."""
    print("  Hello, welcome to Python! 🐍")

greet()

# Function with parameters and return value
def add(a, b):
    """Add two numbers and return the result."""
    return a + b

result = add(15, 27)
print(f"\nadd(15, 27) = {result}")

# Multiple return values (returns a tuple)
def min_max(numbers):
    """Return the minimum and maximum of a list."""
    return min(numbers), max(numbers)

lo, hi = min_max([4, 2, 8, 1, 9, 3])
print(f"min_max([4,2,8,1,9,3]) → min={lo}, max={hi}")

# =========================================================
# 📝 EXAMPLE 2: Parameters in Depth
# =========================================================
print("\n=== Parameter Types ===")

# Default parameters
def power(base, exponent=2):
    """Raise base to exponent (default: squared)."""
    return base ** exponent

print(f"power(5)    = {power(5)}")
print(f"power(5, 3) = {power(5, 3)}")

# Keyword arguments — order doesn't matter
def create_profile(name, age, city="Unknown"):
    """Create a user profile string."""
    return f"{name}, age {age}, from {city}"

print(f"\n{create_profile('Alice', 25, city='NYC')}")
print(f"{create_profile(age=30, name='Bob')}")

# *args — variable positional arguments
def total(*args):
    """Sum any number of arguments."""
    print(f"  args = {args} (type: {type(args).__name__})")
    return sum(args)

print(f"\ntotal(1,2,3,4,5) = {total(1, 2, 3, 4, 5)}")

# **kwargs — variable keyword arguments
def build_html_tag(tag, text, **attrs):
    """Build an HTML tag with attributes."""
    attr_str = " ".join(f'{k}="{v}"' for k, v in attrs.items())
    return f"<{tag} {attr_str}>{text}</{tag}>"

html = build_html_tag("a", "Click here", href="https://python.org", target="_blank")
print(f"\n{html}")

# Combining all parameter types
def full_example(required, default="hi", *args, **kwargs):
    """Demonstrate all parameter types together."""
    print(f"  required={required}, default={default}")
    print(f"  args={args}, kwargs={kwargs}")

full_example("a", "b", 1, 2, 3, x=10, y=20)

# =========================================================
# 📝 EXAMPLE 3: Scope & Variable Visibility
# =========================================================
print("\n=== Scope (LEGB) ===")

x = "global"

def outer():
    x = "enclosing"
    
    def inner():
        x = "local"
        print(f"  inner sees: {x}")
    
    inner()
    print(f"  outer sees: {x}")

outer()
print(f"  module sees: {x}")

# Using 'global' and 'nonlocal'
counter = 0

def increment():
    global counter
    counter += 1

increment()
increment()
print(f"\nGlobal counter after 2 increments: {counter}")

def make_counter():
    """Closure with nonlocal."""
    count = 0
    def increment():
        nonlocal count
        count += 1
        return count
    return increment

my_counter = make_counter()
print(f"Counter: {my_counter()}, {my_counter()}, {my_counter()}")

# =========================================================
# 📝 EXAMPLE 4: Docstrings & Type Hints
# =========================================================
print("\n=== Docstrings & Type Hints ===")

def calculate_bmi(weight_kg: float, height_m: float) -> dict:
    """
    Calculate Body Mass Index and return category.
    
    Args:
        weight_kg: Weight in kilograms (must be > 0)
        height_m: Height in meters (must be > 0)
    
    Returns:
        Dictionary with 'bmi' (float) and 'category' (str)
    
    Raises:
        ValueError: If weight or height is non-positive
    
    Example:
        >>> calculate_bmi(70, 1.75)
        {'bmi': 22.86, 'category': 'Normal'}
    """
    if weight_kg <= 0 or height_m <= 0:
        raise ValueError("Weight and height must be positive")
    
    bmi = round(weight_kg / (height_m ** 2), 2)
    
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"
    
    return {"bmi": bmi, "category": category}

result = calculate_bmi(70, 1.75)
print(f"BMI Result: {result}")
print(f"\nDocstring:\n{calculate_bmi.__doc__[:200]}...")

# =========================================================
# 📝 EXAMPLE 5: Functions as First-Class Objects
# =========================================================
print("\n=== Functions as Objects ===")

# Store functions in variables
def square(x): return x ** 2
def cube(x): return x ** 3

# Functions in a list
operations = [square, cube, abs, len]
print(f"square(4) = {operations[0](4)}")
print(f"cube(3)   = {operations[1](3)}")

# Pass function as argument
def apply_to_list(func, items):
    """Apply a function to each item in a list."""
    return [func(item) for item in items]

numbers = [-3, 1, -4, 1, 5, -9]
print(f"\nOriginal:  {numbers}")
print(f"Squared:   {apply_to_list(square, numbers)}")
print(f"Absolute:  {apply_to_list(abs, numbers)}")

# Return function from function
def make_multiplier(factor):
    """Create a function that multiplies by factor."""
    def multiplier(x):
        return x * factor
    return multiplier

double = make_multiplier(2)
triple = make_multiplier(3)
print(f"\ndouble(5) = {double(5)}")
print(f"triple(5) = {triple(5)}")

# =========================================================
# 📝 EXAMPLE 6: Practical Function Design
# =========================================================
print("\n=== Practical Design ===")

# 1. Single Responsibility — each function does ONE thing
def validate_email(email):
    """Check if email format is valid."""
    return "@" in email and "." in email.split("@")[-1]

def validate_password(password):
    """Check password meets strength requirements."""
    return (len(password) >= 8
            and any(c.isupper() for c in password)
            and any(c.isdigit() for c in password))

# 2. Compose small functions into larger workflows
def register_user(email, password, name):
    """Register a new user with validation."""
    errors = []
    
    if not validate_email(email):
        errors.append("Invalid email format")
    if not validate_password(password):
        errors.append("Password too weak")
    if not name.strip():
        errors.append("Name cannot be empty")
    
    if errors:
        return {"success": False, "errors": errors}
    
    return {
        "success": True,
        "user": {"name": name, "email": email}
    }

# Test the workflow
test_cases = [
    ("alice@mail.com", "Str0ngP@ss", "Alice"),
    ("bad-email", "weak", ""),
]

for email, pwd, name in test_cases:
    result = register_user(email, pwd, name)
    status = "✅" if result["success"] else "❌"
    print(f"{status} register({email}): {result}")

# =========================================================
# 📝 EXAMPLE 7: Common Mistakes
# =========================================================
print("\n=== Common Mistakes ===")

# ❌ Mutable default argument
def bad_append(item, lst=[]):     # DANGER — shared across calls!
    lst.append(item)
    return lst

print(f"bad_append(1): {bad_append(1)}")
print(f"bad_append(2): {bad_append(2)}")  # [1, 2] — unexpected!

# ✅ Fix: Use None as default
def good_append(item, lst=None):
    if lst is None:
        lst = []
    lst.append(item)
    return lst

print(f"\ngood_append(1): {good_append(1)}")
print(f"good_append(2): {good_append(2)}")  # [2] — correct!


# =========================================================
# ✏️  EXERCISE (Complete in exercise_functions_intro.py):
# =========================================================
"""
1. Build a math toolkit (factorial, fibonacci, is_prime)
2. Create a text processing pipeline with composable functions
3. Build a simple function-based calculator
"""

# =========================================================
# 📋 ASSIGNMENT:
# =========================================================
"""
BUILD: Student Grade Manager (Function-Based)

Create these functions:
  - add_student(name, grades) → add to student dict
  - calculate_average(grades) → return average
  - get_letter_grade(average) → return A/B/C/D/F
  - class_statistics(students) → min, max, mean, median
  - honor_roll(students) → list of students with A average
  - print_report(students) → formatted report card

No classes — just functions and a dictionary data store.
"""

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. Functions encapsulate reusable logic (DRY principle)
2. Parameters: positional, default, *args, **kwargs
3. Return values can be multiple (tuple unpacking)
4. Scope follows LEGB rule; avoid 'global' when possible
5. Functions are first-class: store, pass, return them
6. Use docstrings + type hints for documentation
7. Never use mutable default arguments (use None instead)
8. Each function should do ONE thing well
"""

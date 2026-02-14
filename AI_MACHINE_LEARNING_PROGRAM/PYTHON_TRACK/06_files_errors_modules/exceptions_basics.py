"""
===========================================================
📘 LESSON 6.3: EXCEPTIONS — BASICS
===========================================================
Week 6 | Day 2 | Estimated Time: 40-50 minutes
Level: Intermediate
===========================================================

🎯 LEARNING OBJECTIVES:
    1. Understand Python's exception hierarchy
    2. Use try/except/else/finally blocks
    3. Catch specific exceptions
    4. Handle multiple exception types
    5. Use raise to throw exceptions
    6. Understand EAFP vs LBYL patterns

📚 THEORY:
    EXCEPTION HIERARCHY (partial):
    ─────────────────────────────────────────────
    BaseException
    └── Exception
        ├── ValueError
        ├── TypeError
        ├── KeyError
        ├── IndexError
        ├── FileNotFoundError (← OSError)
        ├── ZeroDivisionError (← ArithmeticError)
        └── AttributeError
    
    TRY BLOCK FLOW:
    ─────────────────────────────────────────────
    try:      → Code that might fail
    except:   → Handle the error
    else:     → Runs only if NO exception
    finally:  → ALWAYS runs (cleanup)
===========================================================
"""

# =========================================================
# 📝 EXAMPLE 1: Basic try/except
# =========================================================
print("=== Basic try/except ===")

# Without handling
# result = 10 / 0  # ZeroDivisionError!

# With handling
def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print(f"  ❌ Cannot divide {a} by zero")
        return None
    else:
        print(f"  ✅ {a} / {b} = {result}")
        return result
    finally:
        print(f"  📌 Division attempt complete")

safe_divide(10, 3)
safe_divide(10, 0)

# =========================================================
# 📝 EXAMPLE 2: Catching Specific Exceptions
# =========================================================
print("\n=== Specific Exceptions ===")

def process_data(data, index, key):
    """Demonstrate multiple exception types."""
    try:
        item = data[index]
        value = item[key]
        result = int(value)
        return result
    except IndexError:
        print(f"  ❌ Index {index} out of range (list has {len(data)} items)")
    except KeyError:
        print(f"  ❌ Key '{key}' not found in item")
    except ValueError as e:
        print(f"  ❌ Cannot convert to int: {e}")
    except TypeError as e:
        print(f"  ❌ Type error: {e}")
    return None

data = [{"name": "Alice", "age": "30"}, {"name": "Bob", "age": "abc"}]

process_data(data, 0, "age")    # ✅ Works → 30
process_data(data, 5, "age")    # IndexError
process_data(data, 0, "email")  # KeyError
process_data(data, 1, "age")    # ValueError

# =========================================================
# 📝 EXAMPLE 3: Multiple Exceptions in One Block
# =========================================================
print("\n=== Multiple Exceptions ===")

def convert_value(value):
    """Convert various inputs to float."""
    try:
        return float(value)
    except (ValueError, TypeError) as e:
        print(f"  ❌ Cannot convert {value!r}: {type(e).__name__}")
        return 0.0

print(convert_value("3.14"))
print(convert_value("hello"))
print(convert_value(None))
print(convert_value([1, 2]))

# =========================================================
# 📝 EXAMPLE 4: raise — Throwing Exceptions
# =========================================================
print("\n=== Raising Exceptions ===")

def validate_age(age):
    """Validate age with custom error messages."""
    if not isinstance(age, (int, float)):
        raise TypeError(f"Age must be a number, got {type(age).__name__}")
    if age < 0:
        raise ValueError(f"Age cannot be negative: {age}")
    if age > 150:
        raise ValueError(f"Age unreasonably large: {age}")
    return int(age)

# Good inputs
print(f"  Age: {validate_age(25)}")
print(f"  Age: {validate_age(25.5)}")

# Bad inputs
for bad_age in ["twenty", -5, 200]:
    try:
        validate_age(bad_age)
    except (TypeError, ValueError) as e:
        print(f"  ❌ {e}")

# =========================================================
# 📝 EXAMPLE 5: EAFP vs LBYL
# =========================================================
print("\n=== EAFP vs LBYL ===")

user_data = {"name": "Alice", "email": "alice@test.com"}

# LBYL — Look Before You Leap
print("LBYL style:")
if "phone" in user_data:
    print(f"  Phone: {user_data['phone']}")
else:
    print("  Phone not available")

# EAFP — Easier to Ask Forgiveness than Permission (Pythonic!)
print("EAFP style:")
try:
    print(f"  Phone: {user_data['phone']}")
except KeyError:
    print("  Phone not available")

# Another EAFP example
def parse_int(s):
    """EAFP: just try it."""
    try:
        return int(s)
    except (ValueError, TypeError):
        return None

print(f"\nparse_int('42') = {parse_int('42')}")
print(f"parse_int('abc') = {parse_int('abc')}")

# =========================================================
# 📝 EXAMPLE 6: Exception Chaining & Context
# =========================================================
print("\n=== Exception Chaining ===")

def load_config(path):
    """Load config, wrapping low-level errors."""
    try:
        with open(path, "r") as f:
            import json
            return json.load(f)
    except FileNotFoundError as e:
        raise RuntimeError(f"Config file missing: {path}") from e
    except json.JSONDecodeError as e:
        raise RuntimeError(f"Invalid JSON in {path}") from e

try:
    load_config("/nonexistent/config.json")
except RuntimeError as e:
    print(f"  ❌ {e}")
    print(f"  Caused by: {e.__cause__}")

# =========================================================
# 📝 EXAMPLE 7: Practical — Robust Input Loop
# =========================================================
print("\n=== Robust Input ===")

def get_validated_number(prompt, min_val=None, max_val=None, default=None):
    """
    Simulated robust input with validation.
    (Using predefined values instead of input() for demo)
    """
    test_inputs = ["abc", "-5", "150", "42"]
    
    for attempt, value in enumerate(test_inputs, 1):
        print(f"  Attempt {attempt}: '{value}'")
        try:
            num = float(value)
            if min_val is not None and num < min_val:
                raise ValueError(f"Must be >= {min_val}")
            if max_val is not None and num > max_val:
                raise ValueError(f"Must be <= {max_val}")
            print(f"  ✅ Accepted: {num}")
            return num
        except ValueError as e:
            print(f"  ❌ Invalid: {e}")
    
    print(f"  Using default: {default}")
    return default

result = get_validated_number("Enter age: ", min_val=0, max_val=120, default=25)
print(f"  Final result: {result}")


# =========================================================
# ✏️  EXERCISE: exercise_exceptions_basics.py
# =========================================================

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. Always catch specific exceptions, not bare 'except:'
2. try/except/else/finally: else=success, finally=always
3. Use 'raise' to throw exceptions with clear messages
4. EAFP (try/except) is more Pythonic than LBYL (if/else)
5. Chain exceptions with 'raise ... from ...'
6. Exception info: type(e).__name__, str(e), e.__cause__
7. Validate inputs early, fail fast with descriptive errors
"""

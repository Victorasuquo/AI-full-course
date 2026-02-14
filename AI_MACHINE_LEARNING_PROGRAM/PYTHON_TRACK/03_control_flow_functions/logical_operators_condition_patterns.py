"""
===========================================================
📘 LESSON 3.2: LOGICAL OPERATORS & CONDITION PATTERNS
===========================================================
Week 3 | Day 1 | Estimated Time: 45-55 minutes
Level: Beginner
===========================================================

🎯 LEARNING OBJECTIVES:
    1. Master complex logical expressions
    2. Apply De Morgan's Laws for simplification
    3. Use common condition patterns (flag, sentinel, state)
    4. Avoid common boolean logic mistakes
    5. Build multi-criteria decision systems

📚 THEORY:
    OPERATOR PRECEDENCE (for conditions):
    ─────────────────────────────────────────────
    1. ()         Parentheses (highest)
    2. not        Logical NOT
    3. and        Logical AND
    4. or         Logical OR (lowest)
    
    DE MORGAN'S LAWS (simplify negations):
    ─────────────────────────────────────────────
    not (A and B) ≡ (not A) or (not B)
    not (A or B)  ≡ (not A) and (not B)
    
    COMMON PATTERNS:
    ─────────────────────────────────────────────
    Flag Pattern:     Use a boolean to track state
    Sentinel Pattern: Use a special value to signal stop
    State Machine:    Variable tracks current state
    Validation Chain: Multiple checks in sequence
===========================================================
"""

# =========================================================
# 📝 EXAMPLE 1: Operator Precedence
# =========================================================
print("=== Operator Precedence ===")

x, y, z = True, False, True

# Without parentheses — follows precedence: not > and > or
result1 = x or y and z         # x or (y and z) → True or False → True
result2 = not x or y           # (not x) or y → False or False → False
result3 = not (x or y)         # not (True or False) → not True → False

print(f"True or False and True  = {result1}  (and binds tighter)")
print(f"not True or False       = {result2}  (not binds tightest)")
print(f"not (True or False)     = {result3}  (parentheses override)")

# Always use parentheses for clarity!
age = 25
income = 50000
has_job = True
result = (age >= 21) and (income >= 40000 or has_job)
print(f"\nEligible: {result}")

# =========================================================
# 📝 EXAMPLE 2: De Morgan's Laws
# =========================================================
print("\n=== De Morgan's Laws ===")

a, b = True, False

# Law 1: not (A and B) ≡ (not A) or (not B)
print(f"not (True and False)       = {not (a and b)}")
print(f"(not True) or (not False)  = {(not a) or (not b)}")
print(f"Same? {not (a and b) == ((not a) or (not b))}")

# Law 2: not (A or B) ≡ (not A) and (not B)
print(f"\nnot (True or False)        = {not (a or b)}")
print(f"(not True) and (not False) = {(not a) and (not b)}")
print(f"Same? {not (a or b) == ((not a) and (not b))}")

# Practical use: Simplify complex negations
is_weekend = True
is_holiday = False

# Complex way
if not (is_weekend or is_holiday):
    print("Regular workday")

# Simplified with De Morgan's
if not is_weekend and not is_holiday:
    print("Regular workday")
else:
    print("Day off!")

# =========================================================
# 📝 EXAMPLE 3: Flag Pattern
# =========================================================
print("\n=== Flag Pattern ===")

def has_duplicates(items):
    """Check if a list has any duplicate values."""
    found_duplicate = False  # Flag
    
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i] == items[j]:
                found_duplicate = True
                break
        if found_duplicate:
            break
    
    return found_duplicate

print(f"[1,2,3,4,5] has duplicates: {has_duplicates([1,2,3,4,5])}")
print(f"[1,2,3,2,5] has duplicates: {has_duplicates([1,2,3,2,5])}")

# =========================================================
# 📝 EXAMPLE 4: Validation Chain Pattern
# =========================================================
print("\n=== Validation Chain ===")

def validate_registration(username, email, password, age):
    """Validate all fields and collect ALL errors."""
    errors = []
    
    # Username checks
    if not username:
        errors.append("Username is required")
    elif len(username) < 3:
        errors.append("Username must be 3+ characters")
    elif not username.isalnum():
        errors.append("Username must be alphanumeric")
    
    # Email checks
    if not email:
        errors.append("Email is required")
    elif "@" not in email:
        errors.append("Email must contain @")
    elif "." not in email.split("@")[-1]:
        errors.append("Email domain must contain .")
    
    # Password checks
    if len(password) < 8:
        errors.append("Password must be 8+ characters")
    if not any(c.isupper() for c in password):
        errors.append("Password needs an uppercase letter")
    if not any(c.isdigit() for c in password):
        errors.append("Password needs a digit")
    
    # Age check
    if not isinstance(age, int) or age < 13:
        errors.append("Must be at least 13 years old")
    
    if errors:
        return False, errors
    return True, ["Registration successful!"]

# Test cases
tests = [
    ("alice", "alice@mail.com", "Secure123", 20),
    ("ab", "invalid", "weak", 10),
    ("bob123", "bob@test.co", "StrongP@ss1", 25),
]

for username, email, password, age in tests:
    valid, messages = validate_registration(username, email, password, age)
    status = "✅" if valid else "❌"
    print(f"\n{status} User: {username}")
    for msg in messages:
        print(f"   {'✓' if valid else '✗'} {msg}")

# =========================================================
# 📝 EXAMPLE 5: State Machine Pattern
# =========================================================
print("\n=== State Machine ===")

def process_order(actions):
    """Simulate order processing with state transitions."""
    state = "PENDING"
    valid_transitions = {
        "PENDING": ["CONFIRMED", "CANCELLED"],
        "CONFIRMED": ["SHIPPED", "CANCELLED"],
        "SHIPPED": ["DELIVERED"],
        "DELIVERED": [],
        "CANCELLED": [],
    }
    
    print(f"Order starts: {state}")
    for action in actions:
        if action in valid_transitions.get(state, []):
            state = action
            print(f"  → {state}")
        else:
            print(f"  ✗ Cannot go from {state} to {action}")
    
    print(f"Final state: {state}")

process_order(["CONFIRMED", "SHIPPED", "DELIVERED"])
print()
process_order(["CONFIRMED", "CANCELLED", "SHIPPED"])

# =========================================================
# 📝 EXAMPLE 6: Common Mistakes to Avoid
# =========================================================
print("\n=== Common Mistakes ===")

# ❌ Mistake 1: Using 'is' instead of '==' for values
a = 1000
b = 1000
print(f"a == b: {a == b}")    # True (values equal)
print(f"a is b: {a is b}")    # May be False! (different objects)

# ❌ Mistake 2: Unnecessary boolean comparison
x = True
# BAD:  if x == True:
# GOOD: if x:

# ❌ Mistake 3: Using 'or' wrong in multiple checks
# BAD:  if name == "Alice" or "Bob":    ← ALWAYS True!
# GOOD: if name == "Alice" or name == "Bob":
# BEST: if name in ("Alice", "Bob"):
name = "Charlie"
print(f"\n'Charlie' in ('Alice','Bob'): {name in ('Alice', 'Bob')}")

# ❌ Mistake 4: Mutable default arguments
# BAD:  def add_item(item, lst=[]):
# GOOD: def add_item(item, lst=None):
#           if lst is None: lst = []


# =========================================================
# ✏️  EXERCISE (Complete in exercise_logical_operators_...py):
# =========================================================
"""
1. Build a subscription plan selector with complex rules
2. Implement a simple rule engine
3. Create a multi-criteria search filter
"""

# =========================================================
# 📋 ASSIGNMENT:
# =========================================================
"""
BUILD: Eligibility Rule Engine

Create a system that checks eligibility for multiple programs:
  - Scholarship: GPA >= 3.5, income < 50000, enrolled
  - Student Loan: enrolled, age 18-65, not defaulted
  - Housing Aid: income < 30000, dependents > 0
  - Work Study: enrolled, GPA >= 2.5, hours < 20

Input: student profile dict
Output: list of eligible programs with reasons
"""

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. Precedence: not > and > or — use () for clarity
2. De Morgan's: not(A and B) = not A or not B
3. Flag pattern: boolean tracks state across iterations
4. Validation chains collect ALL errors, not just first
5. State machines model valid transitions
6. Use 'in' for multiple value checks, not chained 'or'
7. Never compare booleans with == True/False
"""

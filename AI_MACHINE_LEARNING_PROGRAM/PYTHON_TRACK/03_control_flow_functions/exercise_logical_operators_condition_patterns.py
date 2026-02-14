"""
===========================================================
✏️  EXERCISE 3.2: LOGICAL OPERATORS & CONDITION PATTERNS
===========================================================
Complete each task. Run the file to test your solutions.
===========================================================
"""

# =========================================================
# TASK 1: Insurance Eligibility Checker
# =========================================================
"""
Determine insurance eligibility and premium tier:

Rules:
  - Must be age 18-75
  - Must have valid license (is_licensed=True)
  - Must have NO DUI record (has_dui=False)
  
Premium Tiers (if eligible):
  - "low"    : age 25-65, 0 accidents, 3+ years experience
  - "medium" : age 18-24 or 66-75, OR 1-2 accidents
  - "high"   : 3+ accidents (but still eligible if < 5)
  - "denied" : 5+ accidents, or fails basic requirements

Return: (eligible: bool, tier: str, reason: str)

Expected:
  check_insurance(30, True, False, 0, 5)  → (True, "low", "Standard coverage")
  check_insurance(16, True, False, 0, 1)  → (False, "denied", "Under 18")
"""

def check_insurance(age, is_licensed, has_dui, accidents, years_exp):
    # YOUR CODE HERE
    pass

# Test
print("=== Task 1: Insurance ===")
ins_tests = [
    (30, True, False, 0, 5),
    (16, True, False, 0, 1),
    (22, True, False, 1, 2),
    (50, False, False, 0, 10),
    (40, True, True, 0, 8),
    (35, True, False, 6, 10),
]
for args in ins_tests:
    result = check_insurance(*args)
    print(f"  check_insurance{args} → {result}")


# =========================================================
# TASK 2: Password Strength Analyzer
# =========================================================
"""
Analyze password and return strength score (0-100) and feedback.

Scoring:
  - Length >= 8:     +20 pts
  - Length >= 12:    +10 bonus
  - Length >= 16:    +10 bonus
  - Has uppercase:   +15 pts
  - Has lowercase:   +15 pts
  - Has digit:       +15 pts
  - Has special (!@#$%^&*):  +15 pts
  - No common patterns (123, abc, password, qwerty): +10 pts
  - Mixed case (not all same): already counted above

Strength labels:
  0-30: "weak", 31-60: "fair", 61-80: "strong", 81-100: "excellent"

Return: (score, label, [list of suggestions])

Expected:
  analyze_password("abc")    → (15, "weak", [...suggestions...])
  analyze_password("Str0ng!Pass99") → (90+, "excellent", [])
"""

def analyze_password(password):
    # YOUR CODE HERE
    pass

# Test
print("\n=== Task 2: Password Strength ===")
pwd_tests = ["abc", "password", "Hello123", "Str0ng!Pass99", "aB1!xyzqwertyuiop"]
for pwd in pwd_tests:
    result = analyze_password(pwd)
    print(f"  '{pwd}' → {result}")


# =========================================================
# TASK 3: Smart Traffic Light Controller
# =========================================================
"""
Determine traffic light action based on multiple conditions:

Inputs:
  - light: "red", "yellow", "green"
  - is_emergency_vehicle: bool
  - pedestrian_waiting: bool
  - time_in_state: int (seconds in current light state)
  - traffic_density: "low", "medium", "high"

Rules:
  1. Emergency vehicles can ALWAYS proceed (return "proceed")
  2. Red light: "stop" (but if time > 120s, flag as "malfunction")
  3. Yellow light: "caution" if time < 5s, else "stop"
  4. Green light:
     - If pedestrian waiting AND time > 30s: "prepare_to_stop"
     - If high traffic AND time < 60s: "proceed"
     - If low traffic AND time > 45s: "prepare_to_stop"
     - Default: "proceed"

Return: (action, reason)
"""

def traffic_controller(light, is_emergency, ped_waiting, time_in_state, density):
    # YOUR CODE HERE
    pass

# Test
print("\n=== Task 3: Traffic Light ===")
tl_tests = [
    ("red", True, False, 10, "low"),
    ("red", False, False, 150, "low"),
    ("yellow", False, False, 3, "medium"),
    ("green", False, True, 35, "medium"),
    ("green", False, False, 50, "low"),
]
for args in tl_tests:
    result = traffic_controller(*args)
    print(f"  traffic{args[:3]}... → {result}")


# =========================================================
# TASK 4: De Morgan's Simplification Practice
# =========================================================
"""
Rewrite each expression using De Morgan's Laws.
The simplified version should produce the SAME result.
Do NOT use 'not' with 'and'/'or' inside parentheses.

Fill in the simplified versions below.
"""

print("\n=== Task 4: De Morgan's Laws ===")

# Test values
a, b, c = True, False, True

# Expression 1: not (a and b)
original_1 = not (a and b)
simplified_1 = None  # YOUR CODE: rewrite using De Morgan's
# simplified_1 = ...

# Expression 2: not (a or b or c)
original_2 = not (a or b or c)
simplified_2 = None  # YOUR CODE: rewrite using De Morgan's
# simplified_2 = ...

# Expression 3: not (a and (b or c))
original_3 = not (a and (b or c))
simplified_3 = None  # YOUR CODE: rewrite using De Morgan's
# simplified_3 = ...

# Expression 4: not ((a or b) and (b or c))
original_4 = not ((a or b) and (b or c))
simplified_4 = None  # YOUR CODE: rewrite using De Morgan's
# simplified_4 = ...

expressions = [
    ("not (a and b)", original_1, simplified_1),
    ("not (a or b or c)", original_2, simplified_2),
    ("not (a and (b or c))", original_3, simplified_3),
    ("not ((a or b) and (b or c))", original_4, simplified_4),
]
for desc, orig, simp in expressions:
    match = "✅" if orig == simp else "❌"
    print(f"  {match} {desc}: original={orig}, simplified={simp}")


# =========================================================
# TASK 5: Multi-Criteria Search Filter
# =========================================================
"""
Filter a list of products based on multiple criteria.
ALL provided criteria must match (AND logic).
Criteria not provided (None) should be ignored.

Products are dicts: {"name", "category", "price", "rating", "in_stock"}

def filter_products(products, category=None, min_price=None, 
                    max_price=None, min_rating=None, in_stock_only=False):
    Return list of matching products.

Expected:
  filter_products(products, category="Electronics", max_price=500)
  → returns electronics under $500
"""

products = [
    {"name": "Laptop", "category": "Electronics", "price": 999, "rating": 4.5, "in_stock": True},
    {"name": "Mouse", "category": "Electronics", "price": 25, "rating": 4.2, "in_stock": True},
    {"name": "Desk", "category": "Furniture", "price": 350, "rating": 4.0, "in_stock": False},
    {"name": "Chair", "category": "Furniture", "price": 200, "rating": 4.7, "in_stock": True},
    {"name": "Monitor", "category": "Electronics", "price": 450, "rating": 4.8, "in_stock": True},
    {"name": "Keyboard", "category": "Electronics", "price": 75, "rating": 3.9, "in_stock": False},
    {"name": "Lamp", "category": "Furniture", "price": 45, "rating": 4.1, "in_stock": True},
]

def filter_products(products, category=None, min_price=None,
                    max_price=None, min_rating=None, in_stock_only=False):
    # YOUR CODE HERE
    pass

# Test
print("\n=== Task 5: Product Filter ===")
r1 = filter_products(products, category="Electronics", max_price=500)
r2 = filter_products(products, min_rating=4.5, in_stock_only=True)
r3 = filter_products(products, category="Furniture", min_price=100, max_price=400)

for label, result in [("Electronics ≤$500", r1), ("Rating≥4.5 in stock", r2), 
                       ("Furniture $100-$400", r3)]:
    names = [p["name"] for p in (result or [])]
    print(f"  {label}: {names}")


# =========================================================
# 🧪 TEST YOURSELF — Run this file!
# =========================================================
print("\n" + "=" * 50)
print("Review the output above to check your work!")
print("=" * 50)

# =========================================================
# 📤 SUBMISSION: Save and submit this file.
# =========================================================

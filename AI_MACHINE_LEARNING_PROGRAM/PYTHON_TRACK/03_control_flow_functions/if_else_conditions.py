"""
===========================================================
📘 LESSON 3.1: IF/ELSE CONDITIONS
===========================================================
Week 3 | Day 1 | Estimated Time: 50-60 minutes
Level: Beginner
===========================================================

🎯 LEARNING OBJECTIVES:
    1. Write if, elif, and else statements
    2. Handle multiple conditions and nested conditions
    3. Use ternary (conditional) expressions
    4. Apply guard clauses and early returns
    5. Build real-world decision trees

📚 THEORY:
    CONDITIONAL STATEMENTS let your program make decisions.
    ─────────────────────────────────────────────
    if condition:        ← checked first
        do_something
    elif condition2:     ← checked if 'if' was False
        do_other
    else:                ← runs if ALL above were False
        do_default

    KEY RULES:
    - Colon : after every condition
    - Indented body (4 spaces)
    - elif/else are OPTIONAL
    - Only ONE branch executes (first True wins)
    - Conditions are evaluated top-to-bottom
===========================================================
"""

# =========================================================
# 📝 EXAMPLE 1: Basic if/elif/else
# =========================================================
print("=== Basic if/elif/else ===")

temperature = 35

if temperature >= 35:
    print(f"{temperature}°C — 🔥 It's extremely hot!")
elif temperature >= 25:
    print(f"{temperature}°C — ☀️ It's warm and pleasant")
elif temperature >= 15:
    print(f"{temperature}°C — 🌤️ It's cool")
elif temperature >= 0:
    print(f"{temperature}°C — ❄️ It's cold")
else:
    print(f"{temperature}°C — 🥶 It's freezing!")

# =========================================================
# 📝 EXAMPLE 2: Nested Conditions
# =========================================================
print("\n=== Nested Conditions ===")

age = 20
has_id = True
is_vip = False

if age >= 18:
    if has_id:
        if is_vip:
            print("Welcome to the VIP section!")
        else:
            print("Welcome! Enjoy the general area.")
    else:
        print("Sorry, you need to show ID.")
else:
    print(f"Sorry, you must be 18+. You are {age}.")

# =========================================================
# 📝 EXAMPLE 3: Multiple Conditions with and/or
# =========================================================
print("\n=== Multiple Conditions ===")

score = 85
attendance = 92
extra_credit = True

# Complex condition with and/or
if score >= 90 and attendance >= 90:
    grade = "A"
elif score >= 80 and attendance >= 80:
    grade = "B"
elif score >= 70 or (score >= 60 and extra_credit):
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Score: {score}, Attendance: {attendance}%")
print(f"Grade: {grade}")

# =========================================================
# 📝 EXAMPLE 4: Ternary (Conditional) Expression
# =========================================================
print("\n=== Ternary Expression ===")

age = 20

# Traditional way
if age >= 18:
    status = "adult"
else:
    status = "minor"

# Ternary way — same result, one line!
status = "adult" if age >= 18 else "minor"
print(f"Age {age}: {status}")

# Ternary in f-strings
print(f"Can vote: {'Yes' if age >= 18 else 'No'}")
print(f"Category: {'senior' if age >= 65 else 'adult' if age >= 18 else 'minor'}")

# Ternary with function calls
numbers = [3, 7, 2, 9, 4]
result = max(numbers) if numbers else 0  # Guard against empty list
print(f"Max: {result}")

# =========================================================
# 📝 EXAMPLE 5: Guard Clauses (Early Return Pattern)
# =========================================================
print("\n=== Guard Clauses ===")

def process_order(item, quantity, balance):
    """Process an order with validation guards."""
    # Guard clauses — handle errors first, exit early
    if not item:
        return "❌ Error: Item name required"
    if quantity <= 0:
        return "❌ Error: Quantity must be positive"
    if balance <= 0:
        return "❌ Error: Insufficient balance"

    # Happy path — all validations passed
    price = quantity * 9.99
    if price > balance:
        return f"❌ Error: Need ${price:.2f}, have ${balance:.2f}"

    return f"✅ Ordered {quantity}x {item} for ${price:.2f}"

print(process_order("Widget", 3, 50.00))
print(process_order("", 1, 10.00))
print(process_order("Widget", -1, 10.00))
print(process_order("Widget", 100, 5.00))

# =========================================================
# 📝 EXAMPLE 6: Real-World Decision Tree
# =========================================================
print("\n=== Loan Eligibility Checker ===")

def check_loan_eligibility(age, income, credit_score, employment_years):
    """Determine loan eligibility with detailed feedback."""
    reasons = []

    if age < 21:
        reasons.append("Must be at least 21 years old")
    if income < 30000:
        reasons.append("Minimum income: $30,000/year")
    if credit_score < 650:
        reasons.append("Minimum credit score: 650")
    if employment_years < 2:
        reasons.append("Need at least 2 years employment")

    if not reasons:
        # Determine loan tier
        if credit_score >= 750 and income >= 80000:
            tier = "PLATINUM (lowest rate)"
        elif credit_score >= 700 and income >= 50000:
            tier = "GOLD (competitive rate)"
        else:
            tier = "STANDARD (standard rate)"
        return f"✅ APPROVED — {tier}"
    else:
        return "❌ DENIED:\n  - " + "\n  - ".join(reasons)

print(check_loan_eligibility(25, 60000, 720, 3))
print()
print(check_loan_eligibility(19, 25000, 580, 1))

# =========================================================
# 📝 EXAMPLE 7: Pattern Matching (match/case — Python 3.10+)
# =========================================================
print("\n=== Match/Case (Python 3.10+) ===")

def http_status(code):
    """Describe HTTP status code using match/case."""
    match code:
        case 200:
            return "OK"
        case 301:
            return "Moved Permanently"
        case 404:
            return "Not Found"
        case 500:
            return "Internal Server Error"
        case _ if 200 <= code < 300:
            return "Success"
        case _ if 400 <= code < 500:
            return "Client Error"
        case _ if 500 <= code < 600:
            return "Server Error"
        case _:
            return "Unknown"

for code in [200, 301, 404, 418, 500, 201]:
    print(f"  HTTP {code}: {http_status(code)}")


# =========================================================
# ✏️  EXERCISE (Complete in exercise_if_else_conditions.py):
# =========================================================
"""
1. Build a grade calculator (score → letter grade with +/-)
2. Create a ticket price calculator (age, day, matinee)
3. Implement a simple tax bracket calculator
"""

# =========================================================
# 📋 ASSIGNMENT:
# =========================================================
"""
BUILD: Smart Ticket Pricing System

Inputs: age, day_of_week, is_matinee, is_student, is_senior
Base price: $15.00

Rules:
  - Children (< 12): 50% off
  - Seniors (65+): 40% off
  - Students: 25% off
  - Matinee (before 5pm): 20% off
  - Weekend (Sat/Sun): 25% surcharge
  - Tuesday: half-price day
  - Discounts DON'T stack — use the BEST one
  - Surcharges DO apply on top of discount
"""

# =========================================================
# ✅ CHECKLIST:
# =========================================================
"""
□ Can write if/elif/else chains correctly
□ Handles multiple conditions with and/or
□ Uses ternary expressions appropriately
□ Applies guard clause pattern for validation
□ Can nest conditions when needed
□ Understands match/case (Python 3.10+)
"""

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. if/elif/else — only one branch executes
2. Conditions checked top-to-bottom, first True wins
3. Ternary: value = A if condition else B
4. Guard clauses: validate early, return/exit on failure
5. Prefer flat over nested (use elif, guard clauses)
6. match/case is Python's switch statement (3.10+)
"""

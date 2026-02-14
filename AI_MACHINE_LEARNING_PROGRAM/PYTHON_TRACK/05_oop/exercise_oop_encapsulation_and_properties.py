"""
===========================================================
✏️  EXERCISE 5.4: ENCAPSULATION & PROPERTIES
===========================================================
Week 5 | Practice | 5 Tasks
Ref: oop_encapsulation_and_properties.py
===========================================================
"""

# ─────────────────────────────────────────────
# TASK 1 — Password Manager
# ─────────────────────────────────────────────
# Create a PasswordManager class:
#   - __init__(min_length=8)
#   - password property (setter hashes, getter returns hash)
#   - set_password(plain): validates min_length, stores hash
#     (use simple hash: hash(plain) or hashlib.sha256)
#   - verify(plain): returns True if password matches
#   - strength property: "weak"/"medium"/"strong" based on:
#     weak: < 8 chars, medium: 8-12, strong: 12+
#   - Private: __password_hash, __attempts, __max_attempts=3
#   - locked property: True after 3 failed verify() attempts
#
# Expected Output:
#   Password set successfully
#   Verified: True
#   Strength: strong
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    pm = PasswordManager()
    pm.set_password("MySecurePass123!")
    assert pm.verify("MySecurePass123!") == True
    assert pm.verify("wrong") == False
    assert pm.strength == "strong"
    
    try:
        pm.set_password("short")
        assert False, "Should raise ValueError for short password"
    except ValueError:
        pass
    
    # Test lockout
    pm2 = PasswordManager()
    pm2.set_password("TestPass123")
    pm2.verify("wrong1")
    pm2.verify("wrong2")
    pm2.verify("wrong3")
    assert pm2.locked == True
    
    print("✅ Task 1 passed!")
except Exception as e:
    print(f"❌ Task 1 failed: {e}")


# ─────────────────────────────────────────────
# TASK 2 — Temperature Range
# ─────────────────────────────────────────────
# Create a TemperatureRange class:
#   - __init__(min_temp, max_temp) in Celsius
#   - min_temp property with validation (>= -273.15)
#   - max_temp property with validation (max >= min)
#   - average property (computed, read-only)
#   - range property (computed: max - min)
#   - contains(temp): True if min <= temp <= max
#   - __repr__: TemperatureRange(-10.0, 40.0)
#
# Expected Output:
#   Range: -10.0°C to 40.0°C
#   Average: 15.0°C
#   25°C in range: True
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    tr = TemperatureRange(-10, 40)
    assert tr.average == 15.0
    assert tr.range == 50.0
    assert tr.contains(25) == True
    assert tr.contains(50) == False
    
    try:
        tr.min_temp = -300  # Below absolute zero
        assert False
    except ValueError:
        pass
    
    try:
        tr.max_temp = -20  # Below min
        assert False
    except ValueError:
        pass
    
    print("✅ Task 2 passed!")
except Exception as e:
    print(f"❌ Task 2 failed: {e}")


# ─────────────────────────────────────────────
# TASK 3 — Inventory Item with History
# ─────────────────────────────────────────────
# Create an InventoryItem class:
#   - __init__(name, price, quantity)
#   - price property: validated (> 0), tracks price history
#   - quantity property: validated (>= 0)
#   - total_value property (computed: price * quantity)
#   - price_history property: returns list of past prices
#   - apply_discount(percent): reduces price by percent
#   - restock(amount): increases quantity
#
# Expected Output:
#   Widget: $9.99 × 100 = $999.00
#   After 10% discount: $8.99
#   Price history: [9.99, 8.99]
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    item = InventoryItem("Widget", 9.99, 100)
    assert abs(item.total_value - 999.0) < 1
    
    item.apply_discount(10)  # 10% off
    assert abs(item.price - 8.99) < 0.01
    assert len(item.price_history) == 2
    
    item.restock(50)
    assert item.quantity == 150
    
    try:
        item.price = -5
        assert False
    except ValueError:
        pass
    
    try:
        item.quantity = -1
        assert False
    except ValueError:
        pass
    
    print("✅ Task 3 passed!")
except Exception as e:
    print(f"❌ Task 3 failed: {e}")


# ─────────────────────────────────────────────
# TASK 4 — User Profile with Read-Only Fields
# ─────────────────────────────────────────────
# Create a UserProfile class:
#   - __init__(username, email, age)
#   - username property: READ-ONLY (set once in __init__)
#   - email property: validated format (must contain @)
#   - age property: validated (0-150)
#   - created_at property: READ-ONLY (auto-set to current datetime)
#   - display_name property: computed (username capitalized)
#   - update_email(new_email): updates with validation
#
# Expected Output:
#   @alice → Alice
#   Email: alice@example.com
#   Age: 30
# ─────────────────────────────────────────────

from datetime import datetime

# YOUR CODE HERE


# ── Test ──
try:
    user = UserProfile("alice", "alice@example.com", 30)
    assert user.username == "alice"
    assert user.display_name == "Alice"
    assert user.email == "alice@example.com"
    assert user.age == 30
    assert isinstance(user.created_at, datetime)
    
    # Read-only username
    try:
        user.username = "bob"
        assert False
    except AttributeError:
        pass
    
    # Email validation
    try:
        user.update_email("bademail")
        assert False
    except ValueError:
        pass
    
    user.update_email("alice@newdomain.com")
    assert user.email == "alice@newdomain.com"
    
    # Age validation
    try:
        user.age = 200
        assert False
    except ValueError:
        pass
    
    print("✅ Task 4 passed!")
except Exception as e:
    print(f"❌ Task 4 failed: {e}")


# ─────────────────────────────────────────────
# TASK 5 — Validated Descriptor
# ─────────────────────────────────────────────
# Create reusable descriptors and a class that uses them:
#
# RangeValidator descriptor:
#   - __init__(name, min_val, max_val)
#   - __set_name__, __get__, __set__ with range validation
#
# StringValidator descriptor:
#   - __init__(name, min_len=1, max_len=100, pattern=None)
#   - Validates string type, length, and optional regex pattern
#
# Create a Course class using these descriptors:
#   - name: StringValidator(min_len=2, max_len=50)
#   - code: StringValidator(pattern=r'^[A-Z]{2,4}\d{3}$')
#   - credits: RangeValidator(min_val=1, max_val=6)
#   - capacity: RangeValidator(min_val=1, max_val=500)
#
# Expected Output:
#   Course: Python 101 (CS101) — 3 credits, cap 30
# ─────────────────────────────────────────────

import re

# YOUR CODE HERE


# ── Test ──
try:
    c = Course("Python 101", "CS101", 3, 30)
    assert c.name == "Python 101"
    assert c.credits == 3
    
    try:
        c.credits = 7  # Out of range
        assert False
    except ValueError:
        pass
    
    try:
        c.code = "invalid"  # Bad pattern
        assert False
    except ValueError:
        pass
    
    try:
        c.name = ""  # Too short
        assert False
    except ValueError:
        pass
    
    print("✅ Task 5 passed!")
except Exception as e:
    print(f"❌ Task 5 failed: {e}")

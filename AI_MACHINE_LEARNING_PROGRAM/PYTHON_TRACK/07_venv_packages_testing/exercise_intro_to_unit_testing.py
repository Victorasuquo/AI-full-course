"""
===========================================================
✏️  EXERCISE 7.3: INTRO TO UNIT TESTING
===========================================================
Week 7 | Practice | 5 Tasks
Ref: intro_to_unit_testing.py
===========================================================

Write test classes for the given code.
Run: python -m pytest exercise_intro_to_unit_testing.py -v
 or: python exercise_intro_to_unit_testing.py
"""

import unittest
from unittest.mock import patch, MagicMock
import math


# ────── Code Under Test ──────

class Calculator:
    """Simple calculator with history."""
    
    def __init__(self):
        self.history = []
    
    def add(self, a, b):
        result = a + b
        self.history.append(("add", a, b, result))
        return result
    
    def divide(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        result = a / b
        self.history.append(("divide", a, b, result))
        return result
    
    def sqrt(self, x):
        if x < 0:
            raise ValueError("Cannot take sqrt of negative number")
        result = math.sqrt(x)
        self.history.append(("sqrt", x, None, result))
        return result
    
    def last_result(self):
        if not self.history:
            return None
        return self.history[-1][-1]
    
    def clear_history(self):
        self.history.clear()


class UserValidator:
    """Validates user registration data."""
    
    def validate_username(self, username):
        if not username or len(username) < 3:
            return False, "Username must be at least 3 characters"
        if len(username) > 20:
            return False, "Username must be at most 20 characters"
        if not username.isalnum():
            return False, "Username must be alphanumeric"
        return True, "Valid"
    
    def validate_email(self, email):
        if not email or "@" not in email:
            return False, "Invalid email format"
        parts = email.split("@")
        if len(parts) != 2 or "." not in parts[1]:
            return False, "Invalid email domain"
        return True, "Valid"
    
    def validate_password(self, password):
        errors = []
        if len(password) < 8:
            errors.append("at least 8 characters")
        if not any(c.isupper() for c in password):
            errors.append("one uppercase letter")
        if not any(c.isdigit() for c in password):
            errors.append("one digit")
        if errors:
            return False, f"Password needs: {', '.join(errors)}"
        return True, "Valid"


# ─────────────────────────────────────────────
# TASK 1 — Test Calculator Basics
# ─────────────────────────────────────────────
# Write TestCalculatorBasics with tests for:
#   - test_add_positive_numbers
#   - test_add_negative_numbers
#   - test_add_floats (use assertAlmostEqual)
#   - test_divide_normal
#   - test_divide_by_zero (use assertRaises)
#   - test_sqrt_positive
#   - test_sqrt_negative (use assertRaises)
# Use setUp to create a Calculator instance.
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ─────────────────────────────────────────────
# TASK 2 — Test Calculator History
# ─────────────────────────────────────────────
# Write TestCalculatorHistory with tests for:
#   - test_history_starts_empty
#   - test_history_records_operations
#   - test_last_result_with_no_history
#   - test_last_result_after_operations
#   - test_clear_history
#   - test_history_preserves_order
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ─────────────────────────────────────────────
# TASK 3 — Test UserValidator
# ─────────────────────────────────────────────
# Write TestUserValidator with tests for:
#   - test_valid_username
#   - test_username_too_short
#   - test_username_too_long
#   - test_username_special_chars
#   - test_valid_email
#   - test_email_no_at
#   - test_email_no_domain_dot
#   - test_valid_password
#   - test_password_too_short
#   - test_password_no_uppercase
#   - test_password_no_digit
# Each test should check both the bool and message.
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ─────────────────────────────────────────────
# TASK 4 — Parametrized-Style Tests
# ─────────────────────────────────────────────
# Write TestCalculatorParametrized that uses subTest
# to test multiple inputs in a single test method:
#
#   def test_add_multiple_cases(self):
#       cases = [(1, 2, 3), (-1, 1, 0), (0, 0, 0), (1.5, 2.5, 4.0)]
#       for a, b, expected in cases:
#           with self.subTest(a=a, b=b):
#               self.assertEqual(self.calc.add(a, b), expected)
#
# Write similar parametrized tests for divide and sqrt.
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ─────────────────────────────────────────────
# TASK 5 — Testing with Mocks
# ─────────────────────────────────────────────
# Given this class:

class WeatherService:
    def get_temperature(self, city):
        """Simulates an API call."""
        raise NotImplementedError("Real API not available in tests")
    
    def is_cold(self, city):
        temp = self.get_temperature(city)
        return temp < 10
    
    def clothing_advice(self, city):
        temp = self.get_temperature(city)
        if temp < 0:
            return "Wear a heavy coat"
        elif temp < 10:
            return "Wear a jacket"
        elif temp < 20:
            return "Wear a sweater"
        else:
            return "Wear a t-shirt"

# Write TestWeatherService that uses unittest.mock.patch
# to mock get_temperature and test:
#   - test_is_cold_below_10
#   - test_is_cold_above_10
#   - test_clothing_heavy_coat
#   - test_clothing_jacket
#   - test_clothing_sweater
#   - test_clothing_tshirt

# YOUR CODE HERE


# ────── Runner ──────
if __name__ == "__main__":
    unittest.main(verbosity=2)

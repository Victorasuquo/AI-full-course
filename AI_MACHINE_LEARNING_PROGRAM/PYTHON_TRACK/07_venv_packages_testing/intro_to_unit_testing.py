"""
===========================================================
📘 LESSON 7.3: INTRODUCTION TO UNIT TESTING
===========================================================
Week 7 | Day 2 | Estimated Time: 45-55 minutes
Level: Intermediate
===========================================================

🎯 LEARNING OBJECTIVES:
    1. Understand why testing matters
    2. Write tests with unittest and pytest
    3. Use assertions: assertEqual, assertTrue, assertRaises
    4. Organize tests with setUp/tearDown
    5. Run tests and interpret results
    6. Test edge cases and error conditions

📚 THEORY:
    TESTING PYRAMID:
    ─────────────────────────────────────────────
         /  E2E   \\     ← Few, slow, expensive
        / Integr.  \\    ← Some
       /   Unit     \\   ← Many, fast, cheap
    ─────────────────────────────────────────────
    
    GOOD TEST = ARRANGE → ACT → ASSERT
===========================================================
"""

# =========================================================
# 📝 EXAMPLE 1: Code to Test
# =========================================================
print("=== Code Under Test ===")

def add(a, b):
    """Add two numbers."""
    return a + b

def divide(a, b):
    """Divide a by b. Raises ZeroDivisionError."""
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b

def is_palindrome(s):
    """Check if string is a palindrome (case-insensitive)."""
    cleaned = ''.join(c.lower() for c in s if c.isalnum())
    return cleaned == cleaned[::-1]

def fizzbuzz(n):
    """Return FizzBuzz string for number n."""
    if n % 15 == 0:
        return "FizzBuzz"
    elif n % 3 == 0:
        return "Fizz"
    elif n % 5 == 0:
        return "Buzz"
    else:
        return str(n)

print("Functions defined: add, divide, is_palindrome, fizzbuzz")

# =========================================================
# 📝 EXAMPLE 2: Testing with unittest
# =========================================================
print("\n=== unittest Example ===")

import unittest

class TestAdd(unittest.TestCase):
    """Test the add function."""
    
    def test_add_positive(self):
        self.assertEqual(add(2, 3), 5)
    
    def test_add_negative(self):
        self.assertEqual(add(-1, -1), -2)
    
    def test_add_zero(self):
        self.assertEqual(add(0, 0), 0)
    
    def test_add_float(self):
        self.assertAlmostEqual(add(0.1, 0.2), 0.3, places=10)

class TestDivide(unittest.TestCase):
    """Test the divide function."""
    
    def test_divide_normal(self):
        self.assertEqual(divide(10, 2), 5)
    
    def test_divide_float_result(self):
        self.assertAlmostEqual(divide(1, 3), 0.3333, places=3)
    
    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(10, 0)

class TestPalindrome(unittest.TestCase):
    """Test the is_palindrome function."""
    
    def test_simple_palindrome(self):
        self.assertTrue(is_palindrome("racecar"))
    
    def test_not_palindrome(self):
        self.assertFalse(is_palindrome("hello"))
    
    def test_case_insensitive(self):
        self.assertTrue(is_palindrome("Racecar"))
    
    def test_with_spaces(self):
        self.assertTrue(is_palindrome("A man a plan a canal Panama"))
    
    def test_empty_string(self):
        self.assertTrue(is_palindrome(""))

# Run tests programmatically
suite = unittest.TestLoader().loadTestsFromTestCase(TestAdd)
suite.addTests(unittest.TestLoader().loadTestsFromTestCase(TestDivide))
suite.addTests(unittest.TestLoader().loadTestsFromTestCase(TestPalindrome))
runner = unittest.TextTestRunner(verbosity=2)
runner.run(suite)

# =========================================================
# 📝 EXAMPLE 3: setUp and tearDown
# =========================================================
print("\n=== setUp / tearDown ===")

class TestFizzBuzz(unittest.TestCase):
    """Test with setup."""
    
    def setUp(self):
        """Run before each test method."""
        self.test_cases = {
            1: "1", 3: "Fizz", 5: "Buzz",
            15: "FizzBuzz", 7: "7", 30: "FizzBuzz"
        }
    
    def test_fizz(self):
        self.assertEqual(fizzbuzz(3), "Fizz")
        self.assertEqual(fizzbuzz(9), "Fizz")
    
    def test_buzz(self):
        self.assertEqual(fizzbuzz(5), "Buzz")
        self.assertEqual(fizzbuzz(10), "Buzz")
    
    def test_fizzbuzz(self):
        self.assertEqual(fizzbuzz(15), "FizzBuzz")
        self.assertEqual(fizzbuzz(30), "FizzBuzz")
    
    def test_number(self):
        self.assertEqual(fizzbuzz(1), "1")
        self.assertEqual(fizzbuzz(7), "7")
    
    def test_all_cases(self):
        for n, expected in self.test_cases.items():
            with self.subTest(n=n):
                self.assertEqual(fizzbuzz(n), expected)

suite = unittest.TestLoader().loadTestsFromTestCase(TestFizzBuzz)
unittest.TextTestRunner(verbosity=2).run(suite)

# =========================================================
# 📝 EXAMPLE 4: Common Assertions Reference
# =========================================================
print("\n=== Assertion Methods ===")

assertions = [
    ("assertEqual(a, b)", "a == b"),
    ("assertNotEqual(a, b)", "a != b"),
    ("assertTrue(x)", "bool(x) is True"),
    ("assertFalse(x)", "bool(x) is False"),
    ("assertIs(a, b)", "a is b"),
    ("assertIsNone(x)", "x is None"),
    ("assertIn(a, b)", "a in b"),
    ("assertIsInstance(a, b)", "isinstance(a, b)"),
    ("assertRaises(Exc)", "function raises Exc"),
    ("assertAlmostEqual(a, b)", "|a-b| < 1e-7"),
    ("assertGreater(a, b)", "a > b"),
    ("assertRegex(s, r)", "regex r matches s"),
]

for method, meaning in assertions:
    print(f"  {method:30s} → {meaning}")

# =========================================================
# 📝 EXAMPLE 5: pytest Style (for reference)
# =========================================================
print("\n=== pytest Style (reference) ===")

pytest_example = '''
# test_math.py  (run with: pytest test_math.py -v)

def test_add():
    assert add(2, 3) == 5

def test_add_negative():
    assert add(-1, -1) == -2

def test_divide_by_zero():
    import pytest
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)

def test_palindrome():
    assert is_palindrome("racecar") == True
    assert is_palindrome("hello") == False

# Parametrized tests
import pytest

@pytest.mark.parametrize("n,expected", [
    (1, "1"), (3, "Fizz"), (5, "Buzz"),
    (15, "FizzBuzz"), (7, "7"),
])
def test_fizzbuzz(n, expected):
    assert fizzbuzz(n) == expected
'''

print(pytest_example)


# =========================================================
# ✏️  EXERCISE: exercise_intro_to_unit_testing.py
# =========================================================

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. Tests validate that code works correctly
2. unittest: class-based, self.assertEqual(), etc.
3. pytest: simpler syntax, just use assert
4. Arrange → Act → Assert pattern
5. Test normal cases, edge cases, and error cases
6. setUp/tearDown for shared test setup
7. subTest for parameterized test cases
8. Run: python -m unittest or pytest -v
"""

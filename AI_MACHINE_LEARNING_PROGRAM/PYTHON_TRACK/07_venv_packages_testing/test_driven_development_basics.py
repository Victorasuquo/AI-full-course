"""
===========================================================
📘 LESSON 7.4: TEST-DRIVEN DEVELOPMENT (TDD) BASICS
===========================================================
Week 7 | Day 2 | Estimated Time: 45-55 minutes
Level: Intermediate
===========================================================

🎯 LEARNING OBJECTIVES:
    1. Understand the TDD Red-Green-Refactor cycle
    2. Write tests BEFORE implementation
    3. Use mocking for external dependencies
    4. Measure code coverage
    5. Know what to test and what not to test
    6. Apply TDD to build a small feature

📚 THEORY:
    TDD CYCLE:
    ─────────────────────────────────────────────
    🔴 RED    → Write a failing test
    🟢 GREEN  → Write minimal code to pass
    🔵 REFACTOR → Improve code, keep tests green
    
    Repeat until feature is complete!
    
    BENEFITS:
    ─────────────────────────────────────────────
    • Forces you to think about the design first
    • Every feature has a test — confidence!
    • Catches regressions early
    • Documentation through tests
===========================================================
"""

import unittest
from unittest.mock import Mock, patch, MagicMock

# =========================================================
# 📝 EXAMPLE 1: TDD Walkthrough — Stack
# =========================================================
print("=== TDD: Building a Stack ===")

# 🔴 STEP 1: Write failing tests FIRST
class TestStack(unittest.TestCase):
    def setUp(self):
        self.stack = Stack()
    
    def test_new_stack_is_empty(self):
        self.assertTrue(self.stack.is_empty())
        self.assertEqual(len(self.stack), 0)
    
    def test_push_makes_non_empty(self):
        self.stack.push(1)
        self.assertFalse(self.stack.is_empty())
    
    def test_push_pop_returns_same(self):
        self.stack.push(42)
        self.assertEqual(self.stack.pop(), 42)
    
    def test_pop_empty_raises(self):
        with self.assertRaises(IndexError):
            self.stack.pop()
    
    def test_peek_returns_top(self):
        self.stack.push(1)
        self.stack.push(2)
        self.assertEqual(self.stack.peek(), 2)
        self.assertEqual(len(self.stack), 2)  # peek doesn't remove
    
    def test_lifo_order(self):
        for i in [1, 2, 3]:
            self.stack.push(i)
        self.assertEqual(self.stack.pop(), 3)
        self.assertEqual(self.stack.pop(), 2)
        self.assertEqual(self.stack.pop(), 1)

# 🟢 STEP 2: Write MINIMAL code to pass
class Stack:
    def __init__(self):
        self._items = []
    
    def push(self, item):
        self._items.append(item)
    
    def pop(self):
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        return self._items.pop()
    
    def peek(self):
        if self.is_empty():
            raise IndexError("Peek at empty stack")
        return self._items[-1]
    
    def is_empty(self):
        return len(self._items) == 0
    
    def __len__(self):
        return len(self._items)

# 🟢 Run tests — should all pass
suite = unittest.TestLoader().loadTestsFromTestCase(TestStack)
unittest.TextTestRunner(verbosity=2).run(suite)

# =========================================================
# 📝 EXAMPLE 2: Mocking External Dependencies
# =========================================================
print("\n=== Mocking ===")

# Code that depends on an external API
class WeatherService:
    def get_temperature(self, city):
        """This would call a real API."""
        raise NotImplementedError("Real API call")

class WeatherApp:
    def __init__(self, service):
        self.service = service
    
    def get_forecast(self, city):
        temp = self.service.get_temperature(city)
        if temp > 30:
            return f"{city}: Hot ({temp}°C) 🔥"
        elif temp > 15:
            return f"{city}: Warm ({temp}°C) ☀️"
        elif temp > 0:
            return f"{city}: Cold ({temp}°C) 🌧️"
        else:
            return f"{city}: Freezing ({temp}°C) ❄️"

class TestWeatherApp(unittest.TestCase):
    def setUp(self):
        self.mock_service = Mock(spec=WeatherService)
        self.app = WeatherApp(self.mock_service)
    
    def test_hot_weather(self):
        self.mock_service.get_temperature.return_value = 35
        result = self.app.get_forecast("Miami")
        self.assertIn("Hot", result)
        self.mock_service.get_temperature.assert_called_once_with("Miami")
    
    def test_cold_weather(self):
        self.mock_service.get_temperature.return_value = 5
        result = self.app.get_forecast("London")
        self.assertIn("Cold", result)
    
    def test_freezing_weather(self):
        self.mock_service.get_temperature.return_value = -10
        result = self.app.get_forecast("Moscow")
        self.assertIn("Freezing", result)

suite = unittest.TestLoader().loadTestsFromTestCase(TestWeatherApp)
unittest.TextTestRunner(verbosity=2).run(suite)

# =========================================================
# 📝 EXAMPLE 3: Testing Patterns
# =========================================================
print("\n=== Testing Patterns ===")

# Pattern 1: Testing exceptions
class TestExceptions(unittest.TestCase):
    def test_value_error_message(self):
        with self.assertRaises(ValueError) as ctx:
            int("not a number")
        self.assertIn("invalid literal", str(ctx.exception))

# Pattern 2: Testing with temporary data
import tempfile
import os

class TestFileOperations(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.test_file = os.path.join(self.temp_dir, "test.txt")
    
    def tearDown(self):
        import shutil
        shutil.rmtree(self.temp_dir)
    
    def test_write_and_read(self):
        with open(self.test_file, "w") as f:
            f.write("Hello, Testing!")
        
        with open(self.test_file, "r") as f:
            content = f.read()
        
        self.assertEqual(content, "Hello, Testing!")

suite = unittest.TestSuite()
suite.addTests(unittest.TestLoader().loadTestsFromTestCase(TestExceptions))
suite.addTests(unittest.TestLoader().loadTestsFromTestCase(TestFileOperations))
unittest.TextTestRunner(verbosity=2).run(suite)

# =========================================================
# 📝 EXAMPLE 4: What to Test Checklist
# =========================================================
print("\n=== What to Test ===")

checklist = """
✅ DO Test:
  • Normal/happy path (expected inputs)
  • Edge cases (empty, zero, None, max values)
  • Error cases (bad input → correct exception)
  • Boundary values (off-by-one, limits)
  • Return values AND side effects
  • State changes (before/after)

❌ DON'T Test:
  • Python builtins (len, sort, etc.)
  • Third-party libraries (they have their own tests)
  • Implementation details (test behaviour, not internals)
  • Trivial getters/setters (unless they have logic)

📏 Testing Rules:
  • Each test tests ONE thing
  • Tests should be independent (no shared state)
  • Tests should be fast (mock slow operations)
  • Tests should be readable (good names!)
  • Name format: test_<what>_<condition>_<expected>
"""
print(checklist)

# =========================================================
# 📝 EXAMPLE 5: Coverage Command Reference
# =========================================================
print("=== Coverage ===")

coverage_cmds = """
# Install coverage
pip install pytest-cov

# Run with coverage
pytest --cov=src tests/ --cov-report=term-missing

# HTML report
pytest --cov=src tests/ --cov-report=html

# Aim for 80%+ coverage, but 100% isn't always needed
"""
print(coverage_cmds)


# =========================================================
# ✏️  EXERCISE: exercise_test_driven_development_basics.py
# =========================================================

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. TDD: Red → Green → Refactor → Repeat
2. Write tests FIRST, then implement
3. Mock external dependencies (APIs, databases, files)
4. Test behaviour, not implementation details
5. Cover: happy path + edge cases + error cases
6. Keep tests fast, independent, and readable
7. Use pytest-cov for coverage reporting
"""

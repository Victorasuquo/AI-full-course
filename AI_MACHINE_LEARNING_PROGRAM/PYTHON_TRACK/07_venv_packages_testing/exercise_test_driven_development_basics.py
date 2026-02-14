"""
===========================================================
✏️  EXERCISE 7.4: TEST-DRIVEN DEVELOPMENT BASICS
===========================================================
Week 7 | Practice | 5 Tasks
Ref: test_driven_development_basics.py
===========================================================

TDD Workflow: RED → GREEN → REFACTOR
1. Write a failing test first
2. Write minimal code to pass it
3. Refactor while keeping tests green

For each task the TESTS are given. Write the code to make
them pass.
"""

import unittest
from unittest.mock import patch, MagicMock


# ─────────────────────────────────────────────
# TASK 1 — Stack (LIFO Data Structure)
# ─────────────────────────────────────────────
# Tests are given. Implement the Stack class.

class TestStack(unittest.TestCase):
    def setUp(self):
        self.stack = Stack()
    
    def test_new_stack_is_empty(self):
        self.assertTrue(self.stack.is_empty())
        self.assertEqual(len(self.stack), 0)
    
    def test_push_adds_item(self):
        self.stack.push(1)
        self.assertFalse(self.stack.is_empty())
        self.assertEqual(len(self.stack), 1)
    
    def test_pop_removes_last(self):
        self.stack.push(1)
        self.stack.push(2)
        self.assertEqual(self.stack.pop(), 2)
        self.assertEqual(len(self.stack), 1)
    
    def test_pop_empty_raises(self):
        with self.assertRaises(IndexError):
            self.stack.pop()
    
    def test_peek_shows_last(self):
        self.stack.push("a")
        self.stack.push("b")
        self.assertEqual(self.stack.peek(), "b")
        self.assertEqual(len(self.stack), 2)  # peek doesn't remove
    
    def test_peek_empty_raises(self):
        with self.assertRaises(IndexError):
            self.stack.peek()
    
    def test_contains(self):
        self.stack.push(10)
        self.stack.push(20)
        self.assertIn(10, self.stack)
        self.assertNotIn(30, self.stack)
    
    def test_iter(self):
        for i in [1, 2, 3]:
            self.stack.push(i)
        self.assertEqual(list(self.stack), [3, 2, 1])  # top-first


# ✍️ IMPLEMENT Stack HERE:

# YOUR CODE HERE


# ─────────────────────────────────────────────
# TASK 2 — StringCalculator (Kata)
# ─────────────────────────────────────────────
# Classic TDD kata. Tests given — implement StringCalculator.

class TestStringCalculator(unittest.TestCase):
    def setUp(self):
        self.calc = StringCalculator()
    
    def test_empty_string_returns_zero(self):
        self.assertEqual(self.calc.add(""), 0)
    
    def test_single_number(self):
        self.assertEqual(self.calc.add("1"), 1)
    
    def test_two_numbers(self):
        self.assertEqual(self.calc.add("1,2"), 3)
    
    def test_multiple_numbers(self):
        self.assertEqual(self.calc.add("1,2,3,4"), 10)
    
    def test_newline_delimiter(self):
        self.assertEqual(self.calc.add("1\n2,3"), 6)
    
    def test_custom_delimiter(self):
        # Format: "//[delimiter]\n[numbers]"
        self.assertEqual(self.calc.add("//;\n1;2;3"), 6)
    
    def test_negative_raises(self):
        with self.assertRaises(ValueError) as ctx:
            self.calc.add("1,-2,3,-4")
        self.assertIn("-2", str(ctx.exception))
        self.assertIn("-4", str(ctx.exception))
    
    def test_ignore_big_numbers(self):
        self.assertEqual(self.calc.add("2,1001,3"), 5)


# ✍️ IMPLEMENT StringCalculator HERE:

# YOUR CODE HERE


# ─────────────────────────────────────────────
# TASK 3 — RomanNumerals Converter
# ─────────────────────────────────────────────
# Tests given — implement to_roman(n) and from_roman(s)

class TestRomanNumerals(unittest.TestCase):
    def test_to_roman_basics(self):
        cases = {1: "I", 4: "IV", 5: "V", 9: "IX", 10: "X",
                 40: "XL", 50: "L", 90: "XC", 100: "C",
                 400: "CD", 500: "D", 900: "CM", 1000: "M"}
        for num, roman in cases.items():
            with self.subTest(num=num):
                self.assertEqual(to_roman(num), roman)
    
    def test_to_roman_complex(self):
        self.assertEqual(to_roman(1994), "MCMXCIV")
        self.assertEqual(to_roman(3999), "MMMCMXCIX")
    
    def test_to_roman_invalid(self):
        with self.assertRaises(ValueError):
            to_roman(0)
        with self.assertRaises(ValueError):
            to_roman(4000)
    
    def test_from_roman_basics(self):
        self.assertEqual(from_roman("I"), 1)
        self.assertEqual(from_roman("IV"), 4)
        self.assertEqual(from_roman("IX"), 9)
        self.assertEqual(from_roman("XLII"), 42)
    
    def test_roundtrip(self):
        for n in [1, 42, 99, 400, 999, 1776, 2024, 3999]:
            with self.subTest(n=n):
                self.assertEqual(from_roman(to_roman(n)), n)


# ✍️ IMPLEMENT to_roman and from_roman HERE:

# YOUR CODE HERE


# ─────────────────────────────────────────────
# TASK 4 — FizzBuzz with a Twist
# ─────────────────────────────────────────────
# Tests given — implement fizzbuzz(n, rules=None)

class TestFizzBuzz(unittest.TestCase):
    def test_regular_number(self):
        self.assertEqual(fizzbuzz(1), "1")
        self.assertEqual(fizzbuzz(2), "2")
    
    def test_fizz(self):
        self.assertEqual(fizzbuzz(3), "Fizz")
        self.assertEqual(fizzbuzz(6), "Fizz")
    
    def test_buzz(self):
        self.assertEqual(fizzbuzz(5), "Buzz")
        self.assertEqual(fizzbuzz(10), "Buzz")
    
    def test_fizzbuzz(self):
        self.assertEqual(fizzbuzz(15), "FizzBuzz")
        self.assertEqual(fizzbuzz(30), "FizzBuzz")
    
    def test_custom_rules(self):
        rules = {7: "Boom", 11: "Bam"}
        self.assertEqual(fizzbuzz(7, rules), "Boom")
        self.assertEqual(fizzbuzz(77, rules), "BoomBam")
        self.assertEqual(fizzbuzz(2, rules), "2")
    
    def test_fizzbuzz_range(self):
        result = fizzbuzz_range(1, 16)
        self.assertEqual(result[0], "1")
        self.assertEqual(result[2], "Fizz")
        self.assertEqual(result[4], "Buzz")
        self.assertEqual(result[14], "FizzBuzz")


# ✍️ IMPLEMENT fizzbuzz and fizzbuzz_range HERE:

# YOUR CODE HERE


# ─────────────────────────────────────────────
# TASK 5 — BankAccount with Mock External Service
# ─────────────────────────────────────────────
# Tests given (with mocks) — implement BankAccount.

class TestBankAccount(unittest.TestCase):
    def setUp(self):
        self.notification_service = MagicMock()
        self.account = BankAccount(
            owner="Alice",
            balance=100.0,
            notification_service=self.notification_service
        )
    
    def test_initial_balance(self):
        self.assertEqual(self.account.balance, 100.0)
        self.assertEqual(self.account.owner, "Alice")
    
    def test_deposit(self):
        self.account.deposit(50)
        self.assertEqual(self.account.balance, 150.0)
    
    def test_deposit_negative_raises(self):
        with self.assertRaises(ValueError):
            self.account.deposit(-10)
    
    def test_withdraw(self):
        self.account.withdraw(30)
        self.assertEqual(self.account.balance, 70.0)
    
    def test_withdraw_insufficient_raises(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(200)
    
    def test_large_deposit_notifies(self):
        self.account.deposit(1000)
        self.notification_service.send.assert_called_once()
        call_args = self.notification_service.send.call_args[0]
        self.assertIn("1000", str(call_args))
    
    def test_low_balance_warning(self):
        self.account.withdraw(95)  # balance = 5
        self.notification_service.send.assert_called()
    
    def test_transaction_history(self):
        self.account.deposit(50)
        self.account.withdraw(20)
        history = self.account.get_history()
        self.assertEqual(len(history), 2)
        self.assertEqual(history[0]["type"], "deposit")
        self.assertEqual(history[1]["type"], "withdrawal")


# ✍️ IMPLEMENT BankAccount HERE:

# YOUR CODE HERE


# ────── Runner ──────
if __name__ == "__main__":
    unittest.main(verbosity=2)

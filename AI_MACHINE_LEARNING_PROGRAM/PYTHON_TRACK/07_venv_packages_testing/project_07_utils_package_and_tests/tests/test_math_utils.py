"""
Unit tests for utils.math_utils

Run:  python -m pytest tests/ -v
"""

import unittest
import math
from utils.math_utils import (
    mean, median, mode, std_dev,
    clamp, factorial, is_prime, fibonacci_seq,
)


class TestMean(unittest.TestCase):
    def test_simple(self):
        self.assertAlmostEqual(mean([1, 2, 3, 4, 5]), 3.0)

    def test_single(self):
        self.assertAlmostEqual(mean([42]), 42.0)

    def test_negative(self):
        self.assertAlmostEqual(mean([-10, 10]), 0.0)

    def test_floats(self):
        self.assertAlmostEqual(mean([1.5, 2.5, 3.5]), 2.5)

    def test_empty_raises(self):
        with self.assertRaises(ValueError):
            mean([])


class TestMedian(unittest.TestCase):
    def test_odd_count(self):
        self.assertEqual(median([3, 1, 2]), 2)

    def test_even_count(self):
        self.assertAlmostEqual(median([1, 2, 3, 4]), 2.5)

    def test_single(self):
        self.assertEqual(median([7]), 7)

    def test_unsorted(self):
        self.assertEqual(median([5, 1, 3]), 3)

    def test_empty_raises(self):
        with self.assertRaises(ValueError):
            median([])


class TestMode(unittest.TestCase):
    def test_single_mode(self):
        self.assertEqual(mode([1, 2, 2, 3]), 2)

    def test_tie_returns_smallest(self):
        self.assertEqual(mode([1, 1, 2, 2, 3]), 1)

    def test_all_unique(self):
        self.assertEqual(mode([3, 1, 2]), 1)  # all freq=1, smallest

    def test_empty_raises(self):
        with self.assertRaises(ValueError):
            mode([])


class TestStdDev(unittest.TestCase):
    def test_population(self):
        data = [2, 4, 4, 4, 5, 5, 7, 9]
        self.assertAlmostEqual(std_dev(data, population=True), 2.0, places=4)

    def test_sample(self):
        data = [2, 4, 4, 4, 5, 5, 7, 9]
        self.assertAlmostEqual(std_dev(data, population=False), 2.1381, places=3)

    def test_constant(self):
        self.assertAlmostEqual(std_dev([5, 5, 5]), 0.0)

    def test_empty_raises(self):
        with self.assertRaises(ValueError):
            std_dev([])

    def test_single_sample_raises(self):
        with self.assertRaises(ValueError):
            std_dev([5], population=False)


class TestClamp(unittest.TestCase):
    def test_within(self):
        self.assertEqual(clamp(5, 0, 10), 5)

    def test_below(self):
        self.assertEqual(clamp(-5, 0, 10), 0)

    def test_above(self):
        self.assertEqual(clamp(15, 0, 10), 10)

    def test_equal_bounds(self):
        self.assertEqual(clamp(5, 5, 5), 5)

    def test_bad_bounds(self):
        with self.assertRaises(ValueError):
            clamp(5, 10, 0)


class TestFactorial(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(factorial(0), 1)

    def test_one(self):
        self.assertEqual(factorial(1), 1)

    def test_five(self):
        self.assertEqual(factorial(5), 120)

    def test_ten(self):
        self.assertEqual(factorial(10), 3628800)

    def test_negative_raises(self):
        with self.assertRaises(ValueError):
            factorial(-1)

    def test_float_raises(self):
        with self.assertRaises(ValueError):
            factorial(3.5)


class TestIsPrime(unittest.TestCase):
    def test_primes(self):
        for p in [2, 3, 5, 7, 11, 13, 97]:
            with self.subTest(p=p):
                self.assertTrue(is_prime(p))

    def test_non_primes(self):
        for n in [0, 1, 4, 6, 8, 9, 15, 100]:
            with self.subTest(n=n):
                self.assertFalse(is_prime(n))

    def test_large_prime(self):
        self.assertTrue(is_prime(7919))


class TestFibonacci(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(fibonacci_seq(0), [])

    def test_one(self):
        self.assertEqual(fibonacci_seq(1), [0])

    def test_two(self):
        self.assertEqual(fibonacci_seq(2), [0, 1])

    def test_ten(self):
        expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
        self.assertEqual(fibonacci_seq(10), expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)

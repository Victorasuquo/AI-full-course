"""
math_utils — Statistical and numeric helper functions.

All functions are pure (no side effects) and well-tested.
"""

from __future__ import annotations
import math
from collections import Counter
from typing import Sequence


# ─── Statistics ──────────────────────────────

def mean(numbers: Sequence[float]) -> float:
    """Return the arithmetic mean of a sequence of numbers."""
    if not numbers:
        raise ValueError("mean requires a non-empty sequence")
    return sum(numbers) / len(numbers)


def median(numbers: Sequence[float]) -> float:
    """Return the median (middle value) of a sequence."""
    if not numbers:
        raise ValueError("median requires a non-empty sequence")
    sorted_nums = sorted(numbers)
    n = len(sorted_nums)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2
    return sorted_nums[mid]


def mode(numbers: Sequence[float]) -> float:
    """Return the most common value. Ties go to the smallest."""
    if not numbers:
        raise ValueError("mode requires a non-empty sequence")
    counts = Counter(numbers)
    max_count = max(counts.values())
    modes = [num for num, cnt in counts.items() if cnt == max_count]
    return min(modes)


def std_dev(numbers: Sequence[float], population: bool = True) -> float:
    """Return the standard deviation.
    
    Args:
        numbers: Sequence of numeric values.
        population: If True, population σ (÷ N). If False, sample s (÷ N-1).
    """
    if not numbers:
        raise ValueError("std_dev requires a non-empty sequence")
    avg = mean(numbers)
    n = len(numbers)
    divisor = n if population else (n - 1)
    if divisor == 0:
        raise ValueError("Sample std_dev requires at least 2 values")
    variance = sum((x - avg) ** 2 for x in numbers) / divisor
    return math.sqrt(variance)


# ─── Numeric Helpers ─────────────────────────

def clamp(value: float, low: float, high: float) -> float:
    """Clamp *value* so that low <= result <= high."""
    if low > high:
        raise ValueError(f"low ({low}) must be <= high ({high})")
    return max(low, min(high, value))


def factorial(n: int) -> int:
    """Return n! for non-negative integer n."""
    if not isinstance(n, int) or n < 0:
        raise ValueError("factorial requires a non-negative integer")
    if n <= 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def is_prime(n: int) -> bool:
    """Return True if n is a prime number."""
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def fibonacci_seq(n: int) -> list[int]:
    """Return the first *n* Fibonacci numbers."""
    if n <= 0:
        return []
    if n == 1:
        return [0]
    seq = [0, 1]
    while len(seq) < n:
        seq.append(seq[-1] + seq[-2])
    return seq

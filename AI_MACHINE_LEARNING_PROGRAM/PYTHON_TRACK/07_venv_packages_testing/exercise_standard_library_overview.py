"""
===========================================================
✏️  EXERCISE 7.2: STANDARD LIBRARY OVERVIEW
===========================================================
Week 7 | Practice | 5 Tasks
Ref: standard_library_overview.py
===========================================================
"""

# ─────────────────────────────────────────────
# TASK 1 — Frequency Counter with collections
# ─────────────────────────────────────────────
# Write word_frequency(text) using collections.Counter
# Returns the top-5 most common words (lowercased, alpha only)
# as a list of (word, count) tuples.
# ─────────────────────────────────────────────

from collections import Counter, defaultdict, namedtuple

# YOUR CODE HERE


# ── Test ──
try:
    text = "the cat sat on the mat the cat ate the fish the cat"
    result = word_frequency(text)
    assert result[0] == ("the", 5)
    assert result[1] == ("cat", 3)
    assert len(result) <= 5
    print("✅ Task 1 passed!")
except Exception as e:
    print(f"❌ Task 1 failed: {e}")


# ─────────────────────────────────────────────
# TASK 2 — itertools Recipes
# ─────────────────────────────────────────────
# a) Write sliding_window(iterable, n) using itertools
#    Returns list of tuples of n consecutive elements.
#    sliding_window([1,2,3,4,5], 3) → [(1,2,3),(2,3,4),(3,4,5)]
#
# b) Write flatten(nested_list) for one level of nesting
#    using itertools.chain.from_iterable
#    flatten([[1,2],[3],[4,5]]) → [1,2,3,4,5]
#
# c) Write powerset(iterable) returning all subsets
#    powerset([1,2]) → [(), (1,), (2,), (1,2)]
# ─────────────────────────────────────────────

import itertools

# YOUR CODE HERE


# ── Test ──
try:
    assert sliding_window([1, 2, 3, 4, 5], 3) == [(1, 2, 3), (2, 3, 4), (3, 4, 5)]
    assert sliding_window([1, 2], 3) == []
    assert flatten([[1, 2], [3], [4, 5]]) == [1, 2, 3, 4, 5]
    assert flatten([]) == []
    ps = powerset([1, 2])
    assert () in ps
    assert (1,) in ps
    assert (1, 2) in ps
    assert len(ps) == 4
    print("✅ Task 2 passed!")
except Exception as e:
    print(f"❌ Task 2 failed: {e}")


# ─────────────────────────────────────────────
# TASK 3 — Date & Time Utilities
# ─────────────────────────────────────────────
# Write a class DateUtils with static methods:
#   days_between(date_str1, date_str2) → int (absolute)
#     Dates in "YYYY-MM-DD" format.
#   is_weekend(date_str) → bool
#   next_weekday(date_str) → str (YYYY-MM-DD)
#     Returns the next Monday if weekend, else same day
#   time_ago(dt) → str
#     "5 minutes ago", "3 hours ago", "2 days ago", etc.
# ─────────────────────────────────────────────

from datetime import datetime, timedelta, date

# YOUR CODE HERE


# ── Test ──
try:
    assert DateUtils.days_between("2024-01-01", "2024-01-10") == 9
    assert DateUtils.days_between("2024-01-10", "2024-01-01") == 9
    assert DateUtils.is_weekend("2024-01-06") == True   # Saturday
    assert DateUtils.is_weekend("2024-01-08") == False   # Monday
    assert DateUtils.next_weekday("2024-01-06") == "2024-01-08"  # Sat→Mon
    assert DateUtils.next_weekday("2024-01-08") == "2024-01-08"  # Mon→Mon
    
    ago = DateUtils.time_ago(datetime.now() - timedelta(hours=3))
    assert "hour" in ago
    print("✅ Task 3 passed!")
except Exception as e:
    print(f"❌ Task 3 failed: {e}")


# ─────────────────────────────────────────────
# TASK 4 — Regex Text Processor
# ─────────────────────────────────────────────
# Write these functions using the re module:
#   extract_emails(text) → list of email addresses
#   extract_urls(text) → list of URLs (http/https)
#   mask_phone_numbers(text) → text with phone numbers masked
#     "Call 555-123-4567" → "Call ***-***-4567"
#     Handles: 555-123-4567, (555) 123-4567, 555.123.4567
# ─────────────────────────────────────────────

import re

# YOUR CODE HERE


# ── Test ──
try:
    text = "Email me at user@example.com or admin@test.org"
    emails = extract_emails(text)
    assert "user@example.com" in emails
    assert "admin@test.org" in emails
    
    text2 = "Visit https://example.com and http://test.org/page"
    urls = extract_urls(text2)
    assert len(urls) == 2
    
    text3 = "Call 555-123-4567 or (555) 987-6543"
    masked = mask_phone_numbers(text3)
    assert "4567" in masked
    assert "555-123" not in masked
    print("✅ Task 4 passed!")
except Exception as e:
    print(f"❌ Task 4 failed: {e}")


# ─────────────────────────────────────────────
# TASK 5 — functools Memoization & Decorators
# ─────────────────────────────────────────────
# a) Write a memoized fibonacci(n) using @functools.lru_cache
#    Should handle n up to 500 without stack overflow.
#
# b) Write a retry decorator using functools.wraps:
#    @retry(max_attempts=3, delay=0.1)
#    def flaky_func(): ...
#    It retries up to max_attempts on exception, waiting delay secs.
#    Raises last exception if all attempts fail.
#
# c) Write compose(*funcs) that composes functions right-to-left
#    using functools.reduce:
#    compose(f, g, h)(x) == f(g(h(x)))
# ─────────────────────────────────────────────

import functools
import time

# YOUR CODE HERE


# ── Test ──
try:
    assert fibonacci(10) == 55
    assert fibonacci(50) == 12586269025
    
    call_count = 0
    @retry(max_attempts=3, delay=0.01)
    def succeed_third():
        global call_count
        call_count += 1
        if call_count < 3:
            raise ValueError("Not yet")
        return "ok"
    
    assert succeed_third() == "ok"
    assert call_count == 3
    
    double = lambda x: x * 2
    add_one = lambda x: x + 1
    square = lambda x: x ** 2
    transform = compose(double, add_one, square)
    assert transform(3) == 20  # double(add_one(square(3))) = double(10) = 20
    print("✅ Task 5 passed!")
except Exception as e:
    print(f"❌ Task 5 failed: {e}")

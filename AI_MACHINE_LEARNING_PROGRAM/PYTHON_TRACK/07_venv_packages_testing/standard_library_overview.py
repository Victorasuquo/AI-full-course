"""
===========================================================
📘 LESSON 7.2: STANDARD LIBRARY OVERVIEW
===========================================================
Week 7 | Day 1 | Estimated Time: 45-55 minutes
Level: Intermediate
===========================================================

🎯 LEARNING OBJECTIVES:
    1. Explore key stdlib modules (collections, itertools, functools)
    2. Use datetime for dates and times
    3. Use re for regular expressions
    4. Use subprocess for running external commands
    5. Use argparse for CLI argument parsing
    6. Survey other useful stdlib modules

📚 THEORY:
    Python's standard library is VAST. This lesson covers
    the modules you'll use most frequently as a developer.
===========================================================
"""

# =========================================================
# 📝 EXAMPLE 1: collections — Specialized Containers
# =========================================================
print("=== collections ===")

from collections import namedtuple, defaultdict, Counter, deque, OrderedDict

# namedtuple — readable tuples with named fields
Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
print(f"Point: {p}, x={p.x}, y={p.y}")

# defaultdict — dict with default factory
word_counts = defaultdict(int)
for word in "the cat sat on the mat the cat".split():
    word_counts[word] += 1
print(f"Word counts: {dict(word_counts)}")

# Counter — count things easily
text = "abracadabra"
counts = Counter(text)
print(f"Letter counts: {counts}")
print(f"Most common 3: {counts.most_common(3)}")

# deque — double-ended queue (fast append/pop both ends)
dq = deque([1, 2, 3], maxlen=5)
dq.appendleft(0)
dq.append(4)
dq.append(5)  # 0 gets pushed out (maxlen=5)
print(f"Deque: {list(dq)}")

# =========================================================
# 📝 EXAMPLE 2: itertools — Iterator Building Blocks
# =========================================================
print("\n=== itertools ===")

import itertools

# chain — flatten multiple iterables
combined = list(itertools.chain([1, 2], [3, 4], [5, 6]))
print(f"chain: {combined}")

# product — cartesian product
cards = list(itertools.product(["A", "K", "Q"], ["♠", "♥"]))
print(f"product: {cards}")

# combinations & permutations
combs = list(itertools.combinations("ABCD", 2))
print(f"C(4,2): {combs}")

perms = list(itertools.permutations("ABC", 2))
print(f"P(3,2): {perms}")

# groupby — group consecutive items
data = sorted(["apple", "avocado", "banana", "blueberry", "cherry"])
for key, group in itertools.groupby(data, key=lambda x: x[0]):
    print(f"  {key}: {list(group)}")

# islice — slice an iterator
first_five_even = list(itertools.islice((x for x in range(100) if x % 2 == 0), 5))
print(f"First 5 even: {first_five_even}")

# =========================================================
# 📝 EXAMPLE 3: datetime — Dates & Times
# =========================================================
print("\n=== datetime ===")

from datetime import datetime, date, timedelta, timezone

now = datetime.now()
print(f"Now: {now}")
print(f"Formatted: {now.strftime('%Y-%m-%d %H:%M:%S')}")
print(f"ISO: {now.isoformat()}")

# Date arithmetic
tomorrow = now + timedelta(days=1)
last_week = now - timedelta(weeks=1)
print(f"Tomorrow: {tomorrow.strftime('%A, %B %d')}")
print(f"Last week: {last_week.strftime('%Y-%m-%d')}")

# Parse a date string
birthday = datetime.strptime("1990-06-15", "%Y-%m-%d")
age_days = (now - birthday).days
print(f"Age in days: {age_days:,}")

# Timezone-aware
utc_now = datetime.now(timezone.utc)
print(f"UTC: {utc_now.strftime('%Y-%m-%d %H:%M:%S %Z')}")

# =========================================================
# 📝 EXAMPLE 4: re — Regular Expressions
# =========================================================
print("\n=== re (Regular Expressions) ===")

import re

# Basic matching
text = "Contact us at support@example.com or sales@company.org"

# Find all emails
emails = re.findall(r'[\w.+-]+@[\w-]+\.[\w.]+', text)
print(f"Emails: {emails}")

# Search for pattern
match = re.search(r'\d{3}-\d{3}-\d{4}', "Call 555-123-4567 now!")
if match:
    print(f"Phone: {match.group()}")

# Substitution
clean = re.sub(r'\s+', ' ', "  too   many    spaces  ")
print(f"Cleaned: '{clean.strip()}'")

# Named groups
pattern = r'(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})'
m = re.match(pattern, "2024-03-15")
if m:
    print(f"Year: {m.group('year')}, Month: {m.group('month')}")

# Compile for reuse
email_pattern = re.compile(r'^[\w.+-]+@[\w-]+\.[\w.]+$')
print(f"Valid email? {bool(email_pattern.match('test@example.com'))}")
print(f"Valid email? {bool(email_pattern.match('not-an-email'))}")

# =========================================================
# 📝 EXAMPLE 5: functools — Functional Tools
# =========================================================
print("\n=== functools ===")

from functools import lru_cache, partial, reduce

# lru_cache — memoization
@lru_cache(maxsize=128)
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print(f"fib(50) = {fibonacci(50)}")
print(f"Cache info: {fibonacci.cache_info()}")

# partial — pre-fill arguments
def power(base, exponent):
    return base ** exponent

square = partial(power, exponent=2)
cube = partial(power, exponent=3)
print(f"square(5)={square(5)}, cube(3)={cube(3)}")

# reduce — fold a sequence
product = reduce(lambda a, b: a * b, [1, 2, 3, 4, 5])
print(f"Product of 1..5: {product}")

# =========================================================
# 📝 EXAMPLE 6: Other Useful stdlib Modules
# =========================================================
print("\n=== Other Useful Modules ===")

# hashlib — hashing
import hashlib
hash_val = hashlib.sha256(b"Hello, World!").hexdigest()
print(f"SHA-256: {hash_val[:32]}...")

# uuid — unique identifiers
import uuid
print(f"UUID4: {uuid.uuid4()}")

# math — mathematical functions
import math
print(f"π = {math.pi:.10f}")
print(f"√2 = {math.sqrt(2):.10f}")
print(f"log₂(1024) = {math.log2(1024)}")

# statistics — basic stats
import statistics
data = [10, 20, 30, 40, 50]
print(f"mean={statistics.mean(data)}, median={statistics.median(data)}, stdev={statistics.stdev(data):.2f}")

# textwrap — text formatting
import textwrap
long_text = "This is a very long piece of text that needs to be wrapped to fit nicely within a terminal window of limited width."
wrapped = textwrap.fill(long_text, width=40)
print(f"\nWrapped text:\n{wrapped}")


# =========================================================
# ✏️  EXERCISE: exercise_standard_library_overview.py
# =========================================================

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. collections: Counter, defaultdict, namedtuple, deque
2. itertools: chain, product, combinations, groupby, islice
3. datetime: parsing, formatting, arithmetic, timezones
4. re: findall, search, sub, compile, named groups
5. functools: lru_cache, partial, reduce
6. Other: hashlib, uuid, math, statistics, textwrap
7. The stdlib is powerful — check docs before pip install!
"""

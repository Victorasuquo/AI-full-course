"""
===========================================================
✏️  EXERCISE 3.5: FUNCTIONS — INTRODUCTION
===========================================================
Complete each task. Run the file to test your solutions.
===========================================================
"""

# =========================================================
# TASK 1: Math Toolkit
# =========================================================
"""
Implement these mathematical functions:

a) factorial(n) — return n! (0! = 1, no negatives)
b) fibonacci(n) — return nth Fibonacci number (0-indexed: 0,1,1,2,3,5,8...)
c) is_prime(n)  — return True if n is prime
d) gcd(a, b)    — return greatest common divisor
e) lcm(a, b)    — return least common multiple (using gcd)

Expected:
  factorial(5)  → 120
  fibonacci(7)  → 13
  is_prime(17)  → True
  gcd(48, 18)   → 6
  lcm(12, 18)   → 36
"""

def factorial(n):
    # YOUR CODE HERE
    pass

def fibonacci(n):
    # YOUR CODE HERE
    pass

def is_prime(n):
    # YOUR CODE HERE
    pass

def gcd(a, b):
    # YOUR CODE HERE
    pass

def lcm(a, b):
    # YOUR CODE HERE
    pass

# Test
print("=== Task 1: Math Toolkit ===")
fact_tests = [(0, 1), (1, 1), (5, 120), (10, 3628800)]
for n, exp in fact_tests:
    r = factorial(n)
    print(f"  {'✅' if r == exp else '❌'} factorial({n}) = {r} (expected {exp})")

fib_tests = [(0, 0), (1, 1), (7, 13), (10, 55)]
for n, exp in fib_tests:
    r = fibonacci(n)
    print(f"  {'✅' if r == exp else '❌'} fibonacci({n}) = {r} (expected {exp})")

prime_tests = [(2, True), (17, True), (1, False), (15, False), (97, True)]
for n, exp in prime_tests:
    r = is_prime(n)
    print(f"  {'✅' if r == exp else '❌'} is_prime({n}) = {r} (expected {exp})")

print(f"  {'✅' if gcd(48,18)==6 else '❌'} gcd(48,18) = {gcd(48,18)}")
print(f"  {'✅' if lcm(12,18)==36 else '❌'} lcm(12,18) = {lcm(12,18)}")


# =========================================================
# TASK 2: Text Processing Pipeline
# =========================================================
"""
Create a pipeline of composable text functions:

a) clean_text(text) → strip whitespace, lowercase
b) remove_punctuation(text) → remove all non-alphanumeric (keep spaces)
c) count_words(text) → return dict of word frequencies
d) top_n_words(freq_dict, n=5) → return list of (word, count) top n
e) pipeline(text, *funcs) → apply functions in sequence

Expected:
  pipeline("  Hello, World! Hello!  ", clean_text, remove_punctuation)
    → "hello world hello"
"""

def clean_text(text):
    # YOUR CODE HERE
    pass

def remove_punctuation(text):
    # YOUR CODE HERE
    pass

def count_words(text):
    # YOUR CODE HERE
    pass

def top_n_words(freq_dict, n=5):
    # YOUR CODE HERE
    pass

def pipeline(text, *funcs):
    # YOUR CODE HERE
    pass

# Test
print("\n=== Task 2: Text Pipeline ===")
sample = "  Hello, World! Hello Python. Python is GREAT! Great things await.  "

cleaned = pipeline(sample, clean_text, remove_punctuation)
print(f"  Cleaned: '{cleaned}'")

if cleaned:
    freqs = count_words(cleaned)
    print(f"  Word freq: {freqs}")
    
    top = top_n_words(freqs, 3)
    print(f"  Top 3: {top}")


# =========================================================
# TASK 3: Function-Based Calculator
# =========================================================
"""
Build a calculator using functions and a dispatch dictionary.

a) Define functions: add, subtract, multiply, divide, power, modulo
b) Create operations dict mapping operator strings to functions
c) calculate(expression) parses "5 + 3" and returns result
d) Support chained operations: evaluate("3 + 4 * 2") → 14 (left to right)
   Note: no operator precedence — evaluate left to right

Expected:
  calculate("5 + 3")     → 8.0
  calculate("10 / 3")    → 3.333...
  calculate("3 + 4 * 2") → 14.0  (7 * 2, left to right)
"""

def add(a, b):
    # YOUR CODE HERE
    pass

def subtract(a, b):
    # YOUR CODE HERE
    pass

def multiply(a, b):
    # YOUR CODE HERE
    pass

def divide(a, b):
    # YOUR CODE HERE
    pass

def power(a, b):
    # YOUR CODE HERE
    pass

def modulo(a, b):
    # YOUR CODE HERE
    pass

# Map operators to functions
operations = {}  # YOUR CODE: fill this dict

def calculate(expression):
    """Parse and evaluate a math expression (left to right)."""
    # YOUR CODE HERE
    pass

# Test
print("\n=== Task 3: Calculator ===")
calc_tests = [
    ("5 + 3", 8.0),
    ("10 - 4", 6.0),
    ("6 * 7", 42.0),
    ("10 / 3", 10/3),
    ("2 ** 10", 1024.0),
    ("17 % 5", 2.0),
    ("3 + 4 * 2", 14.0),
]
for expr, exp in calc_tests:
    result = calculate(expr)
    status = "✅" if result is not None and abs(result - exp) < 0.001 else "❌"
    print(f"  {status} calculate('{expr}') = {result} (expected {exp})")


# =========================================================
# TASK 4: Decorator Practice
# =========================================================
"""
Create these simple decorator functions:

a) timer(func) → prints execution time of func
b) counter(func) → tracks how many times func is called
   (func.call_count attribute)
c) memoize(func) → caches results for repeated arguments

Expected:
  @counter
  def greet(name): return f"Hello, {name}"
  greet("Alice")  # call_count = 1
  greet("Bob")    # call_count = 2
"""

import time
from functools import wraps

def timer(func):
    # YOUR CODE HERE
    pass

def counter(func):
    # YOUR CODE HERE
    pass

def memoize(func):
    # YOUR CODE HERE
    pass

# Test
print("\n=== Task 4: Decorators ===")

if counter:
    @counter
    def say_hello(name):
        return f"Hello, {name}!"
    
    say_hello("Alice")
    say_hello("Bob")
    say_hello("Charlie")
    count = getattr(say_hello, 'call_count', 'N/A')
    print(f"  say_hello called {count} times (expected 3)")

if memoize:
    @memoize
    def slow_fibonacci(n):
        if n < 2:
            return n
        return slow_fibonacci(n-1) + slow_fibonacci(n-2)
    
    start = time.time()
    result = slow_fibonacci(30)
    elapsed = time.time() - start
    print(f"  fibonacci(30) = {result} (took {elapsed:.4f}s with memoization)")


# =========================================================
# TASK 5: Higher-Order Functions
# =========================================================
"""
Implement these higher-order functions from scratch
(don't use built-in map/filter/reduce):

a) my_map(func, iterable) → apply func to each element
b) my_filter(func, iterable) → keep elements where func returns True
c) my_reduce(func, iterable, initial=None) → reduce to single value
d) compose(*funcs) → return a function that applies all funcs right-to-left

Expected:
  my_map(str.upper, ["hello", "world"]) → ["HELLO", "WORLD"]
  my_filter(lambda x: x > 0, [-1, 2, -3, 4]) → [2, 4]
  my_reduce(lambda a, b: a + b, [1, 2, 3, 4]) → 10
"""

def my_map(func, iterable):
    # YOUR CODE HERE
    pass

def my_filter(func, iterable):
    # YOUR CODE HERE
    pass

def my_reduce(func, iterable, initial=None):
    # YOUR CODE HERE
    pass

def compose(*funcs):
    # YOUR CODE HERE
    pass

# Test
print("\n=== Task 5: Higher-Order Functions ===")
map_r = my_map(str.upper, ["hello", "world"])
print(f"  {'✅' if map_r == ['HELLO','WORLD'] else '❌'} my_map: {map_r}")

filter_r = my_filter(lambda x: x > 0, [-1, 2, -3, 4])
print(f"  {'✅' if filter_r == [2,4] else '❌'} my_filter: {filter_r}")

reduce_r = my_reduce(lambda a, b: a + b, [1, 2, 3, 4])
print(f"  {'✅' if reduce_r == 10 else '❌'} my_reduce: {reduce_r}")

if compose:
    double = lambda x: x * 2
    add_one = lambda x: x + 1
    square = lambda x: x ** 2
    # compose applies right to left: square(add_one(double(3))) = square(7) = 49
    f = compose(square, add_one, double)
    if f:
        result = f(3)
        print(f"  {'✅' if result == 49 else '❌'} compose(sq, +1, ×2)(3) = {result} (expected 49)")


# =========================================================
# 🧪 TEST YOURSELF — Run this file!
# =========================================================
print("\n" + "=" * 50)
print("Review the ✅ and ❌ above to check your work!")
print("=" * 50)

# =========================================================
# 📤 SUBMISSION: Save and submit this file.
# =========================================================

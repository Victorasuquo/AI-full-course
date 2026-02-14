"""
===========================================================
📘 LESSON 4.1: ADVANCED FUNCTIONS
===========================================================
Week 4 | Day 1 | Estimated Time: 55-65 minutes
Level: Intermediate
===========================================================

🎯 LEARNING OBJECTIVES:
    1. Master closures and factory functions
    2. Build and apply decorators
    3. Understand recursion with base cases
    4. Use generators and yield
    5. Apply functional programming patterns

📚 THEORY:
    CLOSURES: Inner function remembers outer scope
    DECORATORS: Wrap functions to add behavior
    RECURSION: Function calls itself with smaller input
    GENERATORS: Lazy iterators using yield
===========================================================
"""

# =========================================================
# 📝 EXAMPLE 1: Closures & Factory Functions
# =========================================================
print("=== Closures & Factories ===")

def make_validator(min_val, max_val):
    """Factory: creates a validator for a specific range."""
    def validate(value):
        if min_val <= value <= max_val:
            return True, f"{value} is valid ({min_val}-{max_val})"
        return False, f"{value} is out of range ({min_val}-{max_val})"
    return validate

# Create specialized validators
age_validator = make_validator(0, 150)
score_validator = make_validator(0, 100)
temp_validator = make_validator(-50, 60)

print(age_validator(25))
print(score_validator(105))
print(temp_validator(-10))

# Closure with mutable state
def make_accumulator(initial=0):
    """Create an accumulator that remembers running total."""
    total = [initial]  # List to allow mutation in closure
    
    def add(value):
        total[0] += value
        return total[0]
    
    def get_total():
        return total[0]
    
    return add, get_total

add, get_total = make_accumulator(100)
print(f"\nAccumulator: {add(50)}, {add(25)}, {add(-10)}")
print(f"Final total: {get_total()}")

# =========================================================
# 📝 EXAMPLE 2: Decorators in Depth
# =========================================================
print("\n=== Decorators ===")

from functools import wraps
import time

# Basic decorator
def log_calls(func):
    """Log every call to the decorated function."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"  📞 Calling {func.__name__}({args}, {kwargs})")
        result = func(*args, **kwargs)
        print(f"  📤 {func.__name__} returned {result}")
        return result
    return wrapper

@log_calls
def multiply(a, b):
    """Multiply two numbers."""
    return a * b

multiply(3, 7)

# Decorator with parameters
def retry(max_attempts=3, delay=0.1):
    """Retry a function on failure."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"  ⚠️ Attempt {attempt} failed: {e}")
                    if attempt < max_attempts:
                        time.sleep(delay)
            raise Exception(f"Failed after {max_attempts} attempts")
        return wrapper
    return decorator

@retry(max_attempts=3)
def unstable_operation():
    """Simulates an operation that might fail."""
    import random
    if random.random() < 0.5:
        raise ValueError("Random failure!")
    return "Success!"

try:
    result = unstable_operation()
    print(f"  Result: {result}")
except Exception as e:
    print(f"  Final failure: {e}")

# =========================================================
# 📝 EXAMPLE 3: Recursion
# =========================================================
print("\n=== Recursion ===")

# Classic: factorial
def factorial(n):
    """Calculate n! recursively."""
    if n <= 1:          # Base case
        return 1
    return n * factorial(n - 1)  # Recursive case

print(f"5! = {factorial(5)}")

# Tree traversal (nested dict)
def flatten_dict(d, parent_key="", sep="."):
    """Flatten a nested dictionary."""
    items = {}
    for key, value in d.items():
        new_key = f"{parent_key}{sep}{key}" if parent_key else key
        if isinstance(value, dict):
            items.update(flatten_dict(value, new_key, sep))
        else:
            items[new_key] = value
    return items

config = {
    "database": {
        "host": "localhost",
        "port": 5432,
        "credentials": {
            "user": "admin",
            "password": "secret"
        }
    },
    "debug": True
}
print(f"\nFlattened: {flatten_dict(config)}")

# Tower of Hanoi
def hanoi(n, source="A", target="C", auxiliary="B"):
    """Solve Tower of Hanoi puzzle."""
    if n == 1:
        print(f"  Move disk 1: {source} → {target}")
        return
    hanoi(n - 1, source, auxiliary, target)
    print(f"  Move disk {n}: {source} → {target}")
    hanoi(n - 1, auxiliary, target, source)

print("\nTower of Hanoi (3 disks):")
hanoi(3)

# =========================================================
# 📝 EXAMPLE 4: Generators
# =========================================================
print("\n=== Generators ===")

# Generator function
def fibonacci_gen(limit):
    """Generate Fibonacci numbers up to limit."""
    a, b = 0, 1
    while a < limit:
        yield a
        a, b = b, a + b

print("Fibonacci < 100:", list(fibonacci_gen(100)))

# Infinite generator
def count_up(start=0, step=1):
    """Count up forever (use with next() or islice)."""
    n = start
    while True:
        yield n
        n += step

counter = count_up(10, 5)
print(f"\nFirst 5 from counter: {[next(counter) for _ in range(5)]}")

# Generator pipeline
def read_data():
    """Simulate reading data records."""
    data = [
        {"name": "Alice", "score": 95},
        {"name": "Bob", "score": 67},
        {"name": "Charlie", "score": 82},
        {"name": "Diana", "score": 91},
        {"name": "Eve", "score": 58},
    ]
    for record in data:
        yield record

def filter_passing(records, threshold=70):
    """Filter records above threshold."""
    for record in records:
        if record["score"] >= threshold:
            yield record

def format_output(records):
    """Format records for display."""
    for record in records:
        yield f"  ✅ {record['name']}: {record['score']}"

# Chain the pipeline
pipeline = format_output(filter_passing(read_data()))
print("\nPassing students:")
for line in pipeline:
    print(line)

# =========================================================
# 📝 EXAMPLE 5: Functional Programming Patterns
# =========================================================
print("\n=== Functional Patterns ===")

from functools import reduce

# Map, filter, reduce with lambda
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

squared = list(map(lambda x: x**2, numbers))
evens = list(filter(lambda x: x % 2 == 0, numbers))
total = reduce(lambda a, b: a + b, numbers)

print(f"Numbers:  {numbers}")
print(f"Squared:  {squared}")
print(f"Evens:    {evens}")
print(f"Sum:      {total}")

# Partial functions
from functools import partial

def power(base, exponent):
    return base ** exponent

square = partial(power, exponent=2)
cube = partial(power, exponent=3)

print(f"\nsquare(5) = {square(5)}")
print(f"cube(3) = {cube(3)}")

# Function composition
def compose(*funcs):
    """Compose functions right to left."""
    def composed(x):
        result = x
        for f in reversed(funcs):
            result = f(result)
        return result
    return composed

add_one = lambda x: x + 1
double = lambda x: x * 2
negate = lambda x: -x

transform = compose(negate, double, add_one)
print(f"compose(negate, double, add_one)(5) = {transform(5)}")
# add_one(5)=6, double(6)=12, negate(12)=-12


# =========================================================
# ✏️  EXERCISE: exercise_functions_advanced.py
# =========================================================

# =========================================================
# 📋 ASSIGNMENT:
# =========================================================
"""
BUILD: Plugin System

Create a function-based plugin architecture:
  - register_plugin(name, func) → register a plugin
  - run_plugin(name, *args) → execute a plugin
  - list_plugins() → show all registered plugins
  - plugin_decorator → @plugin("name") decorator
  - before_hook / after_hook → run code around plugins
"""

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. Closures capture enclosing scope — great for factories
2. Decorators add behavior without modifying functions
3. Use @wraps to preserve function metadata
4. Recursion needs a base case to avoid infinite recursion
5. Generators yield values lazily — memory efficient
6. Pipeline pattern chains generators for clean data flow
7. functools provides partial, reduce, wraps, lru_cache
"""

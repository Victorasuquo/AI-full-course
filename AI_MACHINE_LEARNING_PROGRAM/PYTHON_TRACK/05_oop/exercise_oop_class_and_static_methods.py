"""
===========================================================
✏️  EXERCISE 5.3: CLASS & STATIC METHODS
===========================================================
Week 5 | Practice | 5 Tasks
Ref: oop_class_and_static_methods.py
===========================================================
"""

# ─────────────────────────────────────────────
# TASK 1 — Temperature Class with Factory Methods
# ─────────────────────────────────────────────
# Create a Temperature class (stores Celsius internally):
#   - __init__(celsius)
#   - @classmethod from_fahrenheit(f): creates from °F
#   - @classmethod from_kelvin(k): creates from K
#   - to_fahrenheit(): returns °F value
#   - to_kelvin(): returns K value
#   - __str__: "25.00°C"
#   - __repr__: Temperature(celsius=25.0)
#
# Formulas: F = C * 9/5 + 32 | K = C + 273.15
#
# Expected Output:
#   100.00°C → 212.00°F → 373.15K
#   From 98.6°F → 37.00°C
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    t1 = Temperature(100)
    assert abs(t1.to_fahrenheit() - 212.0) < 0.01
    assert abs(t1.to_kelvin() - 373.15) < 0.01
    t2 = Temperature.from_fahrenheit(98.6)
    assert abs(t2.celsius - 37.0) < 0.01
    t3 = Temperature.from_kelvin(0)
    assert abs(t3.celsius - (-273.15)) < 0.01
    print("✅ Task 1 passed!")
except Exception as e:
    print(f"❌ Task 1 failed: {e}")


# ─────────────────────────────────────────────
# TASK 2 — IDGenerator with Class State
# ─────────────────────────────────────────────
# Create an IDGenerator class:
#   - Class variable _counter = 0, _prefix = "ID"
#   - @classmethod set_prefix(prefix): changes prefix
#   - @classmethod next_id(): returns f"{prefix}-{counter:04d}"
#     and increments counter
#   - @classmethod reset(): resets counter to 0
#   - @staticmethod is_valid_id(id_string): checks format
#     (PREFIX-NNNN where N is a digit)
#
# Expected Output:
#   ID-0001, ID-0002, USR-0001
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    IDGenerator.reset()
    id1 = IDGenerator.next_id()
    id2 = IDGenerator.next_id()
    assert id1 == "ID-0001"
    assert id2 == "ID-0002"
    IDGenerator.set_prefix("USR")
    IDGenerator.reset()
    assert IDGenerator.next_id() == "USR-0001"
    assert IDGenerator.is_valid_id("USR-0001") == True
    assert IDGenerator.is_valid_id("bad") == False
    print("✅ Task 2 passed!")
except Exception as e:
    print(f"❌ Task 2 failed: {e}")


# ─────────────────────────────────────────────
# TASK 3 — Employee with Factory Methods
# ─────────────────────────────────────────────
# Create an Employee class:
#   - __init__(name, department, salary)
#   - @classmethod from_string(s): "John-Engineering-75000"
#   - @classmethod from_dict(d): {"name":..., "dept":..., "salary":...}
#   - @staticmethod validate_salary(salary): True if 0 < salary < 1_000_000
#   - Instance count tracked with class variable
#   - __repr__: Employee('John', 'Engineering', 75000)
#
# Expected Output:
#   Employee('John', 'Engineering', 75000)
#   Total employees: 2
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    Employee._count = 0  # reset for testing
    e1 = Employee("John", "Engineering", 75000)
    e2 = Employee.from_string("Jane-Marketing-80000")
    e3 = Employee.from_dict({"name": "Bob", "dept": "HR", "salary": 65000})
    assert e2.name == "Jane"
    assert e2.department == "Marketing"
    assert e2.salary == 80000
    assert e3.department == "HR"
    assert Employee.validate_salary(50000) == True
    assert Employee.validate_salary(-1) == False
    assert Employee.validate_salary(2_000_000) == False
    print("✅ Task 3 passed!")
except Exception as e:
    print(f"❌ Task 3 failed: {e}")


# ─────────────────────────────────────────────
# TASK 4 — MathUtils Static Utility Class
# ─────────────────────────────────────────────
# Create a MathUtils class with only static methods:
#   - @staticmethod factorial(n): returns n! (iterative)
#   - @staticmethod fibonacci(n): returns nth Fibonacci number
#   - @staticmethod is_prime(n): True if n is prime
#   - @staticmethod gcd(a, b): greatest common divisor
#   - @staticmethod lcm(a, b): least common multiple
#
# Expected Output:
#   5! = 120
#   fib(10) = 55
#   is_prime(17) = True
#   gcd(48, 18) = 6
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    assert MathUtils.factorial(5) == 120
    assert MathUtils.factorial(0) == 1
    assert MathUtils.fibonacci(10) == 55
    assert MathUtils.fibonacci(1) == 1
    assert MathUtils.is_prime(17) == True
    assert MathUtils.is_prime(4) == False
    assert MathUtils.is_prime(2) == True
    assert MathUtils.gcd(48, 18) == 6
    assert MathUtils.lcm(4, 6) == 12
    print("✅ Task 4 passed!")
except Exception as e:
    print(f"❌ Task 4 failed: {e}")


# ─────────────────────────────────────────────
# TASK 5 — Registry Pattern
# ─────────────────────────────────────────────
# Create a Plugin class with a registry pattern:
#   - Class variable _registry = {} (name → class mapping)
#   - @classmethod register(name): decorator that adds to registry
#   - @classmethod create(name, *args, **kwargs): creates instance
#     from registry (raise KeyError if not found)
#   - @classmethod list_plugins(): returns sorted list of names
#
# Usage:
#   @Plugin.register("json")
#   class JsonParser(Plugin):
#       def parse(self, data): ...
#
# Expected Output:
#   Available: ['csv', 'json']
#   JsonParser parses: {"key": "value"}
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    # Define some test plugins
    @Plugin.register("json")
    class JsonPlugin(Plugin):
        def parse(self, data):
            return f"JSON: {data}"

    @Plugin.register("csv")
    class CsvPlugin(Plugin):
        def parse(self, data):
            return f"CSV: {data}"

    assert "json" in Plugin.list_plugins()
    assert "csv" in Plugin.list_plugins()
    
    j = Plugin.create("json")
    assert j.parse("test") == "JSON: test"
    
    try:
        Plugin.create("xml")
        assert False
    except KeyError:
        pass
    
    print("✅ Task 5 passed!")
except Exception as e:
    print(f"❌ Task 5 failed: {e}")

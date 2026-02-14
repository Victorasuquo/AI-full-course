"""
===========================================================
📘 LESSON 6.4: CUSTOM EXCEPTIONS & ERROR DESIGN
===========================================================
Week 6 | Day 2 | Estimated Time: 40-50 minutes
Level: Intermediate
===========================================================

🎯 LEARNING OBJECTIVES:
    1. Create custom exception classes
    2. Build exception hierarchies
    3. Add attributes and context to exceptions
    4. Design error handling strategies
    5. Use context managers for resource safety
    6. Implement retry patterns

📚 THEORY:
    CUSTOM EXCEPTION RULES:
    ─────────────────────────────────────────────
    • Always inherit from Exception (not BaseException)
    • Name ends with 'Error' (convention)
    • Add __init__ for extra context (message, code, etc.)
    • Group related errors in a hierarchy
===========================================================
"""

# =========================================================
# 📝 EXAMPLE 1: Basic Custom Exceptions
# =========================================================
print("=== Custom Exceptions ===")

class ValidationError(Exception):
    """Raised when input validation fails."""
    def __init__(self, field, value, message=None):
        self.field = field
        self.value = value
        self.message = message or f"Invalid value for {field}: {value!r}"
        super().__init__(self.message)

class RequiredFieldError(ValidationError):
    """Raised when a required field is missing."""
    def __init__(self, field):
        super().__init__(field, None, f"Required field missing: {field}")

class RangeError(ValidationError):
    """Raised when value is out of allowed range."""
    def __init__(self, field, value, min_val, max_val):
        self.min_val = min_val
        self.max_val = max_val
        msg = f"{field} must be {min_val}-{max_val}, got {value}"
        super().__init__(field, value, msg)

# Usage
def validate_user(data):
    if "name" not in data:
        raise RequiredFieldError("name")
    if "age" not in data:
        raise RequiredFieldError("age")
    if not isinstance(data["age"], int):
        raise ValidationError("age", data["age"], "Age must be integer")
    if not 0 <= data["age"] <= 150:
        raise RangeError("age", data["age"], 0, 150)
    return True

test_cases = [
    {},
    {"name": "Alice"},
    {"name": "Alice", "age": "thirty"},
    {"name": "Alice", "age": -5},
    {"name": "Alice", "age": 30},
]

for data in test_cases:
    try:
        validate_user(data)
        print(f"  ✅ Valid: {data}")
    except ValidationError as e:
        print(f"  ❌ {type(e).__name__}: {e}")

# =========================================================
# 📝 EXAMPLE 2: Exception Hierarchy for an App
# =========================================================
print("\n=== Exception Hierarchy ===")

# Base exception for the application
class AppError(Exception):
    """Base error for our application."""
    def __init__(self, message, code=None):
        super().__init__(message)
        self.code = code

class AuthError(AppError):
    """Authentication/authorization errors."""
    pass

class NotFoundError(AppError):
    """Resource not found errors."""
    pass

class PermissionDeniedError(AuthError):
    """User doesn't have permission."""
    pass

class InvalidTokenError(AuthError):
    """Token is expired or invalid."""
    pass

# Callers can catch broadly or specifically
def api_request(token, resource):
    if not token:
        raise InvalidTokenError("No token provided", code=401)
    if token == "expired":
        raise InvalidTokenError("Token has expired", code=401)
    if resource == "admin":
        raise PermissionDeniedError("Admin access required", code=403)
    if resource == "missing":
        raise NotFoundError(f"Resource not found", code=404)
    return {"status": "ok", "data": resource}

test_requests = [
    (None, "data"),
    ("expired", "data"),
    ("valid", "admin"),
    ("valid", "missing"),
    ("valid", "users"),
]

for token, resource in test_requests:
    try:
        result = api_request(token, resource)
        print(f"  ✅ {result}")
    except AuthError as e:
        print(f"  🔒 Auth [{e.code}]: {e}")
    except NotFoundError as e:
        print(f"  🔍 [{e.code}]: {e}")
    except AppError as e:
        print(f"  ❌ [{e.code}]: {e}")

# =========================================================
# 📝 EXAMPLE 3: Context Manager for Resource Safety
# =========================================================
print("\n=== Context Managers ===")

class DatabaseConnection:
    """Simulated database connection with context manager."""
    
    def __init__(self, db_name):
        self.db_name = db_name
        self.connected = False
        self.queries = 0
    
    def connect(self):
        print(f"  🔌 Connecting to '{self.db_name}'...")
        self.connected = True
    
    def disconnect(self):
        print(f"  🔌 Disconnecting from '{self.db_name}' ({self.queries} queries)")
        self.connected = False
    
    def query(self, sql):
        if not self.connected:
            raise RuntimeError("Not connected")
        self.queries += 1
        print(f"  📊 Query {self.queries}: {sql}")
        return [{"result": "data"}]
    
    def __enter__(self):
        self.connect()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.disconnect()
        if exc_type:
            print(f"  ⚠️  Error occurred: {exc_val}")
        return False  # Don't suppress exceptions

# Usage — guaranteed cleanup
with DatabaseConnection("mydb") as db:
    db.query("SELECT * FROM users")
    db.query("SELECT * FROM orders")

print()

# Even with errors, disconnect is called
try:
    with DatabaseConnection("mydb") as db:
        db.query("SELECT * FROM users")
        raise ValueError("Something went wrong!")
except ValueError:
    print("  Handled error — DB was still disconnected properly")

# =========================================================
# 📝 EXAMPLE 4: Retry Pattern
# =========================================================
print("\n=== Retry Pattern ===")

import time
import random

class RetryError(Exception):
    """Raised after all retry attempts are exhausted."""
    def __init__(self, message, attempts, last_error):
        super().__init__(message)
        self.attempts = attempts
        self.last_error = last_error

def retry(func, max_attempts=3, delay=0.1):
    """Retry a function up to max_attempts times."""
    last_error = None
    for attempt in range(1, max_attempts + 1):
        try:
            result = func()
            print(f"  ✅ Attempt {attempt}: Success!")
            return result
        except Exception as e:
            last_error = e
            print(f"  ⚠️  Attempt {attempt}: {e}")
            if attempt < max_attempts:
                time.sleep(delay)
    
    raise RetryError(
        f"Failed after {max_attempts} attempts",
        max_attempts,
        last_error
    )

# Simulated flaky operation
call_count = 0
def flaky_operation():
    global call_count
    call_count += 1
    if call_count < 3:
        raise ConnectionError("Server unavailable")
    return "Data received!"

try:
    call_count = 0
    result = retry(flaky_operation, max_attempts=5)
    print(f"  Result: {result}")
except RetryError as e:
    print(f"  ❌ {e} (last: {e.last_error})")

# =========================================================
# 📝 EXAMPLE 5: Error Aggregation
# =========================================================
print("\n=== Error Aggregation ===")

class BatchError(Exception):
    """Collects multiple errors from batch processing."""
    def __init__(self, errors):
        self.errors = errors
        msg = f"{len(errors)} errors during batch processing"
        super().__init__(msg)
    
    def summary(self):
        lines = [f"Batch processing: {len(self.errors)} errors"]
        for i, (item, error) in enumerate(self.errors, 1):
            lines.append(f"  {i}. Item {item!r}: {error}")
        return "\n".join(lines)

def process_batch(items):
    """Process items, collecting all errors instead of failing on first."""
    results = []
    errors = []
    
    for item in items:
        try:
            result = int(item) * 2
            results.append(result)
        except (ValueError, TypeError) as e:
            errors.append((item, str(e)))
    
    if errors:
        raise BatchError(errors)
    
    return results

items = ["5", "10", "abc", "15", None, "20", "xyz"]

try:
    results = process_batch(items)
except BatchError as e:
    print(e.summary())


# =========================================================
# ✏️  EXERCISE: exercise_custom_exceptions_and_error_design.py
# =========================================================

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. Custom exceptions inherit from Exception
2. Add attributes (field, code, value) for rich error context
3. Build hierarchies: AppError → AuthError → InvalidTokenError
4. Context managers (__enter__/__exit__) guarantee cleanup
5. Retry patterns handle transient failures
6. Batch errors collect all failures instead of stopping at first
7. Catch specific exceptions first, broad ones later
"""

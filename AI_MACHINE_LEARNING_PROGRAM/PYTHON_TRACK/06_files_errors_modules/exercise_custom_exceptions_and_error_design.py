"""
===========================================================
✏️  EXERCISE 6.4: CUSTOM EXCEPTIONS & ERROR DESIGN
===========================================================
Week 6 | Practice | 5 Tasks
Ref: custom_exceptions_and_error_design.py
===========================================================
"""

# ─────────────────────────────────────────────
# TASK 1 — Banking Exception Hierarchy
# ─────────────────────────────────────────────
# Create these custom exceptions:
#   BankError(Exception): base, has 'code' attribute
#   InsufficientFundsError(BankError): has 'balance' and 'amount'
#   AccountLockedError(BankError): has 'reason'
#   InvalidAmountError(BankError): has 'amount'
#   TransferError(BankError): has 'from_acct', 'to_acct'
#
# Create a BankAccount class that uses them:
#   - deposit(amount) → raises InvalidAmountError if <= 0
#   - withdraw(amount) → raises InsufficientFundsError / AccountLockedError
#   - lock(reason) / unlock()
#
# Expected Output:
#   ❌ InsufficientFundsError: Cannot withdraw $500 (balance: $100)
#   ❌ AccountLockedError: Suspicious activity
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    acct = BankAccount("Alice", 100)
    acct.deposit(50)
    assert acct.balance == 150
    
    try:
        acct.deposit(-10)
        assert False
    except InvalidAmountError as e:
        assert e.amount == -10
    
    try:
        acct.withdraw(500)
        assert False
    except InsufficientFundsError as e:
        assert e.balance == 150
        assert e.amount == 500
    
    acct.lock("Suspicious activity")
    try:
        acct.withdraw(10)
        assert False
    except AccountLockedError as e:
        assert "Suspicious" in e.reason
    
    print("✅ Task 1 passed!")
except Exception as e:
    print(f"❌ Task 1 failed: {e}")


# ─────────────────────────────────────────────
# TASK 2 — Form Validation System
# ─────────────────────────────────────────────
# Create:
#   FormValidationError(Exception): has 'errors' dict {field: [messages]}
#   
#   FormValidator class:
#     - add_rule(field, rule_func, message): adds validation rule
#     - validate(data): runs all rules, collects ALL errors
#       → raises FormValidationError with all errors if any fail
#       → returns True if all pass
#
# A rule_func takes the value and returns True/False.
#
# Expected Output:
#   FormValidationError: 2 field(s) with errors
#   {"name": ["Name is required"], "email": ["Invalid email format"]}
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    validator = FormValidator()
    validator.add_rule("name", lambda v: bool(v), "Name is required")
    validator.add_rule("name", lambda v: len(v) >= 2, "Name too short")
    validator.add_rule("email", lambda v: "@" in v, "Invalid email")
    validator.add_rule("age", lambda v: isinstance(v, int), "Age must be int")
    validator.add_rule("age", lambda v: 0 <= v <= 150, "Age out of range")
    
    # Valid data
    assert validator.validate({"name": "Alice", "email": "a@b.com", "age": 30}) == True
    
    # Invalid data — should collect ALL errors
    try:
        validator.validate({"name": "", "email": "bad", "age": -5})
        assert False
    except FormValidationError as e:
        assert "name" in e.errors
        assert "email" in e.errors
        assert len(e.errors) >= 2
    
    print("✅ Task 2 passed!")
except Exception as e:
    print(f"❌ Task 2 failed: {e}")


# ─────────────────────────────────────────────
# TASK 3 — Resource Manager (Context Manager)
# ─────────────────────────────────────────────
# Create a ResourcePool context manager:
#   - __init__(name, max_connections=5)
#   - acquire(): returns a connection ID (raises if at max)
#   - release(conn_id): releases a connection
#   - __enter__: acquires and returns self + conn_id
#   - __exit__: auto-releases, logs errors
#   - active property: number of active connections
#
# Create PoolExhaustedError for when max is reached.
#
# Expected Output:
#   Acquired connection #1
#   Released connection #1
#   Active: 0 (auto-released)
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    pool = ResourcePool("TestDB", max_connections=2)
    
    # Normal usage
    with pool as (p, conn_id):
        assert p.active == 1
    assert pool.active == 0  # Auto-released
    
    # Exhaust pool
    c1 = pool.acquire()
    c2 = pool.acquire()
    try:
        c3 = pool.acquire()
        assert False
    except PoolExhaustedError:
        pass
    pool.release(c1)
    pool.release(c2)
    
    print("✅ Task 3 passed!")
except Exception as e:
    print(f"❌ Task 3 failed: {e}")


# ─────────────────────────────────────────────
# TASK 4 — Retry Decorator
# ─────────────────────────────────────────────
# Create a retry decorator that:
#   - retry(max_attempts=3, exceptions=(Exception,), delay=0)
#   - Retries the function on specified exceptions
#   - Raises RetryExhaustedError after all attempts fail
#   - RetryExhaustedError has: attempts, last_error, function_name
#
# Usage:
#   @retry(max_attempts=3, exceptions=(ConnectionError,))
#   def connect():
#       ...
#
# Expected Output:
#   Attempt 1 failed: Connection refused
#   Attempt 2 failed: Connection refused
#   Attempt 3: Success!
# ─────────────────────────────────────────────

import functools
import time

# YOUR CODE HERE


# ── Test ──
try:
    call_count = 0
    
    @retry(max_attempts=3, exceptions=(ConnectionError,))
    def flaky_connect():
        global call_count
        call_count += 1
        if call_count < 3:
            raise ConnectionError("Server down")
        return "Connected!"
    
    call_count = 0
    result = flaky_connect()
    assert result == "Connected!"
    assert call_count == 3
    
    # Should exhaust retries
    @retry(max_attempts=2, exceptions=(ValueError,))
    def always_fails():
        raise ValueError("Always bad")
    
    try:
        always_fails()
        assert False
    except RetryExhaustedError as e:
        assert e.attempts == 2
    
    print("✅ Task 4 passed!")
except Exception as e:
    print(f"❌ Task 4 failed: {e}")


# ─────────────────────────────────────────────
# TASK 5 — Error Report Builder
# ─────────────────────────────────────────────
# Create an ErrorReport class that:
#   - Collects errors during a processing pipeline
#   - add_error(category, message, severity="medium", context=None)
#   - errors_by_category(): dict of category → [errors]
#   - errors_by_severity(level): filter by severity
#   - summary(): returns formatted report string
#   - has_critical: property, True if any severity=="critical"
#   - __len__: total error count
#   - raise_if_critical(): raises CriticalErrorReport if any critical
#
# CriticalErrorReport(Exception): has 'report' attribute
#
# Expected Output:
#   Error Report: 5 errors
#   CRITICAL (1): ...
#   HIGH (2): ...
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    report = ErrorReport()
    report.add_error("data", "Missing field: name", "high")
    report.add_error("data", "Invalid email format", "medium")
    report.add_error("auth", "Token expired", "high")
    report.add_error("system", "Disk space critical", "critical")
    report.add_error("data", "Duplicate entry", "low")
    
    assert len(report) == 5
    assert len(report.errors_by_category()["data"]) == 3
    assert len(report.errors_by_severity("high")) == 2
    assert report.has_critical == True
    
    try:
        report.raise_if_critical()
        assert False
    except CriticalErrorReport as e:
        assert "critical" in str(e).lower() or hasattr(e, 'report')
    
    print("✅ Task 5 passed!")
except Exception as e:
    print(f"❌ Task 5 failed: {e}")

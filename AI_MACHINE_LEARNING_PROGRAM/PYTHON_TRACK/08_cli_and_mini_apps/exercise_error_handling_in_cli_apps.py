"""
===========================================================
✏️  EXERCISE 8.4: ERROR HANDLING IN CLI APPS
===========================================================
Week 8 | Practice | 5 Tasks
Ref: error_handling_in_cli_apps.py
===========================================================
"""

# ─────────────────────────────────────────────
# TASK 1 — CLI Error Hierarchy
# ─────────────────────────────────────────────
# Create an exception hierarchy for a CLI app:
#   CLIError (base, has exit_code, hint)
#     ├── InputError (exit_code=2)
#     │     ├── ValidationError
#     │     └── ParseError
#     ├── FileError (exit_code=3)
#     │     ├── FileNotFoundCLI
#     │     └── FilePermissionError
#     └── NetworkError (exit_code=4)
#           ├── ConnectionError
#           └── TimeoutError
#
# Each should have: message, hint, exit_code
# Each should have a user_message() method returning a 
# user-friendly formatted string.
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    e1 = ValidationError("Email format invalid", hint="Use name@domain.com")
    assert e1.exit_code == 2
    assert "hint" in e1.user_message().lower() or "name@domain.com" in e1.user_message()
    
    e2 = FileNotFoundCLI("/data/input.csv")
    assert e2.exit_code == 3
    assert "input.csv" in str(e2)
    
    e3 = TimeoutCLI("API request timed out", hint="Check your internet connection")
    assert e3.exit_code == 4
    
    # Test inheritance
    assert isinstance(e1, InputError)
    assert isinstance(e1, CLIError)
    assert isinstance(e2, FileError)
    assert isinstance(e3, NetworkError)
    
    print("✅ Task 1 passed!")
except Exception as e:
    print(f"❌ Task 1 failed: {e}")


# ─────────────────────────────────────────────
# TASK 2 — Error Handler Decorator
# ─────────────────────────────────────────────
# Write @handle_errors that wraps functions:
#   - Catches CLIError subclasses → user-friendly message + exit code
#   - Catches KeyboardInterrupt → clean message + exit 130
#   - Catches any other Exception → "unexpected error" + exit 1
#   - On success → returns 0
#   - Stores last_error for inspection
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    results = []
    
    @handle_errors
    def good_func():
        results.append("good")
        return "success"
    
    @handle_errors
    def bad_func():
        raise ValidationError("bad input")
    
    @handle_errors
    def crash_func():
        raise RuntimeError("unexpected")
    
    assert good_func() == 0
    assert "good" in results
    
    assert bad_func() == 2  # InputError exit code
    assert crash_func() == 1  # general error
    
    print("✅ Task 2 passed!")
except Exception as e:
    print(f"❌ Task 2 failed: {e}")


# ─────────────────────────────────────────────
# TASK 3 — Retry with Strategy
# ─────────────────────────────────────────────
# Write retry(max_attempts, strategy, on_retry=None) decorator.
# strategy: "fixed", "exponential", "linear"
#   fixed(delay=1): always wait delay
#   exponential(base=0.1): wait base * 2^attempt
#   linear(delay=0.5): wait delay * attempt
#
# on_retry: callback(attempt, error, next_delay) called before retry
# ─────────────────────────────────────────────

import time

# YOUR CODE HERE


# ── Test ──
try:
    call_log = []
    retry_log = []
    
    @retry(max_attempts=4, strategy="fixed", delay=0.01,
           on_retry=lambda a, e, d: retry_log.append(a))
    def fail_twice():
        call_log.append(1)
        if len(call_log) < 3:
            raise ConnectionError("fail")
        return "done"
    
    result = fail_twice()
    assert result == "done"
    assert len(call_log) == 3
    assert len(retry_log) == 2  # retried twice before success
    
    # Test total failure
    counter = [0]
    
    @retry(max_attempts=3, strategy="fixed", delay=0.01)
    def always_fails():
        counter[0] += 1
        raise ValueError("always")
    
    try:
        always_fails()
        assert False, "Should raise"
    except ValueError:
        pass
    assert counter[0] == 3
    
    print("✅ Task 3 passed!")
except Exception as e:
    print(f"❌ Task 3 failed: {e}")


# ─────────────────────────────────────────────
# TASK 4 — Error Report Generator
# ─────────────────────────────────────────────
# Write ErrorReport that collects errors during a run
# and generates a summary:
#   report = ErrorReport()
#   report.record(error, context={"file": "data.csv", "line": 42})
#   report.record(error2, context={"step": "validation"})
#   report.summary() → formatted string with counts by type
#   report.has_critical() → bool (any error with exit_code >= 3)
#   report.to_dict() → serializable dict
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    report = ErrorReport()
    report.record(ValidationError("bad email"), context={"field": "email"})
    report.record(ValidationError("bad name"), context={"field": "name"})
    report.record(FileNotFoundCLI("/missing.csv"), context={"step": "load"})
    
    summary = report.summary()
    assert "ValidationError" in summary or "validation" in summary.lower()
    assert "2" in summary  # two validation errors
    
    assert report.has_critical() == True  # FileNotFoundCLI has exit_code 3
    assert report.count() == 3
    
    d = report.to_dict()
    assert len(d["errors"]) == 3
    
    print("✅ Task 4 passed!")
except Exception as e:
    print(f"❌ Task 4 failed: {e}")


# ─────────────────────────────────────────────
# TASK 5 — Safe Resource Manager
# ─────────────────────────────────────────────
# Write SafeResource context manager that:
#   with SafeResource("database") as r:
#       r.acquire()  # opens/connects
#       r.use()      # work
#   # auto-releases even on error
#
# Features:
#   - Tracks state: "idle" → "acquired" → "released"
#   - on_error callback
#   - Logs all state transitions
#   - Always releases on __exit__, even on exception
#   - Can check r.state and r.log
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    # Normal usage
    with SafeResource("db") as r:
        r.acquire()
        assert r.state == "acquired"
    assert r.state == "released"
    assert len(r.log) >= 2  # acquire + release
    
    # Error case — should still release
    error_caught = False
    try:
        with SafeResource("file") as r:
            r.acquire()
            raise RuntimeError("oops")
    except RuntimeError:
        error_caught = True
    
    assert error_caught
    assert r.state == "released"  # released despite error
    
    # With error callback
    error_log = []
    with SafeResource("net", on_error=lambda e: error_log.append(str(e))) as r:
        r.acquire()
        try:
            raise ValueError("network issue")
        except ValueError:
            pass  # handled internally
    assert r.state == "released"
    
    print("✅ Task 5 passed!")
except Exception as e:
    print(f"❌ Task 5 failed: {e}")

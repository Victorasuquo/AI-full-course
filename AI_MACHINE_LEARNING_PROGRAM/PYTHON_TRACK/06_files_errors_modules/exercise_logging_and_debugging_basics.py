"""
===========================================================
✏️  EXERCISE 6.5: LOGGING & DEBUGGING BASICS
===========================================================
Week 6 | Practice | 5 Tasks
Ref: logging_and_debugging_basics.py
===========================================================
"""

import logging
import os
import tempfile

EXERCISE_DIR = tempfile.mkdtemp(prefix="ex6_logging_")

# ─────────────────────────────────────────────
# TASK 1 — Logger Factory
# ─────────────────────────────────────────────
# Write create_logger(name, level="DEBUG", log_file=None) that:
#   - Creates a logger with the given name
#   - Sets the given level (string: "DEBUG", "INFO", etc.)
#   - Adds a console handler with format: "NAME | LEVEL | message"
#   - If log_file given, adds file handler with timestamps
#   - Returns the configured logger
#   - Avoids duplicate handlers if called twice with same name
#
# Expected Output:
#   myapp | INFO     | Application started
#   myapp | WARNING  | Low memory
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    log_path = os.path.join(EXERCISE_DIR, "test.log")
    logger = create_logger("testapp", "DEBUG", log_path)
    
    assert isinstance(logger, logging.Logger)
    assert logger.level == logging.DEBUG
    
    logger.info("Test message")
    logger.debug("Debug message")
    
    # Check file was written
    with open(log_path, "r") as f:
        content = f.read()
    assert "Test message" in content
    
    # No duplicate handlers
    logger2 = create_logger("testapp", "DEBUG", log_path)
    assert len(logger2.handlers) == len(logger.handlers)
    
    # Cleanup handlers
    for h in logger.handlers[:]:
        h.close()
        logger.removeHandler(h)
    
    print("✅ Task 1 passed!")
except Exception as e:
    print(f"❌ Task 1 failed: {e}")


# ─────────────────────────────────────────────
# TASK 2 — Logged Function Decorator
# ─────────────────────────────────────────────
# Write a @logged decorator that:
#   - Logs function name and arguments at INFO level
#   - Logs return value at DEBUG level
#   - Logs exceptions at ERROR level (with traceback)
#   - Logs execution time at DEBUG level
#   - Uses a logger named "func_logger"
#
# Usage:
#   @logged
#   def add(a, b):
#       return a + b
#
# Expected Output:
#   INFO  | Calling add(2, 3)
#   DEBUG | add returned 5 (0.001s)
# ─────────────────────────────────────────────

import functools
import time

# YOUR CODE HERE


# ── Test ──
try:
    @logged
    def multiply(a, b):
        return a * b
    
    @logged
    def risky(x):
        if x < 0:
            raise ValueError("Negative!")
        return x * 2
    
    result = multiply(3, 4)
    assert result == 12
    
    try:
        risky(-1)
    except ValueError:
        pass  # Should have been logged
    
    print("✅ Task 2 passed!")
except Exception as e:
    print(f"❌ Task 2 failed: {e}")


# ─────────────────────────────────────────────
# TASK 3 — Assertion-Based Preconditions
# ─────────────────────────────────────────────
# Write a @preconditions decorator that validates
# function arguments using assertions:
#
#   @preconditions(
#       lambda a: a > 0,        # first arg must be positive
#       lambda b: b != 0,       # second arg must be non-zero
#   )
#   def divide(a, b):
#       return a / b
#
# If a precondition fails, raise PreconditionError with a
# descriptive message including the function name and failing arg.
#
# Expected Output:
#   divide(10, 3) → 3.33
#   divide(-1, 3) → PreconditionError: Precondition 1 failed for divide
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    @preconditions(
        lambda a: a >= 0,
        lambda b: b > 0,
    )
    def safe_divide(a, b):
        return a / b
    
    assert safe_divide(10, 3) == 10 / 3
    assert safe_divide(0, 5) == 0
    
    try:
        safe_divide(-1, 3)
        assert False
    except PreconditionError:
        pass
    
    try:
        safe_divide(10, 0)
        assert False
    except PreconditionError:
        pass
    
    print("✅ Task 3 passed!")
except Exception as e:
    print(f"❌ Task 3 failed: {e}")


# ─────────────────────────────────────────────
# TASK 4 — Log Analyzer
# ─────────────────────────────────────────────
# Write a LogAnalyzer class that reads a log file and provides:
#   - __init__(filepath)
#   - count_by_level(): dict of level → count
#   - errors(): list of ERROR and CRITICAL messages
#   - search(keyword): list of lines containing keyword
#   - time_range(): tuple of (earliest, latest) timestamps
#   - summary(): formatted string report
#
# Log format: "2024-01-15 10:30:00 | app | INFO | Message"
#
# Expected Output:
#   INFO: 5, WARNING: 2, ERROR: 1
#   Errors: ["Database connection failed"]
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    log_path = os.path.join(EXERCISE_DIR, "analysis.log")
    with open(log_path, "w") as f:
        f.write("2024-01-15 10:00:00 | app | INFO | Started\n")
        f.write("2024-01-15 10:01:00 | app | INFO | User login\n")
        f.write("2024-01-15 10:02:00 | app | WARNING | Slow query\n")
        f.write("2024-01-15 10:03:00 | app | ERROR | DB connection failed\n")
        f.write("2024-01-15 10:04:00 | app | INFO | Recovered\n")
    
    analyzer = LogAnalyzer(log_path)
    counts = analyzer.count_by_level()
    assert counts.get("INFO", 0) == 3
    assert counts.get("ERROR", 0) == 1
    assert len(analyzer.errors()) == 1
    assert len(analyzer.search("app")) >= 1
    
    print("✅ Task 4 passed!")
except Exception as e:
    print(f"❌ Task 4 failed: {e}")


# ─────────────────────────────────────────────
# TASK 5 — Debug Trace Context Manager
# ─────────────────────────────────────────────
# Write a debug_trace context manager that:
#   - Logs entry/exit of a code block
#   - Captures local variables at exit
#   - Measures execution time
#   - Logs any exceptions that occur
#   - Has a .variables property after use
#
# Usage:
#   with debug_trace("processing data") as dt:
#       x = 42
#       result = x * 2
#   print(dt.variables)  # {'x': 42, 'result': 84}
#   print(dt.elapsed)    # 0.001
#
# Expected Output:
#   🔍 ENTER: processing data
#   🔍 EXIT: processing data (0.002s)
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    with debug_trace("test block") as dt:
        x = 10
        y = 20
        result = x + y
    
    assert dt.elapsed >= 0
    assert dt.label == "test block"
    
    # Test with exception
    try:
        with debug_trace("failing block") as dt2:
            raise ValueError("Test error")
    except ValueError:
        pass
    
    assert dt2.error is not None
    
    print("✅ Task 5 passed!")
except Exception as e:
    print(f"❌ Task 5 failed: {e}")


# ── Cleanup ──
import shutil
shutil.rmtree(EXERCISE_DIR)
print(f"\n🧹 Cleaned up exercise directory")

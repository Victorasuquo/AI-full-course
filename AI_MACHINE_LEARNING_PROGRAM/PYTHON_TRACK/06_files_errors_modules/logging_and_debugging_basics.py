"""
===========================================================
📘 LESSON 6.5: LOGGING & DEBUGGING BASICS
===========================================================
Week 6 | Day 2 | Estimated Time: 40-50 minutes
Level: Intermediate
===========================================================

🎯 LEARNING OBJECTIVES:
    1. Use Python's logging module (not print!)
    2. Understand log levels (DEBUG → CRITICAL)
    3. Configure formatters, handlers, and filters
    4. Log to files and console simultaneously
    5. Use debugging techniques (assert, breakpoint, pdb)
    6. Write defensive code with assertions

📚 THEORY:
    LOG LEVELS (ascending severity):
    ─────────────────────────────────────────────
    DEBUG    (10)  → Detailed diagnostic info
    INFO     (20)  → General operational events
    WARNING  (30)  → Something unexpected but handled
    ERROR    (40)  → A significant problem
    CRITICAL (50)  → Program may not continue
    
    WHY NOT PRINT?
    ─────────────────────────────────────────────
    • Logging has levels → filter noise in production
    • Logging has timestamps, source, and formatting
    • Logging can write to files, email, or network
    • print() is for user output; logging is for developers
===========================================================
"""

import logging
import os
import tempfile

DEMO_DIR = tempfile.mkdtemp(prefix="lesson6_logging_")

# =========================================================
# 📝 EXAMPLE 1: Basic Logging
# =========================================================
print("=== Basic Logging ===")

# Create a logger for this module
logger = logging.getLogger("lesson6")
logger.setLevel(logging.DEBUG)

# Console handler with formatting
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)
console_format = logging.Formatter("%(levelname)-8s | %(message)s")
console_handler.setFormatter(console_format)
logger.addHandler(console_handler)

# Log at different levels
logger.debug("This is a DEBUG message (not shown — console is INFO+)")
logger.info("Application started")
logger.warning("Disk space is running low")
logger.error("Failed to connect to database")
logger.critical("System is shutting down!")

# =========================================================
# 📝 EXAMPLE 2: Logging to File
# =========================================================
print("\n=== File Logging ===")

log_file = os.path.join(DEMO_DIR, "app.log")

file_handler = logging.FileHandler(log_file)
file_handler.setLevel(logging.DEBUG)  # File gets ALL messages
file_format = logging.Formatter(
    "%(asctime)s | %(name)-10s | %(levelname)-8s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
file_handler.setFormatter(file_format)
logger.addHandler(file_handler)

# These go to both console AND file
logger.info("User logged in: alice")
logger.debug("Loading user preferences")  # Only in file
logger.warning("Invalid login attempt from 192.168.1.100")

# Read the log file
with open(log_file, "r") as f:
    print("Log file contents:")
    for line in f:
        print(f"  {line.rstrip()}")

# =========================================================
# 📝 EXAMPLE 3: Logging with Context
# =========================================================
print("\n=== Logging with Context ===")

def process_order(order_id, items, total):
    """Process an order with proper logging."""
    logger.info(f"Processing order #{order_id} ({len(items)} items, ${total:.2f})")
    
    for item in items:
        logger.debug(f"  Item: {item['name']} × {item['qty']} = ${item['price']:.2f}")
    
    if total > 1000:
        logger.warning(f"High-value order #{order_id}: ${total:.2f} — review required")
    
    if total <= 0:
        logger.error(f"Order #{order_id} has invalid total: ${total:.2f}")
        return False
    
    logger.info(f"Order #{order_id} processed successfully")
    return True

process_order(101, [
    {"name": "Widget", "qty": 5, "price": 49.95},
    {"name": "Gadget", "qty": 1, "price": 199.99},
], 449.74)

process_order(102, [
    {"name": "Premium Kit", "qty": 10, "price": 1500.00},
], 1500.00)

# =========================================================
# 📝 EXAMPLE 4: Logging Exceptions
# =========================================================
print("\n=== Logging Exceptions ===")

def divide(a, b):
    try:
        result = a / b
        logger.info(f"Division: {a}/{b} = {result}")
        return result
    except ZeroDivisionError:
        logger.exception(f"Division by zero: {a}/{b}")
        # logger.exception() auto-includes traceback!
        return None

divide(10, 3)
divide(10, 0)

# =========================================================
# 📝 EXAMPLE 5: Assertions for Debugging
# =========================================================
print("\n=== Assertions ===")

def calculate_average(grades):
    """Calculate average with defensive assertions."""
    assert isinstance(grades, list), f"Expected list, got {type(grades)}"
    assert len(grades) > 0, "Cannot average empty list"
    assert all(isinstance(g, (int, float)) for g in grades), "All grades must be numbers"
    assert all(0 <= g <= 100 for g in grades), "Grades must be 0-100"
    
    avg = sum(grades) / len(grades)
    
    # Post-condition assertion
    assert 0 <= avg <= 100, f"Average {avg} out of expected range"
    
    return avg

# Good input
print(f"Average: {calculate_average([85, 90, 78, 92])}")

# Bad inputs
for bad_input in [[], "not a list", [85, 90, -5], [85, 90, 150]]:
    try:
        calculate_average(bad_input)
    except AssertionError as e:
        print(f"  ❌ Assertion: {e}")

# =========================================================
# 📝 EXAMPLE 6: Practical Logger Setup Pattern
# =========================================================
print("\n=== Logger Setup Pattern ===")

def setup_logger(name, log_file=None, level=logging.DEBUG):
    """
    Reusable logger factory — use this pattern in real projects.
    
    Returns a configured logger with console output
    and optional file output.
    """
    new_logger = logging.getLogger(name)
    new_logger.setLevel(level)
    
    # Avoid duplicate handlers
    if new_logger.handlers:
        return new_logger
    
    # Console handler
    ch = logging.StreamHandler()
    ch.setLevel(logging.INFO)
    ch.setFormatter(logging.Formatter("%(name)s | %(levelname)-8s | %(message)s"))
    new_logger.addHandler(ch)
    
    # Optional file handler
    if log_file:
        fh = logging.FileHandler(log_file)
        fh.setLevel(logging.DEBUG)
        fh.setFormatter(logging.Formatter(
            "%(asctime)s | %(name)s | %(levelname)s | %(message)s"
        ))
        new_logger.addHandler(fh)
    
    return new_logger

# Usage
auth_logger = setup_logger("auth", os.path.join(DEMO_DIR, "auth.log"))
db_logger = setup_logger("database")

auth_logger.info("User login: alice")
auth_logger.warning("Failed login attempt: bob")
db_logger.info("Connected to PostgreSQL")
db_logger.error("Query timeout after 30s")

# Cleanup logging handlers
for handler in logger.handlers[:]:
    handler.close()
    logger.removeHandler(handler)
for handler in auth_logger.handlers[:]:
    handler.close()
    auth_logger.removeHandler(handler)

# Cleanup
import shutil
shutil.rmtree(DEMO_DIR)
print(f"\n🧹 Cleaned up demo directory")


# =========================================================
# ✏️  EXERCISE: exercise_logging_and_debugging_basics.py
# =========================================================

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. Use logging, not print(), for diagnostic output
2. Log levels: DEBUG < INFO < WARNING < ERROR < CRITICAL
3. logger.exception() captures the full traceback
4. Configure separate handlers for console and file
5. Use assertions for invariants during development
6. Create reusable logger setup functions for real projects
7. Include context (IDs, values) in log messages
"""

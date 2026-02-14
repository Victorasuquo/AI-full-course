"""
===========================================================
📘 LESSON 4.5: MODULES & IMPORTS
===========================================================
Week 4 | Day 3 | Estimated Time: 40-50 minutes
Level: Intermediate
===========================================================

🎯 LEARNING OBJECTIVES:
    1. Understand Python module system
    2. Master import styles (import, from, as)
    3. Create your own modules and packages
    4. Use __name__ == "__main__" guard
    5. Explore essential standard library modules

📚 THEORY:
    MODULE: A .py file containing Python code
    PACKAGE: A directory with __init__.py
    
    IMPORT STYLES:
    ─────────────────────────────────────────────
    import math              → math.sqrt(4)
    from math import sqrt    → sqrt(4)
    from math import *       → BAD (namespace pollution)
    import math as m         → m.sqrt(4)
    from math import sqrt as square_root → square_root(4)
===========================================================
"""

# =========================================================
# 📝 EXAMPLE 1: Import Styles
# =========================================================
print("=== Import Styles ===")

# Style 1: import module
import math
print(f"math.pi = {math.pi}")
print(f"math.sqrt(144) = {math.sqrt(144)}")

# Style 2: from module import names
from datetime import datetime, timedelta
now = datetime.now()
print(f"\nNow: {now.strftime('%Y-%m-%d %H:%M')}")
tomorrow = now + timedelta(days=1)
print(f"Tomorrow: {tomorrow.strftime('%Y-%m-%d')}")

# Style 3: import with alias
import json as j
data = j.dumps({"name": "Alice", "age": 25}, indent=2)
print(f"\nJSON:\n{data}")

# Style 4: from module import with alias
from collections import defaultdict as dd
counts = dd(int)
for char in "hello world":
    counts[char] += 1
print(f"\nChar counts: {dict(counts)}")

# =========================================================
# 📝 EXAMPLE 2: Exploring Module Contents
# =========================================================
print("\n=== Module Inspection ===")

# dir() — list all names in a module
print(f"math attributes (first 10): {dir(math)[:10]}")

# help() — get documentation (truncated for demo)
print(f"\nmath.factorial doc: {math.factorial.__doc__}")

# __name__ — module's name
print(f"math.__name__: {math.__name__}")
print(f"This file's __name__: {__name__}")

# __file__ — module's file path
print(f"math location: {math.__file__}")

# =========================================================
# 📝 EXAMPLE 3: Essential Standard Library
# =========================================================
print("\n=== Standard Library Highlights ===")

# --- os & pathlib: File system operations ---
import os
from pathlib import Path

print(f"Current dir: {os.getcwd()}")
print(f"Home dir: {Path.home()}")

# --- sys: System information ---
import sys
print(f"\nPython version: {sys.version_info.major}.{sys.version_info.minor}")
print(f"Platform: {sys.platform}")

# --- random: Random numbers ---
import random
random.seed(42)
print(f"\nRandom int 1-100: {random.randint(1, 100)}")
print(f"Random choice: {random.choice(['apple', 'banana', 'cherry'])}")
print(f"Shuffled: {random.sample(range(1, 11), 5)}")

# --- string: String constants ---
import string
print(f"\nASCII letters: {string.ascii_letters[:10]}...")
print(f"Digits: {string.digits}")
print(f"Punctuation: {string.punctuation}")

# --- re: Regular expressions ---
import re
text = "Call me at 555-1234 or 555-5678"
phones = re.findall(r'\d{3}-\d{4}', text)
print(f"\nPhone numbers found: {phones}")

# --- copy: Deep vs shallow copy ---
import copy
original = [[1, 2], [3, 4]]
shallow = copy.copy(original)
deep = copy.deepcopy(original)
original[0][0] = 999
print(f"\nOriginal: {original}")
print(f"Shallow:  {shallow}")  # Affected!
print(f"Deep:     {deep}")     # Not affected!

# =========================================================
# 📝 EXAMPLE 4: __name__ == "__main__"
# =========================================================
print("\n=== __name__ Guard ===")

def greet(name):
    """A reusable greeting function."""
    return f"Hello, {name}!"

def main():
    """Main entry point — only runs when executed directly."""
    print(greet("World"))
    print("This runs when the script is executed directly.")
    print("It won't run when this file is imported as a module.")

# This is the standard guard pattern
if __name__ == "__main__":
    # This block only runs when this file is executed directly
    # Not when imported by another module
    print("Running as main script")
    print(f"__name__ = {__name__}")

# =========================================================
# 📝 EXAMPLE 5: Creating Your Own Module
# =========================================================
print("\n=== Custom Module Structure ===")

# Imagine this as a separate file: myutils.py
# ─────────────────────────────────────────
# """Utility functions for data processing."""
#
# __version__ = "1.0.0"
# __author__ = "Your Name"
#
# def clean_string(s):
#     return s.strip().lower()
#
# def is_valid_email(email):
#     return "@" in email and "." in email.split("@")[-1]
#
# def calculate_stats(numbers):
#     return {
#         "count": len(numbers),
#         "mean": sum(numbers) / len(numbers),
#         "min": min(numbers),
#         "max": max(numbers),
#     }
#
# if __name__ == "__main__":
#     # Test the module
#     print(clean_string("  Hello World  "))
#     print(is_valid_email("test@example.com"))
#     print(calculate_stats([1, 2, 3, 4, 5]))

# Package structure example:
print("""
Package Structure:
  mypackage/
  ├── __init__.py      # Makes it a package
  ├── utils.py         # Utility functions
  ├── models.py        # Data models
  ├── config.py        # Configuration
  └── sub_package/
      ├── __init__.py
      └── helpers.py

Usage:
  from mypackage import utils
  from mypackage.models import User
  from mypackage.sub_package.helpers import format_date
""")

# =========================================================
# 📝 EXAMPLE 6: Useful Module Patterns
# =========================================================
print("=== Useful Patterns ===")

# 1. Conditional imports (handle missing packages)
try:
    import numpy as np
    HAS_NUMPY = True
except ImportError:
    HAS_NUMPY = False
    print("NumPy not available — using fallback")

# 2. Lazy imports (import only when needed)
def process_csv(filename):
    """Process CSV — imports csv module only when called."""
    import csv  # Lazy import
    print(f"Would process {filename} with csv module")

# 3. Module-level constants
PI = 3.14159265358979
GRAVITY = 9.81
MAX_RETRIES = 3
DEFAULT_TIMEOUT = 30

# 4. datetime utilities
from datetime import datetime, date

def days_until(target_date_str):
    """Calculate days until a target date."""
    target = datetime.strptime(target_date_str, "%Y-%m-%d").date()
    delta = target - date.today()
    return delta.days

print(f"Days until 2025-12-31: {days_until('2025-12-31')}")

# 5. Platform-specific code
if sys.platform == "darwin":
    print("Running on macOS 🍎")
elif sys.platform == "win32":
    print("Running on Windows 🪟")
else:
    print(f"Running on {sys.platform}")


# =========================================================
# ✏️  EXERCISE: exercise_modules_and_imports_basics.py
# =========================================================

# =========================================================
# 📋 ASSIGNMENT:
# =========================================================
"""
BUILD: Python Utility Library Module

Create a module (utility_lib.py) with:
  - String utilities (clean, validate, format)
  - Math utilities (stats, conversions)
  - Date utilities (formatting, difference)
  - A __main__ block with full test suite
  - Proper docstrings and __version__
"""

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. import math vs from math import sqrt — use what's clearest
2. Avoid 'from module import *' (namespace pollution)
3. Use __name__ == '__main__' for script entry points
4. Standard library is vast: os, sys, math, json, re, datetime
5. Packages are directories with __init__.py
6. Use try/except ImportError for optional dependencies
7. Lazy imports improve startup time
"""

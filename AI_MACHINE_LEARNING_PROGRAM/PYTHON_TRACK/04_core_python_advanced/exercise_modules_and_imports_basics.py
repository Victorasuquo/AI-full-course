"""
===========================================================
✏️  EXERCISE 4.5: MODULES & IMPORTS
===========================================================
Complete each task. Run the file to test your solutions.
===========================================================
"""

# =========================================================
# TASK 1: Standard Library Exploration
# =========================================================
"""
Use these standard library modules to solve problems:

a) Use `random` to generate a secure 16-char password
   with uppercase, lowercase, digits, and special chars
b) Use `datetime` to calculate days between two dates
c) Use `re` (regex) to extract all email addresses from text
d) Use `math` to check if a number is a perfect square
"""
import random
import string
import datetime
import re
import math

print("=== Task 1: Standard Library ===")

def generate_password(length=16):
    """Generate a secure password with mixed characters."""
    # YOUR CODE
    pass

def days_between(date_str1, date_str2, fmt="%Y-%m-%d"):
    """Calculate absolute days between two date strings."""
    # YOUR CODE
    pass

def extract_emails(text):
    """Extract all email addresses from text using regex."""
    # YOUR CODE
    pass

def is_perfect_square(n):
    """Check if n is a perfect square."""
    # YOUR CODE
    pass

# Test
pwd = generate_password()
print(f"  Password: {pwd} (len={len(pwd) if pwd else 0})")

days = days_between("2024-01-01", "2024-12-31")
print(f"  Days in 2024: {days}")

emails_text = "Contact alice@gmail.com or bob.smith@company.co.uk for info"
found = extract_emails(emails_text)
print(f"  Emails found: {found}")

for n in [16, 17, 144, 145]:
    r = is_perfect_square(n)
    print(f"  is_perfect_square({n}) = {r}")


# =========================================================
# TASK 2: os and pathlib
# =========================================================
"""
Using os and pathlib:

a) List all .py files in the current directory
b) Get file sizes in human-readable format
c) Create a function that finds files by extension recursively
"""
import os
from pathlib import Path

print("\n=== Task 2: os & pathlib ===")

def list_py_files(directory="."):
    """List all .py files in directory."""
    # YOUR CODE
    pass

def human_readable_size(size_bytes):
    """Convert bytes to human readable (KB, MB, GB)."""
    # YOUR CODE
    pass

def find_files(directory, extension):
    """Recursively find all files with given extension."""
    # YOUR CODE
    pass

# Test
py_files = list_py_files(".")
print(f"  .py files here: {len(py_files or [])} found")

for size in [500, 1536, 1048576, 2147483648]:
    hr = human_readable_size(size)
    print(f"  {size} bytes = {hr}")


# =========================================================
# TASK 3: JSON Data Processing
# =========================================================
"""
a) Convert a Python dict to formatted JSON string
b) Parse JSON string back to Python dict
c) Create a function that reads/writes JSON "database"
   (simulate with string for this exercise)
"""
import json

print("\n=== Task 3: JSON ===")

def dict_to_json(data, indent=2):
    """Convert dict to formatted JSON string."""
    # YOUR CODE
    pass

def json_to_dict(json_str):
    """Parse JSON string to dict, handle errors."""
    # YOUR CODE
    pass

def json_database():
    """Simulate a JSON database with CRUD operations."""
    db = {"users": []}
    
    def add_user(name, age, email):
        # YOUR CODE
        pass
    
    def find_user(name):
        # YOUR CODE
        pass
    
    def get_all():
        return json.dumps(db, indent=2)
    
    return add_user, find_user, get_all

# Test
sample = {"name": "Alice", "scores": [95, 88, 92], "active": True}
json_str = dict_to_json(sample)
print(f"  To JSON:\n{json_str}")

parsed = json_to_dict('{"x": 1, "y": [2, 3]}')
print(f"  Parsed: {parsed}")

bad = json_to_dict('{invalid json}')
print(f"  Bad JSON: {bad}")

add_user, find_user, get_all = json_database()
add_user("Alice", 25, "alice@mail.com")
add_user("Bob", 30, "bob@mail.com")
print(f"\n  Database:\n{get_all()}")


# =========================================================
# TASK 4: collections Module
# =========================================================
"""
Use collections to solve:

a) Use namedtuple to create a Point and calculate distance
b) Use deque to implement a fixed-size history buffer
c) Use ChainMap to merge settings (defaults + user + env)
"""
from collections import namedtuple, deque, ChainMap

print("\n=== Task 4: collections ===")

# a) namedtuple
Point = namedtuple("Point", ["x", "y"])

def distance(p1, p2):
    """Calculate distance between two Points."""
    # YOUR CODE
    pass

p1, p2 = Point(0, 0), Point(3, 4)
d = distance(p1, p2)
print(f"  Distance {p1} to {p2}: {d}")

# b) History buffer
def make_history(max_size=5):
    """Create a fixed-size history buffer."""
    # YOUR CODE — use deque(maxlen=max_size)
    pass

history = make_history(3)
if history:
    add, get_history = history
    for cmd in ["ls", "cd", "pwd", "cat", "grep"]:
        add(cmd)
    print(f"  History (max 3): {get_history()}")

# c) ChainMap settings
defaults = {"theme": "dark", "font_size": 14, "lang": "en", "debug": False}
user_prefs = {"theme": "light", "font_size": 16}
env_settings = {"debug": True}

# YOUR CODE: merge with ChainMap so env > user > defaults
settings = None
if settings:
    print(f"  theme: {settings['theme']}")      # light (user)
    print(f"  debug: {settings['debug']}")       # True (env)
    print(f"  lang: {settings['lang']}")         # en (default)


# =========================================================
# TASK 5: Build a Mini Module
# =========================================================
"""
Create a 'statistics' module as a class with static methods:
  - mean(data)
  - median(data)
  - mode(data)
  - std_dev(data) — standard deviation
  - describe(data) — return dict with all stats

(Using a class as a namespace since we can't create a file here)
"""

print("\n=== Task 5: Mini Stats Module ===")

class Stats:
    """A mini statistics module."""
    
    @staticmethod
    def mean(data):
        # YOUR CODE
        pass
    
    @staticmethod
    def median(data):
        # YOUR CODE
        pass
    
    @staticmethod
    def mode(data):
        # YOUR CODE
        pass
    
    @staticmethod
    def std_dev(data):
        # YOUR CODE
        pass
    
    @staticmethod
    def describe(data):
        # YOUR CODE — return dict with all stats
        pass

# Test
test_data = [4, 8, 6, 5, 3, 8, 9, 2, 8, 1]
print(f"  Data: {test_data}")
print(f"  Mean: {Stats.mean(test_data)}")
print(f"  Median: {Stats.median(test_data)}")
print(f"  Mode: {Stats.mode(test_data)}")
print(f"  Std Dev: {Stats.std_dev(test_data)}")
print(f"  Describe: {Stats.describe(test_data)}")


# =========================================================
# 🧪 TEST YOURSELF — Run this file!
# =========================================================
print("\n" + "=" * 50)
print("Review the output above to check your work!")
print("=" * 50)

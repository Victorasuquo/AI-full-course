"""
===========================================================
✏️  EXERCISE 2.1: STRINGS BASICS
===========================================================
Week 2 | Lesson: strings_basics.py
Difficulty: ⭐⭐ (Beginner+)
Estimated Time: 25-35 minutes
===========================================================

📋 INSTRUCTIONS:
    Complete each task using string indexing, slicing,
    f-strings, and basic string operations.
===========================================================
"""

# ─────────────────────────────────────────────────────────
# TASK 1: Extract Initials
# ─────────────────────────────────────────────────────────
# INPUT: "John Paul Doe"
# EXPECTED OUTPUT: "JPD"
# Hint: Split the name, take the first letter of each part
print("--- Task 1: Extract Initials ---")

full_name = "John Paul Doe"
# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# TASK 2: Reverse a String and Check for Palindrome
# ─────────────────────────────────────────────────────────
# Test these words: "racecar", "hello", "madam", "python"
# EXPECTED OUTPUT:
#   "racecar" reversed = "racecar" → Palindrome!
#   "hello" reversed = "olleh" → Not a palindrome
#   "madam" reversed = "madam" → Palindrome!
print("\n--- Task 2: Palindrome Check ---")

words = ["racecar", "hello", "madam", "python"]
# YOUR CODE HERE (use slicing to reverse)


# ─────────────────────────────────────────────────────────
# TASK 3: Extract Domain from Email
# ─────────────────────────────────────────────────────────
# INPUT: "student@university.edu"
# EXPECTED OUTPUT: "university.edu"
# Try with multiple emails
print("\n--- Task 3: Email Domain ---")

emails = ["student@university.edu", "admin@google.com", "user@mail.co.uk"]
# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# TASK 4: String Formatting Challenge
# ─────────────────────────────────────────────────────────
# Format these values using f-strings:
#   price = 1234567.891  → "$1,234,567.89"
#   ratio = 0.856        → "85.6%"
#   big = 602200000000000000000000 → "6.02e+23"
#   name = "Alice"       → "|    Alice     |" (centered, width 15)
print("\n--- Task 4: F-String Formatting ---")

price = 1234567.891
ratio = 0.856
big = 602200000000000000000000
name = "Alice"
# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# TASK 5: Build a Username Generator
# ─────────────────────────────────────────────────────────
# Rules: first initial + last name + birth year, all lowercase
# INPUT: "John Doe", 2000  → "jdoe2000"
# INPUT: "Ada Lovelace", 1815 → "alovelace1815"
# INPUT: "Madonna", 1958 → "madonna1958" (single name)
print("\n--- Task 5: Username Generator ---")

test_cases = [
    ("John Doe", 2000),
    ("Ada Lovelace", 1815),
    ("Madonna", 1958),
    ("John Paul Doe", 1998),
]
# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# TASK 6: String Slicing Challenges
# ─────────────────────────────────────────────────────────
# Given: text = "Python Programming Language"
# Extract using ONLY slicing (no split!):
#   a) "Python"
#   b) "Language"
#   c) "Programming"
#   d) "egaugnaL gnimmargorP nohtyP" (fully reversed)
#   e) "Pto rgamn agae" (every other character)
print("\n--- Task 6: Slicing Challenges ---")

text = "Python Programming Language"
# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# 🧪 TEST YOURSELF:
# ─────────────────────────────────────────────────────────
"""
Run: python exercise_strings_basics.py

Additional test cases:
  - Task 1: Try "Mary Jane Watson-Parker"
  - Task 2: Try "A man a plan a canal Panama" (ignore spaces)
  - Task 3: Try an email with subdomains
  - Task 5: Try names with hyphens or apostrophes
"""

# ─────────────────────────────────────────────────────────
# 📤 SUBMISSION:
# ─────────────────────────────────────────────────────────
"""
1. Save as: exercise_strings_basics_YOURNAME.py
2. Verify all 6 tasks produce correct output
3. Push to GitHub and submit
"""

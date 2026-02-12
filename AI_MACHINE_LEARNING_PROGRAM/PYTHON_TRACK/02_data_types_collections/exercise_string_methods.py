"""
===========================================================
✏️  EXERCISE 2.2: STRING METHODS
===========================================================
Week 2 | Lesson: string_methods.py
Difficulty: ⭐⭐ (Beginner+)
Estimated Time: 30-40 minutes
===========================================================
"""

# ─────────────────────────────────────────────────────────
# TASK 1: Text Normalizer
# ─────────────────────────────────────────────────────────
# Clean this messy data. For each string:
#   - Remove leading/trailing whitespace
#   - Convert to title case
#   - Replace multiple spaces with single space
# EXPECTED OUTPUT: "John Paul Doe" (clean)
print("--- Task 1: Text Normalizer ---")

messy_names = [
    "  john   paul   DOE  ",
    "ALICE    SMITH",
    "  bob  ",
    "  MARY   jane   WATSON  ",
]
# YOUR CODE HERE — clean each name and print


# ─────────────────────────────────────────────────────────
# TASK 2: Email Validator
# ─────────────────────────────────────────────────────────
# Check each email for these rules:
#   - Contains exactly one '@'
#   - Has text before and after '@'
#   - Domain contains a '.'
#   - No spaces anywhere
# Print VALID or INVALID with reason
print("\n--- Task 2: Email Validator ---")

emails = [
    "alice@example.com",
    "invalid-email",
    "user@",
    "@domain.com",
    "user @example.com",
    "bob@mail.co.uk",
    "user@@domain.com",
]
# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# TASK 3: Word Censor
# ─────────────────────────────────────────────────────────
# Replace specified words with asterisks (same length)
# INPUT: "I hate this stupid boring thing"
# BAD WORDS: ["hate", "stupid", "boring"]
# EXPECTED: "I **** this ****** ****** thing"
print("\n--- Task 3: Word Censor ---")

text = "I hate this stupid boring thing and I hate waiting"
bad_words = ["hate", "stupid", "boring"]
# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# TASK 4: CSV Line Parser
# ─────────────────────────────────────────────────────────
# Parse this CSV data and display as a formatted table
# Handle: strip whitespace, handle missing fields
print("\n--- Task 4: CSV Parser ---")

csv_data = """Name, Age, City, Grade
Alice Smith, 20, New York, A
Bob Jones, 22, Los Angeles, B+
Charlie Brown, , Chicago, A-
Diana Prince, 21, , B"""

# YOUR CODE HERE — split lines, split fields, format table


# ─────────────────────────────────────────────────────────
# TASK 5: Password Strength Checker
# ─────────────────────────────────────────────────────────
# Check password against these rules using string methods:
#   - At least 8 characters long
#   - Contains at least one uppercase (use any() + isupper())
#   - Contains at least one lowercase
#   - Contains at least one digit
#   - Contains at least one special char (!@#$%^&*)
# Print strength: WEAK (0-2 rules), MEDIUM (3-4), STRONG (all 5)
print("\n--- Task 5: Password Strength ---")

passwords = ["hello", "Hello123", "P@ssw0rd!", "12345678", "Ab1!"]
# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# TASK 6: Name Formatter
# ─────────────────────────────────────────────────────────
# Convert between name formats:
#   "firstName lastName" → "LASTNAME, FirstName"
#   "john doe" → "DOE, John"
#   "ALICE BOB SMITH" → "SMITH, Alice Bob"
print("\n--- Task 6: Name Formatter ---")

names = ["john doe", "ALICE BOB SMITH", "Charlie Brown"]
# YOUR CODE HERE — convert each to "LASTNAME, FirstName MiddleName"


# ─────────────────────────────────────────────────────────
# 🧪 TEST YOURSELF:
# ─────────────────────────────────────────────────────────
"""
Verify all 6 tasks produce correct output.
Try edge cases: empty strings, single words, special characters.
"""

# ─────────────────────────────────────────────────────────
# 📤 SUBMISSION:
# ─────────────────────────────────────────────────────────
"""
Save as: exercise_string_methods_YOURNAME.py
Push to GitHub and submit
"""

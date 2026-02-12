"""
===========================================================
📘 LESSON 2.1: STRINGS BASICS
===========================================================
Week 2 | Day 1 | Estimated Time: 50-60 minutes
Level: Beginner
===========================================================

🎯 LEARNING OBJECTIVES:
    1. Understand strings as sequences of characters
    2. Master string indexing and slicing
    3. Use f-strings for powerful formatting
    4. Work with string length, membership, and iteration
    5. Understand immutability of strings

📚 THEORY:
    WHAT IS A STRING?
    ─────────────────────────────────────────────
    A string is an ordered, immutable sequence of characters.
    
    - Ordered: Characters have positions (indices)
    - Immutable: Once created, characters cannot be changed
    - Sequence: Supports indexing, slicing, iteration

    CREATING STRINGS:
    ─────────────────────────────────────────────
    single = 'Hello'             # Single quotes
    double = "Hello"             # Double quotes (same thing)
    triple = '''Multi-line       # Triple quotes for
    string here'''               # multi-line strings
    raw    = r"C:\new\folder"    # Raw string (no escapes)
    
    INDEXING:
    ─────────────────────────────────────────────
    Positive:  0  1  2  3  4
    String:   "H  e  l  l  o"
    Negative: -5 -4 -3 -2 -1

    SLICING: string[start:stop:step]
    ─────────────────────────────────────────────
    - start: Beginning index (inclusive, default 0)
    - stop:  Ending index (EXCLUSIVE)
    - step:  How many to skip (default 1)
===========================================================
"""

# =========================================================
# 📝 EXAMPLE 1: Creating and Accessing Strings
# =========================================================
print("=== String Basics ===")

greeting = "Hello, Python Learner!"
print(f"String: '{greeting}'")
print(f"Length: {len(greeting)} characters")
print(f"Type: {type(greeting).__name__}")

# Indexing — access individual characters
print(f"\nFirst character:  greeting[0]  = '{greeting[0]}'")
print(f"Fifth character:  greeting[4]  = '{greeting[4]}'")
print(f"Last character:   greeting[-1] = '{greeting[-1]}'")
print(f"Second to last:   greeting[-2] = '{greeting[-2]}'")

# =========================================================
# 📝 EXAMPLE 2: String Slicing
# =========================================================
print("\n=== String Slicing ===")

text = "ABCDEFGHIJ"
print(f"String: '{text}'")
print(f"Indices: 0123456789")

# Basic slicing [start:stop]
print(f"\ntext[0:5]  = '{text[0:5]}'")    # 'ABCDE'
print(f"text[2:7]  = '{text[2:7]}'")      # 'CDEFG'
print(f"text[5:]   = '{text[5:]}'")        # 'FGHIJ' (to end)
print(f"text[:5]   = '{text[:5]}'")        # 'ABCDE' (from start)
print(f"text[:]    = '{text[:]}'")          # 'ABCDEFGHIJ' (full copy)

# Slicing with step [start:stop:step]
print(f"\ntext[::2]  = '{text[::2]}'")     # 'ACEGI' (every 2nd)
print(f"text[::3]  = '{text[::3]}'")       # 'ADGJ'  (every 3rd)
print(f"text[1::2] = '{text[1::2]}'")      # 'BDFHJ' (odd indices)

# Negative step — reverses direction
print(f"\ntext[::-1] = '{text[::-1]}'")     # 'JIHGFEDCBA' (reversed!)
print(f"text[::-2] = '{text[::-2]}'")       # 'JHFDB'

# Negative indices in slices
print(f"\ntext[-5:]   = '{text[-5:]}'")     # 'FGHIJ' (last 5)
print(f"text[-5:-2] = '{text[-5:-2]}'")     # 'FGH'
print(f"text[:-3]   = '{text[:-3]}'")       # 'ABCDEFG'

# =========================================================
# 📝 EXAMPLE 3: String Immutability
# =========================================================
print("\n=== Immutability ===")

name = "Python"
# name[0] = "J"  # ❌ TypeError: strings are IMMUTABLE!

# Instead, create a NEW string:
new_name = "J" + name[1:]  # "Jython"
print(f"Original: '{name}' → Modified: '{new_name}'")

# Another way — using replace:
fixed = name.replace("P", "J")
print(f"Replaced: '{fixed}'")

# =========================================================
# 📝 EXAMPLE 4: F-Strings (Formatted String Literals)
# =========================================================
print("\n=== F-Strings (Python 3.6+) ===")

first_name = "Ada"
last_name = "Lovelace"
age = 36
gpa = 3.95

# Basic f-string
print(f"Name: {first_name} {last_name}")
print(f"Age: {age}, GPA: {gpa}")

# Expressions inside f-strings
print(f"In 5 years: {age + 5}")
print(f"Full name uppercase: {first_name.upper()} {last_name.upper()}")
print(f"Name length: {len(first_name) + len(last_name)} characters")

# Formatting numbers in f-strings
price = 1234567.891
print(f"\nPrice: ${price:,.2f}")          # $1,234,567.89
print(f"Percentage: {0.856:.1%}")          # 85.6%
print(f"Scientific: {price:.2e}")          # 1.23e+06
print(f"Padded: {42:05d}")                 # 00042
print(f"Binary: {255:08b}")               # 11111111

# Alignment in f-strings
print(f"\n{'Left':<15}|")                  # 'Left           |'
print(f"{'Center':^15}|")                  # '    Center     |'
print(f"{'Right':>15}|")                   # '          Right|'

# F-string with dictionary
student = {"name": "Alice", "grade": "A+"}
print(f"\n{student['name']} got {student['grade']}")

# Multi-line f-strings
report = (
    f"Student Report\n"
    f"{'='*30}\n"
    f"Name: {first_name} {last_name}\n"
    f"Age:  {age}\n"
    f"GPA:  {gpa:.1f}\n"
    f"{'='*30}"
)
print(f"\n{report}")

# =========================================================
# 📝 EXAMPLE 5: String Membership and Iteration
# =========================================================
print("\n=== Membership & Iteration ===")

sentence = "Python is awesome for AI and ML"

# 'in' operator — check if substring exists
print(f"'Python' in sentence: {'Python' in sentence}")     # True
print(f"'Java' in sentence:   {'Java' in sentence}")       # False
print(f"'AI' in sentence:     {'AI' in sentence}")         # True
print(f"'python' in sentence: {'python' in sentence}")     # False (case-sensitive!)

# Iterate over characters
print("\nCharacters in 'Hello':")
for char in "Hello":
    print(f"  '{char}' → ASCII: {ord(char)}")

# Count characters
text = "mississippi"
print(f"\n'{text}' has {text.count('s')} s's")
print(f"'{text}' has {text.count('ss')} 'ss' occurrences")
print(f"'{text}' has {len(text)} total characters")

# =========================================================
# 📝 EXAMPLE 6: String Concatenation and Repetition
# =========================================================
print("\n=== Concatenation & Repetition ===")

# Concatenation with +
greeting = "Hello" + " " + "World"
print(greeting)

# Repetition with *
line = "─" * 40
print(line)
print("HA" * 5)       # HAHAHAHAHA
print(f"{'='*10} HEADER {'='*10}")

# Join (better than + for multiple strings)
words = ["Python", "is", "powerful"]
sentence = " ".join(words)
print(f"Joined: '{sentence}'")

# =========================================================
# 📝 EXAMPLE 7: Useful String Operations
# =========================================================
print("\n=== Useful Operations ===")

email = "  User.Name@Example.COM  "
print(f"Original:  '{email}'")
print(f"Stripped:  '{email.strip()}'")
print(f"Lower:    '{email.strip().lower()}'")
print(f"Find '@': position {email.find('@')}")
print(f"Starts with space: {email.startswith(' ')}")

# String to list and back
csv_data = "Alice,25,3.9,CS"
fields = csv_data.split(",")
print(f"\nCSV Split: {fields}")
print(f"Name: {fields[0]}, Age: {fields[1]}")

# Back to string
rejoined = " | ".join(fields)
print(f"Rejoined: '{rejoined}'")


# =========================================================
# ✏️  EXERCISE (Complete in exercise_strings_basics.py):
# =========================================================
"""
1. Extract initials from "John Paul Doe" → "JPD"
2. Reverse a string and check if it's a palindrome
3. Extract domain from email: "user@example.com" → "example.com"
4. Format a price with currency symbol and commas
"""

# =========================================================
# 📋 ASSIGNMENT:
# =========================================================
"""
BUILD: Username Generator

Create a function that generates usernames from full names:
  Input:  "John Michael Doe", birth_year=1998
  Output: "jdoe1998"

Rules:
  - First letter of first name (lowercase)
  - Full last name (lowercase)
  - Last 4 digits of birth year
  - Handle names with 1, 2, or 3+ parts
  - Handle special characters (strip them)

Test cases:
  "John Doe", 2000        → "jdoe2000"
  "Ada Lovelace", 1815    → "alovelace1815"
  "John Paul Doe", 1998   → "jdoe1998"
  "Madonna", 1958         → "madonna1958"
  "O'Brien Smith", 1990   → "osmith1990"
"""

# =========================================================
# ✅ CHECKLIST:
# =========================================================
"""
□ Can index strings with positive and negative indices
□ Can slice strings with start:stop:step
□ Understands string immutability
□ Uses f-strings for formatted output
□ Can check membership with 'in'
□ Can split and join strings
□ Uses proper string methods (strip, lower, upper, etc.)
"""

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. Strings are ordered, immutable sequences of characters
2. Indexing: s[0] (first), s[-1] (last)
3. Slicing: s[start:stop:step], s[::-1] reverses
4. F-strings: f"Name: {variable}" — most powerful formatting
5. Strings are IMMUTABLE — operations return NEW strings
6. 'in' checks membership: 'py' in 'python' → True
7. split() breaks strings, join() combines them
"""

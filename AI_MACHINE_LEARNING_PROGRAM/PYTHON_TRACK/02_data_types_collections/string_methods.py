"""
===========================================================
📘 LESSON 2.2: STRING METHODS
===========================================================
Week 2 | Day 1 | Estimated Time: 50-60 minutes
Level: Beginner
===========================================================

🎯 LEARNING OBJECTIVES:
    1. Master 20+ essential string methods
    2. Transform, search, validate, and format strings
    3. Chain methods for complex text processing
    4. Build real-world text processing pipelines

📚 THEORY:
    String methods are built-in functions called ON a string
    using dot notation: "hello".upper() → "HELLO"
    
    They NEVER modify the original (strings are immutable).
    They always RETURN a new string.
    
    CATEGORIES:
    ─────────────────────────────────────────────
    CASE:     upper, lower, title, capitalize, swapcase
    SEARCH:   find, index, rfind, count, startswith, endswith
    MODIFY:   replace, strip, lstrip, rstrip, center, ljust, rjust
    SPLIT:    split, rsplit, splitlines, partition, join
    VALIDATE: isdigit, isalpha, isalnum, isspace, isupper, islower
    FORMAT:   zfill, expandtabs, encode
===========================================================
"""

# =========================================================
# 📝 EXAMPLE 1: Case Methods
# =========================================================
print("=== Case Methods ===")

text = "hello, WORLD! python Programming"
print(f"Original:    '{text}'")
print(f".upper():    '{text.upper()}'")       # HELLO, WORLD! PYTHON PROGRAMMING
print(f".lower():    '{text.lower()}'")       # hello, world! python programming
print(f".title():    '{text.title()}'")       # Hello, World! Python Programming
print(f".capitalize():'{text.capitalize()}'") # Hello, world! python programming
print(f".swapcase(): '{text.swapcase()}'")    # HELLO, world! PYTHON pROGRAMMING

# Real-world: Normalize user input for comparison
user_input = "  YES  "
if user_input.strip().lower() == "yes":
    print("User said yes!")

# =========================================================
# 📝 EXAMPLE 2: Search Methods
# =========================================================
print("\n=== Search Methods ===")

sentence = "Python is great and Python is powerful"

# find() — returns index of first occurrence, -1 if not found
print(f"find('Python'):  {sentence.find('Python')}")     # 0
print(f"find('great'):   {sentence.find('great')}")      # 10
print(f"find('Java'):    {sentence.find('Java')}")       # -1
print(f"find('Python',5):{sentence.find('Python', 5)}")  # 23 (start search from index 5)

# rfind() — search from the right
print(f"rfind('Python'): {sentence.rfind('Python')}")    # 23

# index() — like find() but raises ValueError if not found
# sentence.index('Java')  # ❌ ValueError!

# count() — how many occurrences
print(f"count('Python'): {sentence.count('Python')}")    # 2
print(f"count('is'):     {sentence.count('is')}")        # 2

# startswith() / endswith()
filename = "report_2026.csv"
print(f"\n'{filename}' starts with 'report': {filename.startswith('report')}")
print(f"'{filename}' ends with '.csv':      {filename.endswith('.csv')}")
print(f"'{filename}' ends with '.pdf':      {filename.endswith('.pdf')}")

# Check multiple extensions
print(f"Ends with .csv or .xlsx: {filename.endswith(('.csv', '.xlsx'))}")

# =========================================================
# 📝 EXAMPLE 3: Modification Methods
# =========================================================
print("\n=== Modification Methods ===")

# replace(old, new, count)
text = "I love Java. Java is great. Java forever."
print(f"Original: '{text}'")
print(f"Replace all: '{text.replace('Java', 'Python')}'")
print(f"Replace 2:   '{text.replace('Java', 'Python', 2)}'")

# strip(), lstrip(), rstrip() — remove whitespace or characters
messy = "   ***Hello World***   "
print(f"\nOriginal:  '{messy}'")
print(f"strip():   '{messy.strip()}'")         # Remove spaces
print(f"strip('* '):{messy.strip('* ')}'")     # Remove spaces AND asterisks
print(f"lstrip():  '{messy.lstrip()}'")        # Left only
print(f"rstrip():  '{messy.rstrip()}'")        # Right only

# center(), ljust(), rjust() — alignment
word = "Python"
print(f"\ncenter(20,'─'): '{word.center(20, '─')}'")    # ───────Python───────
print(f"ljust(20,'─'):  '{word.ljust(20, '─')}'")       # Python──────────────
print(f"rjust(20,'─'):  '{word.rjust(20, '─')}'")       # ──────────────Python

# zfill() — pad with zeros
print(f"'42'.zfill(5):  '{'42'.zfill(5)}'")             # 00042
print(f"'-42'.zfill(5): '{'-42'.zfill(5)}'")             # -0042

# =========================================================
# 📝 EXAMPLE 4: Split and Join
# =========================================================
print("\n=== Split & Join ===")

# split(separator, maxsplit)
csv_line = "Alice,25,CS,3.9"
fields = csv_line.split(",")
print(f"Split CSV: {fields}")    # ['Alice', '25', 'CS', '3.9']

# Split with limit
parts = csv_line.split(",", 2)
print(f"Split max 2: {parts}")  # ['Alice', '25', 'CS,3.9']

# Split on whitespace (default)
text = "  Python   is   awesome  "
words = text.split()           # Splits on ANY whitespace, strips extras
print(f"Split whitespace: {words}")  # ['Python', 'is', 'awesome']

# splitlines() — split on line breaks
multiline = "Line 1\nLine 2\nLine 3"
lines = multiline.splitlines()
print(f"Split lines: {lines}")  # ['Line 1', 'Line 2', 'Line 3']

# partition() — split into 3 parts (before, separator, after)
email = "user@example.com"
before, sep, after = email.partition("@")
print(f"Partition '{email}': before='{before}', sep='{sep}', after='{after}'")

# join() — combine list into string with separator
words = ["Python", "is", "powerful"]
print(f"Join with space: '{' '.join(words)}'")
print(f"Join with dash:  '{'-'.join(words)}'")
print(f"Join with comma: '{', '.join(words)}'")

# Real-world: Build a file path
path_parts = ["home", "user", "documents", "file.txt"]
path = "/".join(path_parts)
print(f"Path: /{path}")

# =========================================================
# 📝 EXAMPLE 5: Validation Methods (is___ methods)
# =========================================================
print("\n=== Validation Methods ===")

test_strings = ["Hello", "hello", "HELLO", "Hello123", "12345",
                "   ", "", "hello world", "Hello_World"]

for s in test_strings:
    if s:  # Skip empty string
        print(f"'{s:12}' → alpha:{s.isalpha():5} digit:{s.isdigit():5} "
              f"alnum:{s.isalnum():5} upper:{s.isupper():5} lower:{s.islower()}")

# Real-world: Validate user input
def validate_username(username):
    """Check if username is valid (alphanumeric, 3-20 chars)."""
    if not username.isalnum():
        return "Username must be letters and numbers only"
    if len(username) < 3 or len(username) > 20:
        return "Username must be 3-20 characters"
    return "Valid username!"

print(f"\n'alice123': {validate_username('alice123')}")
print(f"'ab':       {validate_username('ab')}")
print(f"'user@123': {validate_username('user@123')}")

# =========================================================
# 📝 EXAMPLE 6: Method Chaining
# =========================================================
print("\n=== Method Chaining ===")

# Chain multiple methods together
raw_email = "  User.Name@EXAMPLE.COM  "
clean_email = raw_email.strip().lower()
print(f"Cleaned email: '{clean_email}'")

# Process a CSV header
raw_header = "  First Name, Last Name, Email Address, Phone Number  "
columns = [col.strip().lower().replace(" ", "_") for col in raw_header.split(",")]
print(f"Clean columns: {columns}")
# ['first_name', 'last_name', 'email_address', 'phone_number']

# Clean and validate a phone number
phone = "  +1 (555) 123-4567  "
digits_only = "".join(c for c in phone if c.isdigit())
print(f"Phone digits: '{digits_only}'")  # '15551234567'

# =========================================================
# 📝 EXAMPLE 7: translate() and maketrans()
# =========================================================
print("\n=== Translate & Maketrans ===")

# Create a translation table
# Useful for cipher/encoding, removing characters, etc.
table = str.maketrans("aeiou", "12345")
text = "hello world"
print(f"Translate vowels: '{text.translate(table)}'")  # h2ll4 w4rld

# Remove specific characters
remove_table = str.maketrans("", "", ".,!?;:")
messy = "Hello, World! How are you? Fine; thanks."
clean = messy.translate(remove_table)
print(f"Remove punctuation: '{clean}'")


# =========================================================
# ✏️  EXERCISE (Complete in exercise_string_methods.py):
# =========================================================
"""
1. Build a text normalizer that cleans messy input
2. Extract username and domain from an email address
3. Censor bad words in a sentence (replace with ***)
4. Convert "firstName lastName" to "LASTNAME, FirstName"
"""

# =========================================================
# 📋 ASSIGNMENT:
# =========================================================
"""
BUILD: Text Analysis Tool
Input: A paragraph of text
Output:
  - Word count
  - Character count (with/without spaces)
  - Most common word
  - Average word length
  - Sentence count
  - All unique words (sorted)
  - Text with all emails redacted ([EMAIL])
  - Text with phone numbers redacted ([PHONE])
"""

# =========================================================
# ✅ CHECKLIST:
# =========================================================
"""
□ Can use at least 15 string methods correctly
□ Understands method chaining
□ Can clean and normalize text data
□ Can search, replace, and validate strings
□ Can split text and rejoin with different separators
"""

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. String methods NEVER modify the original — they return NEW strings
2. .strip().lower() is the most common cleaning pattern
3. .split() and .join() are inverse operations
4. .find() returns -1 on failure; .index() raises ValueError
5. is___ methods (isdigit, isalpha, etc.) return True/False
6. Method chaining is powerful: s.strip().lower().replace(...)
7. .startswith() and .endswith() accept tuples for multiple checks
"""

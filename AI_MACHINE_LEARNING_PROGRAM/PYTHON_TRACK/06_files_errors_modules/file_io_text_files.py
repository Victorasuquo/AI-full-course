"""
===========================================================
📘 LESSON 6.1: FILE I/O — TEXT FILES
===========================================================
Week 6 | Day 1 | Estimated Time: 40-50 minutes
Level: Intermediate
===========================================================

🎯 LEARNING OBJECTIVES:
    1. Open, read, and write text files
    2. Use context managers (with statement)
    3. Read line-by-line vs entire file
    4. Append, overwrite, and create files
    5. Handle file paths with pathlib
    6. Work with file encodings

📚 THEORY:
    FILE MODES:
    ─────────────────────────────────────────────
    'r'   → Read (default, file must exist)
    'w'   → Write (creates/overwrites)
    'a'   → Append (creates/adds to end)
    'x'   → Exclusive create (fails if exists)
    'r+'  → Read+Write (file must exist)
    
    ALWAYS use: with open(...) as f:
    This ensures the file is closed automatically.
===========================================================
"""

import os
import tempfile

# We'll use a temp directory so we don't litter the workspace
DEMO_DIR = tempfile.mkdtemp(prefix="lesson6_")
print(f"Demo directory: {DEMO_DIR}\n")

# =========================================================
# 📝 EXAMPLE 1: Writing & Reading a Text File
# =========================================================
print("=== Write & Read ===")

filepath = os.path.join(DEMO_DIR, "hello.txt")

# Writing
with open(filepath, "w") as f:
    f.write("Hello, World!\n")
    f.write("Welcome to File I/O.\n")
    f.write("This is line 3.\n")

# Reading — entire file
with open(filepath, "r") as f:
    content = f.read()
    print("Full content:")
    print(content)

# Reading — line by line (memory efficient for large files)
print("Line by line:")
with open(filepath, "r") as f:
    for line_num, line in enumerate(f, 1):
        print(f"  {line_num}: {line.rstrip()}")

# Reading — all lines into a list
with open(filepath, "r") as f:
    lines = f.readlines()
    print(f"\nLines list: {lines}")

# =========================================================
# 📝 EXAMPLE 2: Appending to Files
# =========================================================
print("\n=== Append Mode ===")

log_path = os.path.join(DEMO_DIR, "log.txt")

# Create + first write
with open(log_path, "w") as f:
    f.write("=== Application Log ===\n")

# Append entries
for i in range(1, 4):
    with open(log_path, "a") as f:
        f.write(f"Entry {i}: Operation completed\n")

with open(log_path, "r") as f:
    print(f.read())

# =========================================================
# 📝 EXAMPLE 3: Writing Lists & Formatted Data
# =========================================================
print("=== Writing Structured Data ===")

students = [
    ("Alice", 90, "A"),
    ("Bob", 75, "B"),
    ("Carol", 88, "B+"),
    ("Dave", 95, "A+"),
]

report_path = os.path.join(DEMO_DIR, "grades.txt")

with open(report_path, "w") as f:
    f.write(f"{'Name':<10} {'Score':<8} {'Grade':<5}\n")
    f.write("─" * 25 + "\n")
    for name, score, grade in students:
        f.write(f"{name:<10} {score:<8} {grade:<5}\n")
    f.write("─" * 25 + "\n")
    avg = sum(s[1] for s in students) / len(students)
    f.write(f"{'Average':<10} {avg:<8.1f}\n")

with open(report_path, "r") as f:
    print(f.read())

# =========================================================
# 📝 EXAMPLE 4: File Existence & Safety
# =========================================================
print("=== File Safety ===")

test_path = os.path.join(DEMO_DIR, "maybe.txt")

# Check if file exists
print(f"File exists? {os.path.exists(test_path)}")

# Safe read with error handling
def safe_read(path):
    try:
        with open(path, "r") as f:
            return f.read()
    except FileNotFoundError:
        print(f"  ⚠️  File not found: {path}")
        return None
    except PermissionError:
        print(f"  ⚠️  Permission denied: {path}")
        return None

result = safe_read(test_path)
print(f"Result: {result}")

# Exclusive create (fails if exists)
with open(test_path, "x") as f:
    f.write("Created exclusively!\n")
print(f"Created: {os.path.exists(test_path)}")

try:
    with open(test_path, "x") as f:
        f.write("This will fail")
except FileExistsError:
    print("❌ File already exists (mode 'x')")

# =========================================================
# 📝 EXAMPLE 5: pathlib — Modern File Paths
# =========================================================
print("\n=== pathlib ===")

from pathlib import Path

demo_path = Path(DEMO_DIR)

# Create a file with pathlib
data_file = demo_path / "data.txt"
data_file.write_text("Line 1\nLine 2\nLine 3\n")

# Read with pathlib
content = data_file.read_text()
print(f"pathlib read:\n{content}")

# Path properties
print(f"Name: {data_file.name}")
print(f"Stem: {data_file.stem}")
print(f"Suffix: {data_file.suffix}")
print(f"Parent: {data_file.parent}")
print(f"Exists: {data_file.exists()}")
print(f"Is file: {data_file.is_file()}")

# List files in directory
print(f"\nFiles in demo dir:")
for f in demo_path.iterdir():
    size = f.stat().st_size
    print(f"  {f.name:20s} {size:>6} bytes")

# =========================================================
# 📝 EXAMPLE 6: Encoding & Special Characters
# =========================================================
print("\n=== Encoding ===")

unicode_path = os.path.join(DEMO_DIR, "unicode.txt")

with open(unicode_path, "w", encoding="utf-8") as f:
    f.write("English: Hello\n")
    f.write("Spanish: ¡Hola!\n")
    f.write("Japanese: こんにちは\n")
    f.write("Emoji: 🐍 🎉 ✅\n")

with open(unicode_path, "r", encoding="utf-8") as f:
    print(f.read())

# =========================================================
# 📝 EXAMPLE 7: Practical — Word Counter
# =========================================================
print("=== Word Counter ===")

sample_path = os.path.join(DEMO_DIR, "sample.txt")
with open(sample_path, "w") as f:
    f.write("""Python is a great language.
Python is easy to learn.
File I/O in Python is powerful.
Practice makes perfect.""")

def count_words(filepath):
    """Count word frequency in a text file."""
    word_count = {}
    with open(filepath, "r") as f:
        for line in f:
            words = line.lower().split()
            for word in words:
                word = word.strip(".,!?;:")
                word_count[word] = word_count.get(word, 0) + 1
    return word_count

counts = count_words(sample_path)
print("Word frequencies:")
for word, count in sorted(counts.items(), key=lambda x: -x[1])[:5]:
    print(f"  {word:15s} {count}")

# Cleanup
import shutil
shutil.rmtree(DEMO_DIR)
print(f"\n🧹 Cleaned up demo directory")


# =========================================================
# ✏️  EXERCISE: exercise_file_io_text_files.py
# =========================================================

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. Always use 'with open()' for automatic file closing
2. 'r' reads, 'w' writes (overwrites), 'a' appends
3. Read line-by-line for memory efficiency on large files
4. Use pathlib.Path for modern, cross-platform path handling
5. Specify encoding='utf-8' for non-ASCII text
6. Handle FileNotFoundError and PermissionError gracefully
7. Use 'x' mode to avoid accidentally overwriting files
"""

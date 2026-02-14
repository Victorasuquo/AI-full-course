"""
===========================================================
✏️  EXERCISE 6.1: FILE I/O — TEXT FILES
===========================================================
Week 6 | Practice | 5 Tasks
Ref: file_io_text_files.py
===========================================================
"""

import os
import tempfile

# Shared temp directory for all exercises
EXERCISE_DIR = tempfile.mkdtemp(prefix="ex6_text_")
print(f"Working in: {EXERCISE_DIR}\n")

# ─────────────────────────────────────────────
# TASK 1 — Line Counter
# ─────────────────────────────────────────────
# Write a function count_file_stats(filepath) that returns
# a dict with: lines, words, characters (excluding newlines)
#
# Expected Output:
#   {"lines": 4, "words": 12, "characters": 55}
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    test_file = os.path.join(EXERCISE_DIR, "test1.txt")
    with open(test_file, "w") as f:
        f.write("Hello World\nPython is great\nFile IO is useful\nLet us practice\n")
    
    stats = count_file_stats(test_file)
    assert stats["lines"] == 4
    assert stats["words"] == 12
    assert stats["characters"] > 40
    print("✅ Task 1 passed!")
except Exception as e:
    print(f"❌ Task 1 failed: {e}")


# ─────────────────────────────────────────────
# TASK 2 — Search and Replace in File
# ─────────────────────────────────────────────
# Write find_and_replace(filepath, old, new) that:
#   - Reads the file
#   - Replaces all occurrences of 'old' with 'new'
#   - Writes back to the same file
#   - Returns the number of replacements made
#
# Expected Output:
#   Replaced 3 occurrences of 'Python' with 'Java'
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    test_file = os.path.join(EXERCISE_DIR, "test2.txt")
    with open(test_file, "w") as f:
        f.write("Python is fun. Python is powerful. I love Python.\n")
    
    count = find_and_replace(test_file, "Python", "Java")
    assert count == 3
    
    with open(test_file, "r") as f:
        content = f.read()
    assert "Python" not in content
    assert content.count("Java") == 3
    print("✅ Task 2 passed!")
except Exception as e:
    print(f"❌ Task 2 failed: {e}")


# ─────────────────────────────────────────────
# TASK 3 — Log File Analyzer
# ─────────────────────────────────────────────
# Write analyze_log(filepath) that reads a log file with
# lines like "ERROR: Something failed" or "INFO: Started"
# Returns dict: {"ERROR": [list of messages], "INFO": [...], "WARNING": [...]}
#
# Expected Output:
#   {"ERROR": ["Disk full", "Connection lost"], "INFO": [...], ...}
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    log_file = os.path.join(EXERCISE_DIR, "app.log")
    with open(log_file, "w") as f:
        f.write("INFO: Application started\n")
        f.write("INFO: User logged in\n")
        f.write("WARNING: Low memory\n")
        f.write("ERROR: Disk full\n")
        f.write("ERROR: Connection lost\n")
        f.write("INFO: Shutting down\n")
    
    result = analyze_log(log_file)
    assert len(result["ERROR"]) == 2
    assert len(result["INFO"]) == 3
    assert len(result["WARNING"]) == 1
    assert "Disk full" in result["ERROR"]
    print("✅ Task 3 passed!")
except Exception as e:
    print(f"❌ Task 3 failed: {e}")


# ─────────────────────────────────────────────
# TASK 4 — File Merger
# ─────────────────────────────────────────────
# Write merge_files(file_list, output_path) that:
#   - Reads all files in file_list
#   - Writes their contents to output_path with headers
#   - Header format: "=== filename.txt ===\n"
#   - Returns total lines written
#
# Expected Output:
#   === file1.txt ===
#   Content of file 1
#   === file2.txt ===
#   Content of file 2
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    f1 = os.path.join(EXERCISE_DIR, "part1.txt")
    f2 = os.path.join(EXERCISE_DIR, "part2.txt")
    merged = os.path.join(EXERCISE_DIR, "merged.txt")
    
    with open(f1, "w") as f:
        f.write("Part 1 Line 1\nPart 1 Line 2\n")
    with open(f2, "w") as f:
        f.write("Part 2 Line 1\nPart 2 Line 2\nPart 2 Line 3\n")
    
    total = merge_files([f1, f2], merged)
    assert total >= 5  # At least 5 content lines
    
    with open(merged, "r") as f:
        content = f.read()
    assert "=== part1.txt ===" in content
    assert "Part 2 Line 3" in content
    print("✅ Task 4 passed!")
except Exception as e:
    print(f"❌ Task 4 failed: {e}")


# ─────────────────────────────────────────────
# TASK 5 — Numbered Backup System
# ─────────────────────────────────────────────
# Write a function backup_file(filepath) that:
#   - Creates a backup copy named "filename.bak.1"
#   - If .bak.1 exists, creates .bak.2, etc.
#   - Returns the backup path created
#
# Also write restore_file(filepath, version=None) that:
#   - Restores from the latest backup (or specific version)
#   - Returns True if restored, False if no backup found
#
# Expected Output:
#   Backed up to test.txt.bak.1
#   Backed up to test.txt.bak.2
#   Restored from test.txt.bak.2
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    original = os.path.join(EXERCISE_DIR, "important.txt")
    with open(original, "w") as f:
        f.write("Version 1\n")
    
    bak1 = backup_file(original)
    assert os.path.exists(bak1)
    assert bak1.endswith(".bak.1")
    
    with open(original, "w") as f:
        f.write("Version 2\n")
    
    bak2 = backup_file(original)
    assert bak2.endswith(".bak.2")
    
    # Modify original
    with open(original, "w") as f:
        f.write("Version 3 (oops)\n")
    
    # Restore latest
    assert restore_file(original) == True
    with open(original, "r") as f:
        assert "Version 2" in f.read()  # Restored from bak.2
    
    print("✅ Task 5 passed!")
except Exception as e:
    print(f"❌ Task 5 failed: {e}")


# ── Cleanup ──
import shutil
shutil.rmtree(EXERCISE_DIR)
print(f"\n🧹 Cleaned up exercise directory")

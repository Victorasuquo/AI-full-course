"""
===========================================================
✏️  EXERCISE 5.1: OOP INTRO — CLASSES & OBJECTS
===========================================================
Week 5 | Practice | 5 Tasks
Ref: oop_intro_classes_objects.py
===========================================================
"""

# ─────────────────────────────────────────────
# TASK 1 — Book Class
# ─────────────────────────────────────────────
# Create a Book class with:
#   - Attributes: title, author, pages, current_page (starts at 1)
#   - read(n): advances current_page by n (capped at pages)
#   - bookmark(): returns f"Bookmarked at page {current_page}"
#   - progress(): returns percentage read as float
#
# Expected Output:
#   'Python Crash Course' by Eric Matthes — 544 pages
#   Read 100 pages → page 101, progress: 18.57%
#   Bookmarked at page 101
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    book = Book("Python Crash Course", "Eric Matthes", 544)
    assert book.current_page == 1
    book.read(100)
    assert book.current_page == 101
    assert abs(book.progress() - 18.57) < 0.5
    assert book.bookmark() == "Bookmarked at page 101"
    book.read(600)  # Should cap at 544
    assert book.current_page == 544
    print("✅ Task 1 passed!")
except Exception as e:
    print(f"❌ Task 1 failed: {e}")


# ─────────────────────────────────────────────
# TASK 2 — Rectangle Class
# ─────────────────────────────────────────────
# Create a Rectangle class with:
#   - Attributes: width, height
#   - area(): returns width * height
#   - perimeter(): returns 2 * (width + height)
#   - is_square(): returns True if width == height
#   - scale(factor): multiplies both dimensions
#   - __repr__: Rectangle(w=5, h=3)
#
# Expected Output:
#   Rectangle(w=5, h=3)
#   Area: 15, Perimeter: 16, Square: False
#   After scale(2): Rectangle(w=10, h=6)
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    r = Rectangle(5, 3)
    assert r.area() == 15
    assert r.perimeter() == 16
    assert r.is_square() == False
    r.scale(2)
    assert r.area() == 60
    sq = Rectangle(4, 4)
    assert sq.is_square() == True
    print("✅ Task 2 passed!")
except Exception as e:
    print(f"❌ Task 2 failed: {e}")


# ─────────────────────────────────────────────
# TASK 3 — Playlist Class
# ─────────────────────────────────────────────
# Create a Playlist class with:
#   - Attributes: name, songs (list, default empty)
#   - add_song(title, artist): appends a dict {"title": ..., "artist": ...}
#   - remove_song(title): removes the song with that title
#   - total_songs(): returns count
#   - show(): prints each song as "  1. Title — Artist"
#
# Expected Output:
#   🎵 My Playlist (2 songs):
#     1. Bohemian Rhapsody — Queen
#     2. Imagine — John Lennon
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    pl = Playlist("My Playlist")
    pl.add_song("Bohemian Rhapsody", "Queen")
    pl.add_song("Imagine", "John Lennon")
    pl.add_song("Yesterday", "The Beatles")
    assert pl.total_songs() == 3
    pl.remove_song("Yesterday")
    assert pl.total_songs() == 2
    pl.show()
    print("✅ Task 3 passed!")
except Exception as e:
    print(f"❌ Task 3 failed: {e}")


# ─────────────────────────────────────────────
# TASK 4 — Counter Class
# ─────────────────────────────────────────────
# Create a Counter class with:
#   - Attributes: value (starts at 0)
#   - increment(n=1): adds n to value
#   - decrement(n=1): subtracts n (minimum 0)
#   - reset(): sets value back to 0
#   - __repr__: Counter(value=5)
#
# Expected Output:
#   Counter(value=0)
#   After +3: Counter(value=3)
#   After -1: Counter(value=2)
#   After reset: Counter(value=0)
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    c = Counter()
    assert c.value == 0
    c.increment(5)
    assert c.value == 5
    c.decrement(2)
    assert c.value == 3
    c.decrement(10)  # Should not go below 0
    assert c.value == 0
    c.increment(7)
    c.reset()
    assert c.value == 0
    print("✅ Task 4 passed!")
except Exception as e:
    print(f"❌ Task 4 failed: {e}")


# ─────────────────────────────────────────────
# TASK 5 — Student Class
# ─────────────────────────────────────────────
# Create a Student class with:
#   - Attributes: name, student_id, grades (dict: subject → score)
#   - add_grade(subject, score): adds/updates grade (0-100 validated)
#   - gpa(): returns average of all grades, or 0 if no grades
#   - highest_subject(): returns the subject with the highest grade
#   - report(): returns a formatted string of all grades
#
# Expected Output:
#   Alice (ID: 1001) — GPA: 90.00
#   Best subject: Physics (95)
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    s = Student("Alice", 1001)
    s.add_grade("Math", 85)
    s.add_grade("Physics", 95)
    s.add_grade("English", 90)
    assert abs(s.gpa() - 90.0) < 0.01
    assert s.highest_subject() == "Physics"
    try:
        s.add_grade("Art", 150)  # Should raise ValueError
        assert False, "Should have raised ValueError"
    except ValueError:
        pass
    print("✅ Task 5 passed!")
except Exception as e:
    print(f"❌ Task 5 failed: {e}")

"""
===========================================================
📘 LESSON 2.4: LISTS — Python's Most Versatile Data Structure
===========================================================
Week 2 | Day 2 | Estimated Time: 60-75 minutes
Level: Beginner
===========================================================

🎯 LEARNING OBJECTIVES:
    1. Create and manipulate lists
    2. Master indexing, slicing, and iteration
    3. Use essential list methods (append, insert, remove, sort, etc.)
    4. Understand mutability and list copying
    5. Write basic list comprehensions
    6. Work with nested lists (2D data)

📚 THEORY:
    WHAT IS A LIST?
    ─────────────────────────────────────────────
    A list is an ordered, mutable, heterogeneous sequence.
    
    - Ordered: Items have positions (indices)
    - Mutable: Can be changed after creation (unlike strings!)
    - Heterogeneous: Can mix types (int, str, bool, etc.)
    - Dynamic: Can grow and shrink

    SYNTAX: my_list = [item1, item2, item3]

    LIST vs STRING:
    ─────────────────────────────────────────────
    String: immutable, only characters
    List:   mutable, any data type, more methods
===========================================================
"""

# =========================================================
# 📝 EXAMPLE 1: Creating Lists
# =========================================================
print("=== Creating Lists ===")

# Different ways to create lists
numbers = [1, 2, 3, 4, 5]
names = ["Alice", "Bob", "Charlie"]
mixed = [42, "hello", 3.14, True, None, [1, 2]]
empty = []

print(f"Numbers: {numbers}")
print(f"Names:   {names}")
print(f"Mixed:   {mixed}")
print(f"Empty:   {empty}")
print(f"Length:  {len(numbers)} numbers, {len(names)} names")

# Create lists from other types
from_string = list("Python")     # ['P','y','t','h','o','n']
from_range = list(range(1, 11))  # [1,2,3,4,5,6,7,8,9,10]
from_split = "a,b,c,d".split(",")  # ['a','b','c','d']

print(f"\nFrom string: {from_string}")
print(f"From range:  {from_range}")
print(f"From split:  {from_split}")

# =========================================================
# 📝 EXAMPLE 2: Indexing and Slicing (Same as Strings!)
# =========================================================
print("\n=== Indexing & Slicing ===")

fruits = ["apple", "banana", "cherry", "date", "elderberry"]
#          0        1         2        3       4
#         -5       -4        -3       -2      -1

print(f"First:  {fruits[0]}")       # apple
print(f"Last:   {fruits[-1]}")      # elderberry
print(f"Third:  {fruits[2]}")       # cherry

# Slicing
print(f"\nFirst 3:   {fruits[:3]}")       # ['apple','banana','cherry']
print(f"Last 2:    {fruits[-2:]}")        # ['date','elderberry']
print(f"Middle:    {fruits[1:4]}")        # ['banana','cherry','date']
print(f"Every 2nd: {fruits[::2]}")        # ['apple','cherry','elderberry']
print(f"Reversed:  {fruits[::-1]}")       # ['elderberry','date',...]

# =========================================================
# 📝 EXAMPLE 3: Mutability — Changing Lists
# =========================================================
print("\n=== Mutability ===")

colors = ["red", "green", "blue"]
print(f"Original: {colors}")

# Change an element
colors[1] = "yellow"
print(f"After colors[1]='yellow': {colors}")

# Change a slice
colors[0:2] = ["pink", "purple", "orange"]
print(f"After slice replace: {colors}")

# Unlike strings, lists CAN be modified in place!

# =========================================================
# 📝 EXAMPLE 4: Essential List Methods
# =========================================================
print("\n=== List Methods ===")

tasks = ["email", "meeting"]
print(f"Start: {tasks}")

# append() — add ONE item to the end
tasks.append("lunch")
print(f"append('lunch'):   {tasks}")

# insert(index, item) — add at specific position
tasks.insert(0, "standup")
print(f"insert(0,'standup'): {tasks}")

# extend() — add MULTIPLE items from another iterable
tasks.extend(["code review", "deploy"])
print(f"extend([...]):     {tasks}")

# remove(value) — remove FIRST occurrence
tasks.remove("meeting")
print(f"remove('meeting'): {tasks}")

# pop(index) — remove and RETURN item at index (default: last)
last = tasks.pop()
print(f"pop():    returned '{last}', list: {tasks}")
first = tasks.pop(0)
print(f"pop(0):   returned '{first}', list: {tasks}")

# del — delete by index or slice
numbers = [10, 20, 30, 40, 50]
del numbers[1]        # Remove index 1
print(f"\ndel numbers[1]: {numbers}")     # [10, 30, 40, 50]
del numbers[1:3]      # Remove slice
print(f"del numbers[1:3]: {numbers}")     # [10, 50]

# clear() — remove everything
temp = [1, 2, 3]
temp.clear()
print(f"After clear(): {temp}")           # []

# =========================================================
# 📝 EXAMPLE 5: Sorting and Reversing
# =========================================================
print("\n=== Sorting & Reversing ===")

scores = [85, 92, 78, 95, 88, 76, 91]
print(f"Original:  {scores}")

# sort() — modifies list IN PLACE (returns None!)
scores.sort()
print(f"sort():    {scores}")             # Ascending

scores.sort(reverse=True)
print(f"sort(rev): {scores}")             # Descending

# sorted() — returns a NEW sorted list (original unchanged)
names = ["Charlie", "Alice", "Bob", "Diana"]
sorted_names = sorted(names)
print(f"\nOriginal: {names}")
print(f"sorted(): {sorted_names}")
print(f"Still:    {names}")               # Original unchanged!

# Sort by custom key
words = ["banana", "apple", "Cherry", "date"]
by_length = sorted(words, key=len)
by_lower = sorted(words, key=str.lower)
print(f"\nBy length: {by_length}")
print(f"Case-insensitive: {by_lower}")

# reverse() — reverses IN PLACE
nums = [1, 2, 3, 4, 5]
nums.reverse()
print(f"\nreverse(): {nums}")             # [5, 4, 3, 2, 1]

# reversed() — returns iterator (original unchanged)
# Use list() to convert: list(reversed([1,2,3])) → [3,2,1]

# =========================================================
# 📝 EXAMPLE 6: List Comprehensions (POWERFUL!)
# =========================================================
print("\n=== List Comprehensions ===")

# Traditional loop way:
squares_loop = []
for x in range(1, 11):
    squares_loop.append(x ** 2)

# Comprehension way (same result, one line!):
squares = [x ** 2 for x in range(1, 11)]
print(f"Squares 1-10: {squares}")

# With condition (filtering)
evens = [x for x in range(1, 21) if x % 2 == 0]
print(f"Even 1-20:    {evens}")

# Transform and filter
names = ["Alice", "Bob", "Charlie", "Diana", "Eve"]
long_upper = [name.upper() for name in names if len(name) > 3]
print(f"Long names:   {long_upper}")

# Nested comprehension (flatten 2D → 1D)
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [num for row in matrix for num in row]
print(f"Flattened:    {flat}")

# =========================================================
# 📝 EXAMPLE 7: Useful List Operations
# =========================================================
print("\n=== Useful Operations ===")

nums = [4, 2, 7, 1, 9, 3, 7, 5, 7]

print(f"List:    {nums}")
print(f"len():   {len(nums)}")           # 9
print(f"min():   {min(nums)}")           # 1
print(f"max():   {max(nums)}")           # 9
print(f"sum():   {sum(nums)}")           # 45
print(f"count(7):{nums.count(7)}")       # 3
print(f"index(9):{nums.index(9)}")       # 4 (first occurrence)
print(f"7 in nums: {7 in nums}")         # True

# Average
avg = sum(nums) / len(nums)
print(f"Average: {avg:.2f}")

# =========================================================
# 📝 EXAMPLE 8: Copying Lists — BEWARE!
# =========================================================
print("\n=== Copying Lists (Important!) ===")

# ❌ WRONG — this creates a REFERENCE, not a copy!
original = [1, 2, 3]
wrong_copy = original
wrong_copy.append(4)
print(f"Original after wrong copy: {original}")  # [1,2,3,4] 😱

# ✅ CORRECT — Shallow copy methods:
original = [1, 2, 3]
copy1 = original.copy()      # Method 1: .copy()
copy2 = original[:]          # Method 2: slice
copy3 = list(original)       # Method 3: list()

copy1.append(99)
print(f"Original unchanged: {original}")   # [1, 2, 3] ✅
print(f"Copy modified:      {copy1}")      # [1, 2, 3, 99]

# ⚠️ Shallow copy doesn't work for nested lists!
import copy
nested = [[1, 2], [3, 4]]
shallow = nested.copy()
deep = copy.deepcopy(nested)

shallow[0][0] = 99
print(f"\nAfter shallow copy change:")
print(f"  Original: {nested}")    # [[99, 2], [3, 4]] — changed! 😱
print(f"  Shallow:  {shallow}")   # [[99, 2], [3, 4]]

nested = [[1, 2], [3, 4]]        # Reset
deep = copy.deepcopy(nested)
deep[0][0] = 99
print(f"\nAfter deep copy change:")
print(f"  Original: {nested}")    # [[1, 2], [3, 4]] — safe! ✅
print(f"  Deep:     {deep}")      # [[99, 2], [3, 4]]

# =========================================================
# 📝 EXAMPLE 9: Nested Lists (2D Data)
# =========================================================
print("\n=== Nested Lists (2D) ===")

# Student gradebook
gradebook = [
    ["Alice",   92, 88, 95],
    ["Bob",     78, 85, 72],
    ["Charlie", 95, 91, 98],
]

print("Student Gradebook:")
print(f"{'Name':<10} {'Test1':>5} {'Test2':>5} {'Test3':>5} {'Avg':>6}")
print("-" * 36)

for student in gradebook:
    name = student[0]
    scores = student[1:]
    avg = sum(scores) / len(scores)
    print(f"{name:<10} {scores[0]:>5} {scores[1]:>5} {scores[2]:>5} {avg:>6.1f}")


# =========================================================
# ✏️  EXERCISE (Complete in exercise_lists_basics.py):
# =========================================================
"""
1. Manage a grocery list (add, remove, sort, display)
2. Find the second-largest number without using sort
3. Rotate a list by n positions
4. Merge two sorted lists into one sorted list
"""

# =========================================================
# 📋 ASSIGNMENT:
# =========================================================
"""
BUILD: Student Gradebook Manager

Features:
  - Add students with multiple test scores
  - Calculate average, min, max per student
  - Find class average, top student, failing students
  - Sort students by average (ascending/descending)
  - Display formatted table with grades
  - Use list comprehensions for at least 2 operations
"""

# =========================================================
# ✅ CHECKLIST:
# =========================================================
"""
□ Can create lists from various sources
□ Masters indexing and slicing
□ Uses append, insert, extend, remove, pop correctly
□ Understands sort() vs sorted()
□ Writes basic list comprehensions
□ Knows shallow vs deep copy
□ Can work with nested (2D) lists
"""

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. Lists are ordered, mutable, heterogeneous sequences
2. Indexing and slicing work like strings
3. append() adds one; extend() adds many
4. sort() modifies in place; sorted() returns new list
5. List comprehensions: [expr for x in iter if cond]
6. Assignment copies REFERENCE; use .copy() or deepcopy()
7. Nested lists model 2D data (tables, matrices, grids)
"""

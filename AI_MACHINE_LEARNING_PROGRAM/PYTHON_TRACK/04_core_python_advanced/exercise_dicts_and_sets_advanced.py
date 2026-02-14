"""
===========================================================
✏️  EXERCISE 4.4: DICTS & SETS ADVANCED
===========================================================
Complete each task. Run the file to test your solutions.
===========================================================
"""
from collections import defaultdict, Counter

# =========================================================
# TASK 1: Word Analyzer
# =========================================================
"""
Build a comprehensive word analyzer:
a) word_frequency(text) → Counter of words
b) bigrams(text) → list of consecutive word pairs
c) most_common_bigram(text) → most frequent pair
d) unique_words(text1, text2) → words in text1 but not text2

Expected:
  word_frequency("the cat sat on the mat") → Counter({'the': 2, ...})
"""

def word_frequency(text):
    # YOUR CODE
    pass

def bigrams(text):
    # YOUR CODE
    pass

def most_common_bigram(text):
    # YOUR CODE
    pass

def unique_words(text1, text2):
    # YOUR CODE (use sets!)
    pass

# Test
print("=== Task 1: Word Analyzer ===")
t1 = "the quick brown fox jumps over the lazy brown dog"
t2 = "the fast brown cat runs over the lazy bridge"

freq = word_frequency(t1)
print(f"  Frequency: {freq}")

bgs = bigrams(t1)
print(f"  Bigrams: {bgs[:5]}...")

mcb = most_common_bigram(t1 + " " + t1)
print(f"  Most common bigram: {mcb}")

unique = unique_words(t1, t2)
print(f"  Unique to text1: {unique}")


# =========================================================
# TASK 2: Nested Dict Operations
# =========================================================
"""
a) get_nested(d, path, default=None)
   get_nested({"a": {"b": {"c": 42}}}, ["a", "b", "c"]) → 42
   get_nested({"a": 1}, ["a", "b"], "N/A") → "N/A"

b) set_nested(d, path, value) — create intermediate dicts
   set_nested({}, ["a", "b", "c"], 42) → {"a": {"b": {"c": 42}}}

c) flatten_dict(d, sep=".") → flatten nested dict
   {"a": {"b": 1, "c": {"d": 2}}} → {"a.b": 1, "a.c.d": 2}
"""

def get_nested(d, path, default=None):
    # YOUR CODE
    pass

def set_nested(d, path, value):
    # YOUR CODE
    pass

def flatten_dict(d, sep=".", prefix=""):
    # YOUR CODE
    pass

# Test
print("\n=== Task 2: Nested Dicts ===")
data = {"users": {"alice": {"age": 25, "scores": {"math": 95}}}}

r1 = get_nested(data, ["users", "alice", "age"])
r2 = get_nested(data, ["users", "bob", "age"], "N/A")
print(f"  get alice.age: {r1} {'✅' if r1==25 else '❌'}")
print(f"  get bob.age: {r2} {'✅' if r2=='N/A' else '❌'}")

new_dict = {}
set_nested(new_dict, ["a", "b", "c"], 42)
print(f"  set_nested: {new_dict}")

flat = flatten_dict(data)
print(f"  flatten: {flat}")


# =========================================================
# TASK 3: Set Theory Problems
# =========================================================
"""
Given course enrollments, answer:
a) Students taking ALL three courses
b) Students taking EXACTLY one course
c) Students taking AT LEAST two courses
d) Courses with the most overlap (pair with most shared students)
"""

courses = {
    "Python": {"Alice", "Bob", "Charlie", "Diana", "Eve"},
    "JavaScript": {"Bob", "Diana", "Frank", "Grace", "Eve"},
    "Rust": {"Charlie", "Diana", "Eve", "Henry", "Alice"},
}

def all_three(courses):
    # YOUR CODE
    pass

def exactly_one(courses):
    # YOUR CODE
    pass

def at_least_two(courses):
    # YOUR CODE
    pass

def most_overlap(courses):
    # YOUR CODE — return (course1, course2, shared_students)
    pass

# Test
print("\n=== Task 3: Set Theory ===")
print(f"  All three: {all_three(courses)}")
print(f"  Exactly one: {exactly_one(courses)}")
print(f"  At least two: {at_least_two(courses)}")
print(f"  Most overlap: {most_overlap(courses)}")


# =========================================================
# TASK 4: Inventory System
# =========================================================
"""
Build an inventory tracking system using dicts and Counter:

inventory = {
    "item_id": {"name": str, "price": float, "stock": int, "tags": set}
}

Functions:
  add_item(inv, id, name, price, stock, tags)
  sell_item(inv, id, quantity) → returns total price or error
  restock_item(inv, id, quantity)
  search_by_tag(inv, tag) → list of items with that tag
  low_stock_report(inv, threshold=5) → items below threshold
  sales_summary(sales_log) → Counter-based summary
"""

def create_inventory():
    return {}

def add_item(inv, item_id, name, price, stock, tags):
    # YOUR CODE
    pass

def sell_item(inv, item_id, quantity):
    # YOUR CODE — return (success, message, total)
    pass

def search_by_tag(inv, tag):
    # YOUR CODE
    pass

def low_stock_report(inv, threshold=5):
    # YOUR CODE
    pass

# Test
print("\n=== Task 4: Inventory ===")
inv = create_inventory()
add_item(inv, "A1", "Laptop", 999.99, 10, {"electronics", "computer"})
add_item(inv, "A2", "Mouse", 29.99, 3, {"electronics", "accessory"})
add_item(inv, "A3", "Desk", 299.99, 8, {"furniture", "office"})
add_item(inv, "A4", "Monitor", 449.99, 2, {"electronics", "computer"})

print(f"  Inventory: {len(inv)} items")

r = sell_item(inv, "A1", 2)
print(f"  Sell 2 laptops: {r}")

electronics = search_by_tag(inv, "electronics")
print(f"  Electronics: {[inv[i]['name'] for i in (electronics or [])]}")

low = low_stock_report(inv, 5)
print(f"  Low stock: {[inv[i]['name'] for i in (low or [])]}")


# =========================================================
# TASK 5: Graph with Dicts
# =========================================================
"""
Implement a simple graph using dicts:
  graph = {"A": {"B": 1, "C": 4}, "B": {"C": 2}, ...}
  (adjacency list with weights)

Functions:
  add_edge(g, src, dst, weight)
  neighbors(g, node) → list of (neighbor, weight)
  has_path(g, start, end) → bool (using BFS/DFS)
  shortest_path(g, start, end) → (distance, path)
"""

def add_edge(graph, src, dst, weight=1):
    # YOUR CODE
    pass

def neighbors(graph, node):
    # YOUR CODE
    pass

def has_path(graph, start, end):
    # YOUR CODE — use BFS with set for visited
    pass

# Test
print("\n=== Task 5: Graph ===")
g = {}
for src, dst, w in [("A","B",1), ("B","C",2), ("A","C",5), ("C","D",1), ("B","D",4)]:
    add_edge(g, src, dst, w)

print(f"  Graph: {g}")
print(f"  Neighbors of B: {neighbors(g, 'B')}")
print(f"  Path A→D exists: {has_path(g, 'A', 'D')}")
print(f"  Path D→A exists: {has_path(g, 'D', 'A')}")


# =========================================================
# 🧪 TEST YOURSELF — Run this file!
# =========================================================
print("\n" + "=" * 50)
print("Review the output above to check your work!")
print("=" * 50)

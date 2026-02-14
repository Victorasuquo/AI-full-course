"""
===========================================================
✏️  EXERCISE 4.1: ADVANCED FUNCTIONS
===========================================================
Complete each task. Run the file to test your solutions.
===========================================================
"""

# =========================================================
# TASK 1: Decorator Collection
# =========================================================
"""
Build these decorators:

a) @validate_types(int, int) — checks argument types
b) @cache_results — memoize function results
c) @rate_limit(max_calls=5, period=1.0) — limit call frequency

Expected:
  @validate_types(int, int)
  def add(a, b): return a + b
  add(1, 2)    → 3
  add("1", 2)  → TypeError
"""
from functools import wraps
import time

def validate_types(*types):
    # YOUR CODE HERE
    pass

def cache_results(func):
    # YOUR CODE HERE
    pass

# Test
print("=== Task 1: Decorators ===")
if validate_types:
    try:
        @validate_types(int, int)
        def add(a, b): return a + b
        print(f"  add(1, 2) = {add(1, 2)}")
        print(f"  add('1', 2) = ", end="")
        add("1", 2)
    except TypeError as e:
        print(f"TypeError: {e} ✅")

if cache_results:
    @cache_results
    def slow_square(n):
        time.sleep(0.01)
        return n ** 2
    
    start = time.time()
    for _ in range(100):
        slow_square(5)
    elapsed = time.time() - start
    print(f"  100 calls with cache: {elapsed:.3f}s (should be fast)")


# =========================================================
# TASK 2: Recursive Data Structures
# =========================================================
"""
a) deep_flatten(nested_list) — flatten any depth of nesting
   [1, [2, [3, [4]], 5]] → [1, 2, 3, 4, 5]

b) deep_merge(dict1, dict2) — merge nested dicts recursively
   {"a": {"b": 1}} + {"a": {"c": 2}} → {"a": {"b": 1, "c": 2}}

c) tree_sum(tree) — sum all numbers in a nested structure
   {"value": 1, "children": [{"value": 2}, {"value": 3}]} → 6
"""

def deep_flatten(nested):
    # YOUR CODE HERE
    pass

def deep_merge(d1, d2):
    # YOUR CODE HERE
    pass

def tree_sum(tree):
    # YOUR CODE HERE
    pass

# Test
print("\n=== Task 2: Recursive Structures ===")
flat_r = deep_flatten([1, [2, [3, [4]], 5], [6, [7, 8]]])
print(f"  flatten: {flat_r}")
print(f"  {'✅' if flat_r == [1,2,3,4,5,6,7,8] else '❌'}")

d1 = {"a": {"b": 1, "c": 2}, "d": 3}
d2 = {"a": {"c": 99, "e": 4}, "f": 5}
merged = deep_merge(d1, d2)
print(f"  merge: {merged}")

tree = {"value": 1, "children": [
    {"value": 2, "children": [{"value": 4, "children": []}]},
    {"value": 3, "children": []}
]}
ts = tree_sum(tree)
print(f"  tree_sum: {ts} {'✅' if ts == 10 else '❌'}")


# =========================================================
# TASK 3: Generator Challenges
# =========================================================
"""
a) chunked(iterable, size) — yield chunks of given size
   chunked([1,2,3,4,5], 2) → [1,2], [3,4], [5]

b) sliding_window(iterable, size) — yield overlapping windows
   sliding_window([1,2,3,4,5], 3) → [1,2,3], [2,3,4], [3,4,5]

c) interleave(*iterables) — alternate elements from iterables
   interleave([1,2,3], ['a','b','c']) → 1, 'a', 2, 'b', 3, 'c'
"""

def chunked(iterable, size):
    # YOUR CODE HERE
    pass

def sliding_window(iterable, size):
    # YOUR CODE HERE
    pass

def interleave(*iterables):
    # YOUR CODE HERE
    pass

# Test
print("\n=== Task 3: Generators ===")
if chunked:
    chunks = list(chunked(range(10), 3))
    print(f"  chunked(0-9, 3): {chunks}")

if sliding_window:
    windows = list(sliding_window([1,2,3,4,5], 3))
    print(f"  windows([1-5], 3): {windows}")

if interleave:
    result = list(interleave([1,2,3], ['a','b','c'], ['x','y','z']))
    print(f"  interleave: {result}")


# =========================================================
# TASK 4: Closure-Based State Machine
# =========================================================
"""
Create make_state_machine(transitions, initial_state):
  - transitions: dict mapping (state, event) → new_state
  - Returns: (process_event, get_state, get_history) functions

Expected:
  transitions = {
      ("idle", "start"): "running",
      ("running", "pause"): "paused",
      ("paused", "resume"): "running",
      ("running", "stop"): "idle",
  }
  process, state, history = make_state_machine(transitions, "idle")
  process("start")  → "running"
  state()           → "running"
"""

def make_state_machine(transitions, initial_state):
    # YOUR CODE HERE
    pass

# Test
print("\n=== Task 4: State Machine ===")
transitions = {
    ("idle", "start"): "running",
    ("running", "pause"): "paused",
    ("paused", "resume"): "running",
    ("running", "stop"): "idle",
    ("paused", "stop"): "idle",
}
result = make_state_machine(transitions, "idle")
if result:
    process, state, history = result
    for event in ["start", "pause", "resume", "stop"]:
        new_state = process(event)
        print(f"  Event '{event}' → State: {new_state}")
    print(f"  History: {history()}")


# =========================================================
# 🧪 TEST YOURSELF — Run this file!
# =========================================================
print("\n" + "=" * 50)
print("Review the output above to check your work!")
print("=" * 50)

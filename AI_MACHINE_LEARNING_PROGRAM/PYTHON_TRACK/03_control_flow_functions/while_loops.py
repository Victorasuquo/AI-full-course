"""
===========================================================
📘 LESSON 3.3: WHILE LOOPS
===========================================================
Week 3 | Day 2 | Estimated Time: 45-55 minutes
Level: Beginner
===========================================================

🎯 LEARNING OBJECTIVES:
    1. Understand while loop syntax and flow
    2. Avoid infinite loops and use safety counters
    3. Master break, continue, and else with while
    4. Build interactive input loops
    5. Apply while loops to common algorithms

📚 THEORY:
    WHILE LOOP STRUCTURE:
    ─────────────────────────────────────────────
    while condition:
        body            # Runs while condition is True
    else:
        cleanup         # Runs when condition becomes False
    
    LOOP CONTROL:
    ─────────────────────────────────────────────
    break     → Exit the loop immediately
    continue  → Skip rest of body, re-check condition
    else      → Runs ONLY if loop ends naturally (no break)
    
    WHEN TO USE WHILE vs FOR:
    ─────────────────────────────────────────────
    while → Unknown number of iterations
    while → Waiting for a condition
    while → User input loops
    for   → Known sequence to iterate over
===========================================================
"""

# =========================================================
# 📝 EXAMPLE 1: Basic While Loop
# =========================================================
print("=== Basic While Loop ===")

# Simple countdown
count = 5
while count > 0:
    print(f"  {count}...")
    count -= 1
print("  Liftoff! 🚀")

# Sum until threshold
print("\nSum until exceeding 100:")
total = 0
n = 1
while total <= 100:
    total += n
    n += 1
print(f"  Sum = {total}, after adding {n - 1} numbers")

# =========================================================
# 📝 EXAMPLE 2: Break, Continue, and Else
# =========================================================
print("\n=== Break, Continue, Else ===")

# break — exit early
print("Finding first multiple of 7 > 50:")
num = 51
while num < 100:
    if num % 7 == 0:
        print(f"  Found: {num}")
        break
    num += 1

# continue — skip iteration
print("\nOdd numbers 1-10 (skipping even):")
i = 0
odds = []
while i < 10:
    i += 1
    if i % 2 == 0:
        continue
    odds.append(i)
print(f"  {odds}")

# else — runs when condition becomes False (no break)
print("\nWhile-else (search in list):")
items = [3, 7, 2, 9, 4]
target = 5
idx = 0
while idx < len(items):
    if items[idx] == target:
        print(f"  Found {target} at index {idx}")
        break
    idx += 1
else:
    print(f"  {target} not found in list")

# =========================================================
# 📝 EXAMPLE 3: Input Validation Loop
# =========================================================
print("\n=== Input Validation Loop ===")

def get_valid_age():
    """Keep asking until we get valid input."""
    # Simulated inputs for demonstration
    test_inputs = ["abc", "-5", "200", "25"]
    attempt = 0
    
    while True:
        user_input = test_inputs[attempt]  # Simulating input()
        print(f"  Enter age: {user_input}")
        attempt += 1
        
        # Check if it's a number
        if not user_input.isdigit():
            print("  ❌ Please enter a number.")
            continue
        
        age = int(user_input)
        
        # Check range
        if age < 0 or age > 150:
            print("  ❌ Age must be 0-150.")
            continue
        
        print(f"  ✅ Valid age: {age}")
        return age

result = get_valid_age()

# =========================================================
# 📝 EXAMPLE 4: Common Algorithms with While
# =========================================================
print("\n=== Algorithms ===")

# 1. Collatz Conjecture (3n+1 problem)
def collatz_sequence(n):
    """Generate Collatz sequence until reaching 1."""
    sequence = [n]
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        sequence.append(n)
    return sequence

seq = collatz_sequence(27)
print(f"Collatz(27): {len(seq)} steps")
print(f"  Start: {seq[:8]}...")
print(f"  End:   ...{seq[-5:]}")

# 2. Binary search
def binary_search(sorted_list, target):
    """Search for target in sorted list using binary search."""
    low, high = 0, len(sorted_list) - 1
    steps = 0
    
    while low <= high:
        steps += 1
        mid = (low + high) // 2
        
        if sorted_list[mid] == target:
            return mid, steps
        elif sorted_list[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    
    return -1, steps

data = list(range(0, 1000, 2))  # Even numbers 0–998
idx, steps = binary_search(data, 742)
print(f"\nBinary search for 742 in 500 items:")
print(f"  Found at index {idx} in {steps} steps")

# 3. Greatest Common Divisor (Euclidean Algorithm)
def gcd(a, b):
    """Find GCD using Euclidean algorithm."""
    while b != 0:
        a, b = b, a % b
    return a

print(f"\nGCD(48, 18) = {gcd(48, 18)}")
print(f"GCD(100, 75) = {gcd(100, 75)}")

# =========================================================
# 📝 EXAMPLE 5: Safety Counters & Anti-Patterns
# =========================================================
print("\n=== Safety Counters ===")

# ALWAYS add a safety counter when condition may never be False
MAX_ITERATIONS = 10000
iterations = 0
n = 1

# Simulate: find n where sum(1..n) is a perfect square > 1000
import math

while iterations < MAX_ITERATIONS:
    iterations += 1
    total = n * (n + 1) // 2
    root = int(math.sqrt(total))
    if total > 1000 and root * root == total:
        print(f"n={n}, sum={total}, sqrt={root} (found in {iterations} iterations)")
        break
    n += 1
else:
    print(f"No solution found in {MAX_ITERATIONS} iterations")

# =========================================================
# 📝 EXAMPLE 6: While Loop with Data Processing
# =========================================================
print("\n=== Data Processing ===")

def process_queue(tasks):
    """Process tasks from a queue until empty."""
    queue = list(tasks)
    completed = []
    failed = []
    
    while queue:
        task = queue.pop(0)
        name, priority = task
        
        if priority < 1:
            failed.append(f"{name} (invalid priority)")
            continue
        
        completed.append(f"✅ {name} (priority {priority})")
    
    return completed, failed

tasks = [
    ("Send email", 3),
    ("Backup DB", 5),
    ("Invalid task", 0),
    ("Deploy app", 4),
    ("Clean logs", 1),
]

done, errors = process_queue(tasks)
print("Completed:")
for t in done:
    print(f"  {t}")
print("Failed:")
for t in errors:
    print(f"  ❌ {t}")


# =========================================================
# ✏️  EXERCISE (Complete in exercise_while_loops.py):
# =========================================================
"""
1. Build a number guessing game with limited attempts
2. Implement Newton's method for square root
3. Create a password attempt limiter with lockout
"""

# =========================================================
# 📋 ASSIGNMENT:
# =========================================================
"""
BUILD: ATM Simulator

Create a while-loop-based ATM that:
  - Starts with a balance of $1000
  - Menu: Check balance, Deposit, Withdraw, Transfer, Exit
  - Validates all amounts (positive, sufficient funds)
  - Tracks transaction history
  - Locks after 3 wrong PIN attempts
  - Prints receipt summary on exit
"""

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. while runs as long as condition is True
2. break exits immediately; continue skips to next check
3. while-else runs only when condition becomes False
4. Always ensure the loop condition CAN become False
5. Use safety counters to prevent infinite loops
6. Input validation is a classic while-loop use case
7. Many algorithms (GCD, binary search) use while loops
"""

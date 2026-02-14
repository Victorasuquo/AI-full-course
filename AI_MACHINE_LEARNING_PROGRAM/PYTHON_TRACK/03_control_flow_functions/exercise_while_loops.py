"""
===========================================================
✏️  EXERCISE 3.3: WHILE LOOPS
===========================================================
Complete each task. Run the file to test your solutions.
===========================================================
"""

# =========================================================
# TASK 1: Number Guessing Game
# =========================================================
"""
Implement a number guessing game:
  - Secret number is provided (no random)
  - Player gets max_attempts tries
  - After each guess, give hint: "too high" or "too low"
  - Track all guesses made
  - Return: (won: bool, attempts_used: int, guesses: list)

Expected:
  guess_game(50, [75, 25, 50], 5)
    → (True, 3, [75, 25, 50])
  guess_game(50, [10, 20, 30], 3)
    → (False, 3, [10, 20, 30])
"""

def guess_game(secret, player_guesses, max_attempts):
    """Simulate a guessing game with pre-defined guesses."""
    # YOUR CODE HERE
    pass

# Test
print("=== Task 1: Guessing Game ===")
gg_tests = [
    (50, [75, 25, 50], 5),
    (50, [10, 20, 30], 3),
    (42, [42], 10),
    (80, [50, 70, 90, 80], 4),
]
gg_expected = [
    (True, 3, [75, 25, 50]),
    (False, 3, [10, 20, 30]),
    (True, 1, [42]),
    (True, 4, [50, 70, 90, 80]),
]
for args, exp in zip(gg_tests, gg_expected):
    result = guess_game(*args)
    status = "✅" if result == exp else "❌"
    print(f"  {status} guess_game({args[0]}, ...) = {result}")


# =========================================================
# TASK 2: Newton's Square Root Method
# =========================================================
"""
Implement Newton's method for approximating square root:
  1. Start with guess = n / 2
  2. Improve: guess = (guess + n / guess) / 2
  3. Stop when |guess² - n| < tolerance
  4. Also stop after max_iterations (safety)

Return: (approximation, iterations_used)

Expected:
  newton_sqrt(25, 0.0001)  → (~5.0, small iterations)
  newton_sqrt(2, 0.0001)   → (~1.4142, small iterations)
"""

def newton_sqrt(n, tolerance=0.0001, max_iterations=100):
    # YOUR CODE HERE
    pass

# Test
print("\n=== Task 2: Newton's Square Root ===")
import math
sqrt_tests = [25, 2, 144, 0.5, 10000]
for n in sqrt_tests:
    result = newton_sqrt(n)
    if result:
        approx, iters = result
        actual = math.sqrt(n)
        error = abs(approx - actual)
        status = "✅" if error < 0.001 else "❌"
        print(f"  {status} sqrt({n}) ≈ {approx:.6f} (actual: {actual:.6f}, "
              f"error: {error:.8f}, {iters} iterations)")


# =========================================================
# TASK 3: Digit Sum Reducer
# =========================================================
"""
Repeatedly sum the digits of a number until you get a single digit.
Also known as "digital root".

Examples:
  reduce_digits(9875) → 9+8+7+5 = 29 → 2+9 = 11 → 1+1 = 2
  Return: (final_digit, steps: list of intermediate sums)

Expected:
  reduce_digits(9875) → (2, [29, 11, 2])
  reduce_digits(5)    → (5, [])
  reduce_digits(999)  → (9, [27, 9])
"""

def reduce_digits(n):
    # YOUR CODE HERE
    pass

# Test
print("\n=== Task 3: Digit Reducer ===")
dr_tests = [(9875, (2, [29, 11, 2])), (5, (5, [])),
            (999, (9, [27, 9])), (12345, (6, [15, 6]))]
for n, exp in dr_tests:
    result = reduce_digits(n)
    status = "✅" if result == exp else "❌"
    print(f"  {status} reduce_digits({n}) = {result} (expected {exp})")


# =========================================================
# TASK 4: Stack Calculator (RPN)
# =========================================================
"""
Implement a Reverse Polish Notation calculator using a while loop.
Process tokens left to right:
  - Number → push to stack
  - Operator (+, -, *, /) → pop two, compute, push result

Input: string like "3 4 + 2 *"  → (3+4)*2 = 14
Return: final result (float)

Expected:
  rpn_calc("3 4 +")       → 7.0
  rpn_calc("3 4 + 2 *")   → 14.0
  rpn_calc("5 1 2 + 4 * + 3 -") → 14.0
"""

def rpn_calc(expression):
    # YOUR CODE HERE
    pass

# Test
print("\n=== Task 4: RPN Calculator ===")
rpn_tests = [
    ("3 4 +", 7.0),
    ("3 4 + 2 *", 14.0),
    ("5 1 2 + 4 * + 3 -", 14.0),
    ("10 2 /", 5.0),
    ("15 7 1 1 + - / 3 * 2 1 1 + + -", 5.0),
]
for expr, exp in rpn_tests:
    result = rpn_calc(expr)
    status = "✅" if result == exp else "❌"
    print(f"  {status} rpn('{expr}') = {result} (expected {exp})")


# =========================================================
# TASK 5: Sequence Detector
# =========================================================
"""
Given a list of numbers, find the longest increasing
subsequence that is CONTIGUOUS (consecutive elements).

Use a while loop to scan through the list.

Return: (start_index, length, subsequence)

Expected:
  longest_increasing([1,3,5,2,4,6,8,1])
    → (3, 4, [2, 4, 6, 8])
  longest_increasing([5,4,3,2,1])
    → (0, 1, [5])  # each element is length 1
"""

def longest_increasing(numbers):
    # YOUR CODE HERE
    pass

# Test
print("\n=== Task 5: Longest Increasing ===")
li_tests = [
    ([1,3,5,2,4,6,8,1], (3, 4, [2,4,6,8])),
    ([5,4,3,2,1], (0, 1, [5])),
    ([1,2,3,4,5], (0, 5, [1,2,3,4,5])),
    ([1,3,2,4,3,5,4,6], (0, 2, [1,3])),
]
for nums, exp in li_tests:
    result = longest_increasing(nums)
    status = "✅" if result == exp else "❌"
    print(f"  {status} longest_increasing({nums[:5]}...) = {result}")


# =========================================================
# 🧪 TEST YOURSELF — Run this file!
# =========================================================
print("\n" + "=" * 50)
print("Review the ✅ and ❌ above to check your work!")
print("=" * 50)

# =========================================================
# 📤 SUBMISSION: Save and submit this file.
# =========================================================

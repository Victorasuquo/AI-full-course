"""
===========================================================
🏗️ PROJECT 1: SIMPLE CLI CALCULATOR
===========================================================
Week 1 | Final Project
Difficulty: ⭐⭐ (Beginner+)
Estimated Time: 60-90 minutes
===========================================================

📋 REQUIREMENTS:
    Build a command-line calculator that:
    1. Displays a menu of operations
    2. Supports: +, -, *, /, //, %, ** (power)
    3. Validates user input (handle non-numbers)
    4. Handles division by zero gracefully
    5. Loops until user types "exit" or "quit"
    6. Uses separate functions for each operation
    7. Shows a history of calculations
    8. Formats results to 4 decimal places

📌 STRUCTURE:
    - display_menu()    → Show the operation menu
    - get_numbers()     → Get and validate two numbers
    - add(a, b)         → Return a + b
    - subtract(a, b)    → Return a - b
    - multiply(a, b)    → Return a * b
    - divide(a, b)      → Return a / b (handle zero!)
    - floor_divide(a, b)→ Return a // b
    - modulo(a, b)      → Return a % b
    - power(a, b)       → Return a ** b
    - main()            → Main program loop

📌 EXPECTED INTERACTION:
    ══════════════════════════════════════
     🧮 PYTHON CLI CALCULATOR
    ══════════════════════════════════════
     [1] Addition (+)
     [2] Subtraction (-)
     [3] Multiplication (×)
     [4] Division (÷)
     [5] Floor Division (//)
     [6] Modulo (%)
     [7] Power (**)
     [8] View History
     [0] Exit
    ══════════════════════════════════════
    Choose operation (0-8): 1
    Enter first number: 15
    Enter second number: 7.5
    ✅ 15.0 + 7.5 = 22.5000
    
    Choose operation (0-8): 4
    Enter first number: 10
    Enter second number: 0
    ⚠️ Error: Cannot divide by zero!

    Choose operation (0-8): 0
    👋 Goodbye! You performed 2 calculations.

📌 YOUR IMPLEMENTATION BELOW:
===========================================================
"""
import math


# ─────────────────────────────────────────────────────────
# STEP 1: Define operation functions
# ─────────────────────────────────────────────────────────

def add(a, b):
    """Return the sum of a and b."""
    # YOUR CODE HERE
    pass


def subtract(a, b):
    """Return the difference of a and b."""
    # YOUR CODE HERE
    pass


def multiply(a, b):
    """Return the product of a and b."""
    # YOUR CODE HERE
    pass


def divide(a, b):
    """
    Return the quotient of a and b.
    Handle division by zero gracefully.
    """
    # YOUR CODE HERE
    pass


def floor_divide(a, b):
    """Return the floor division of a and b."""
    # YOUR CODE HERE
    pass


def modulo(a, b):
    """Return the remainder of a divided by b."""
    # YOUR CODE HERE
    pass


def power(a, b):
    """Return a raised to the power of b."""
    # YOUR CODE HERE
    pass


# ─────────────────────────────────────────────────────────
# STEP 2: Display menu function
# ─────────────────────────────────────────────────────────

def display_menu():
    """Display the calculator menu."""
    # YOUR CODE HERE — print the menu shown above
    pass


# ─────────────────────────────────────────────────────────
# STEP 3: Get and validate numbers from user
# ─────────────────────────────────────────────────────────

def get_numbers():
    """
    Ask user for two numbers.
    Keep asking until valid numbers are entered.

    Returns:
        tuple: (num1, num2) as floats
    """
    # YOUR CODE HERE
    # Hint: Use try/except to handle ValueError
    pass


# ─────────────────────────────────────────────────────────
# STEP 4: Main program loop
# ─────────────────────────────────────────────────────────

def main():
    """Main calculator loop."""
    history = []  # Store calculation history
    
    print("══════════════════════════════════════")
    print(" 🧮 PYTHON CLI CALCULATOR")
    print("══════════════════════════════════════")
    
    # YOUR CODE HERE
    # 1. Show menu
    # 2. Get user choice
    # 3. If choice is 0, exit with goodbye message
    # 4. If choice is 8, show history
    # 5. Otherwise, get numbers and perform calculation
    # 6. Add result to history
    # 7. Loop back to step 1
    
    pass


# ─────────────────────────────────────────────────────────
# STEP 5: Run the program
# ─────────────────────────────────────────────────────────

if __name__ == "__main__":
    main()


# ─────────────────────────────────────────────────────────
# 🧪 TEST SCENARIOS (verify these work):
# ─────────────────────────────────────────────────────────
"""
Test 1: Basic addition      → 15 + 7.5 = 22.5000
Test 2: Division by zero    → 10 / 0 = Error message
Test 3: Large exponent      → 2 ** 32 = 4294967296.0000
Test 4: Negative modulo     → -17 % 5 = 3.0000
Test 5: Invalid input       → "abc" → "Please enter a valid number"
Test 6: History shows all   → List of all past calculations
Test 7: Exit message        → Shows total calculation count
"""

# ─────────────────────────────────────────────────────────
# 🌟 BONUS CHALLENGES:
# ─────────────────────────────────────────────────────────
"""
1. Add square root (single number input)
2. Add factorial (single number input)
3. Save history to a file (history.txt)
4. Add color to output (use ANSI escape codes)
5. Support chained operations (use previous result)
"""

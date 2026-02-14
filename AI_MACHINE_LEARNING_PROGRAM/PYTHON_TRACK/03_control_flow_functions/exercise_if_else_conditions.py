"""
===========================================================
✏️  EXERCISE 3.1: IF/ELSE CONDITIONS
===========================================================
Complete each task. Run the file to test your solutions.
===========================================================
"""

# =========================================================
# TASK 1: Movie Ticket Pricing
# =========================================================
"""
Calculate ticket price based on:
  - Age < 5:       Free
  - Age 5-12:      $8
  - Age 13-17:     $10
  - Age 18-64:     $15
  - Age 65+:       $10
  - 3D movie:      +$3 surcharge
  - Matinee (before 5pm): 20% discount (applied AFTER surcharge)
  
Expected Output:
  ticket_price(4, False, False)  → 0.0
  ticket_price(25, True, True)   → 14.4  (15+3=18, 18*0.8=14.4)
  ticket_price(70, False, True)  → 8.0   (10*0.8=8.0)
"""

def ticket_price(age, is_3d, is_matinee):
    # YOUR CODE HERE
    pass

# Test
print("=== Task 1: Movie Tickets ===")
tests = [(4, False, False), (10, True, False), (15, False, True),
         (25, True, True), (70, False, True)]
expected = [0.0, 11, 8.0, 14.4, 8.0]
for (a, d, m), exp in zip(tests, expected):
    result = ticket_price(a, d, m)
    status = "✅" if result == exp else "❌"
    print(f"  {status} ticket_price({a}, {d}, {m}) = {result} (expected {exp})")


# =========================================================
# TASK 2: Triangle Classifier
# =========================================================
"""
Given three side lengths, classify the triangle:
  - "invalid"      if any side <= 0 or triangle inequality fails
  - "equilateral"  if all sides equal
  - "isosceles"    if exactly two sides equal
  - "scalene"      if all sides different
Also add:
  - "right"        if it's a right triangle (a²+b²=c²)

Return: ("equilateral",) or ("scalene", "right") etc.

Expected Output:
  classify_triangle(3, 3, 3)  → ("equilateral",)
  classify_triangle(3, 4, 5)  → ("scalene", "right")
  classify_triangle(1, 1, 10) → ("invalid",)
"""

def classify_triangle(a, b, c):
    # YOUR CODE HERE
    pass

# Test
print("\n=== Task 2: Triangle Classifier ===")
tri_tests = [(3,3,3), (3,4,5), (5,5,3), (1,1,10), (0,3,4), (7,8,9)]
tri_expected = [("equilateral",), ("scalene","right"), ("isosceles",),
                ("invalid",), ("invalid",), ("scalene",)]
for (a,b,c), exp in zip(tri_tests, tri_expected):
    result = classify_triangle(a, b, c)
    status = "✅" if result == exp else "❌"
    print(f"  {status} classify({a},{b},{c}) = {result} (expected {exp})")


# =========================================================
# TASK 3: Leap Year Checker
# =========================================================
"""
A year is a leap year if:
  - Divisible by 4 AND
  - NOT divisible by 100, UNLESS also divisible by 400

Expected Output:
  is_leap_year(2000) → True   (div by 400)
  is_leap_year(1900) → False  (div by 100 but not 400)
  is_leap_year(2024) → True   (div by 4, not by 100)
  is_leap_year(2023) → False  (not div by 4)
"""

def is_leap_year(year):
    # YOUR CODE HERE
    pass

# Test
print("\n=== Task 3: Leap Year ===")
leap_tests = [2000, 1900, 2024, 2023, 1600, 1700]
leap_expected = [True, False, True, False, True, False]
for y, exp in zip(leap_tests, leap_expected):
    result = is_leap_year(y)
    status = "✅" if result == exp else "❌"
    print(f"  {status} is_leap_year({y}) = {result} (expected {exp})")


# =========================================================
# TASK 4: Grade Calculator with Weighted Categories
# =========================================================
"""
Calculate final grade from weighted categories:
  - Homework:  20%
  - Quizzes:   20%
  - Midterm:   25%
  - Final:     35%

Then assign letter grade:
  90+ → A, 80+ → B, 70+ → C, 60+ → D, below 60 → F
  
Add '+' if within top 3 of range (e.g., 87-89 → B+)
Add '-' if within bottom 3 of range (e.g., 80-82 → B-)
Exception: A+ doesn't exist (just A), F has no +/-

Expected:
  calculate_grade(95, 88, 92, 90) → ('A', 91.1)
  calculate_grade(75, 68, 70, 65) → ('D+', 68.75)
"""

def calculate_grade(homework, quizzes, midterm, final):
    # YOUR CODE HERE
    pass

# Test
print("\n=== Task 4: Grade Calculator ===")
grade_tests = [(95,88,92,90), (75,68,70,65), (85,85,85,85), (55,60,58,50)]
grade_expected = [("A", 91.1), ("D+", 68.75), ("B", 85.0), ("F", 55.05)]
for scores, exp in zip(grade_tests, grade_expected):
    result = calculate_grade(*scores)
    status = "✅" if result == exp else "❌"
    print(f"  {status} grade{scores} = {result} (expected {exp})")


# =========================================================
# TASK 5: Rock-Paper-Scissors-Lizard-Spock
# =========================================================
"""
Extended RPS rules:
  Scissors cuts Paper, Paper covers Rock, Rock crushes Lizard,
  Lizard poisons Spock, Spock smashes Scissors, Scissors decapitates Lizard,
  Lizard eats Paper, Paper disproves Spock, Spock vaporizes Rock,
  Rock crushes Scissors.

Input: two choices (lowercase strings)
Return: "Player 1 wins", "Player 2 wins", or "Tie"
       Return "Invalid" if either choice is not valid.

Expected:
  rpsls("rock", "scissors")  → "Player 1 wins"
  rpsls("spock", "rock")     → "Player 1 wins"
  rpsls("paper", "paper")    → "Tie"
"""

def rpsls(p1, p2):
    # YOUR CODE HERE
    pass

# Test
print("\n=== Task 5: RPSLS ===")
rpsls_tests = [("rock","scissors"), ("spock","rock"), ("paper","paper"),
               ("lizard","spock"), ("scissors","paper"), ("invalid","rock")]
rpsls_expected = ["Player 1 wins", "Player 1 wins", "Tie",
                  "Player 1 wins", "Player 1 wins", "Invalid"]
for (p1,p2), exp in zip(rpsls_tests, rpsls_expected):
    result = rpsls(p1, p2)
    status = "✅" if result == exp else "❌"
    print(f"  {status} rpsls('{p1}','{p2}') = '{result}' (expected '{exp}')")


# =========================================================
# 🧪 TEST YOURSELF — Run this file!
# =========================================================
print("\n" + "=" * 50)
print("Review the ✅ and ❌ above to check your work!")
print("=" * 50)

# =========================================================
# 📤 SUBMISSION: Save and submit this file.
# =========================================================

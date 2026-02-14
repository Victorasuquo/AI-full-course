"""
===========================================================
✏️  EXERCISE 3.4: FOR LOOPS & ITERATION
===========================================================
Complete each task. Run the file to test your solutions.
===========================================================
"""

# =========================================================
# TASK 1: Gradebook Analyzer
# =========================================================
"""
Given a dictionary of students and their grades, compute:
  1. Each student's average
  2. Class average
  3. Highest and lowest performers
  4. Grade distribution (how many A, B, C, D, F)

Return a dict with keys: "averages", "class_avg", "top", "bottom", "distribution"

Grading: 90+=A, 80+=B, 70+=C, 60+=D, <60=F

Expected (partial):
  analyze_grades(data)["class_avg"] → 82.5 (approx)
"""

gradebook = {
    "Alice": [95, 88, 92, 90],
    "Bob": [72, 68, 75, 80],
    "Charlie": [88, 92, 85, 90],
    "Diana": [60, 55, 62, 58],
    "Eve": [98, 95, 97, 100],
}

def analyze_grades(grades):
    # YOUR CODE HERE
    pass

# Test
print("=== Task 1: Gradebook ===")
result = analyze_grades(gradebook)
if result:
    print(f"  Averages: {result.get('averages', 'N/A')}")
    print(f"  Class avg: {result.get('class_avg', 'N/A')}")
    print(f"  Top: {result.get('top', 'N/A')}")
    print(f"  Bottom: {result.get('bottom', 'N/A')}")
    print(f"  Distribution: {result.get('distribution', 'N/A')}")


# =========================================================
# TASK 2: ASCII Art Patterns
# =========================================================
"""
Create these patterns using nested for loops.
Each function returns a STRING (not prints).

a) Pyramid(5):
        *
       ***
      *****
     *******
    *********

b) Hollow Box(5, 10):
    **********
    *        *
    *        *
    *        *
    **********

c) Number Spiral(4):
    1  2  3  4
    12 13 14 5
    11 16 15 6
    10 9  8  7
"""

def pyramid(n):
    # YOUR CODE HERE — return string
    pass

def hollow_box(rows, cols):
    # YOUR CODE HERE — return string
    pass

# Test
print("\n=== Task 2: ASCII Art ===")
print("Pyramid(5):")
p = pyramid(5)
if p:
    print(p)

print("Hollow Box(5, 10):")
b = hollow_box(5, 10)
if b:
    print(b)


# =========================================================
# TASK 3: Matrix Operations
# =========================================================
"""
Implement these matrix operations using nested for loops.
Matrices are represented as list of lists.

a) matrix_add(A, B) → element-wise addition
b) matrix_multiply(A, B) → standard matrix multiplication
c) matrix_transpose(A) → swap rows and columns

Expected:
  matrix_add([[1,2],[3,4]], [[5,6],[7,8]]) → [[6,8],[10,12]]
"""

def matrix_add(A, B):
    # YOUR CODE HERE
    pass

def matrix_multiply(A, B):
    # YOUR CODE HERE
    pass

def matrix_transpose(A):
    # YOUR CODE HERE
    pass

# Test
print("\n=== Task 3: Matrix Operations ===")
A = [[1, 2, 3], [4, 5, 6]]
B = [[7, 8, 9], [10, 11, 12]]

print(f"A = {A}")
print(f"B = {B}")
r_add = matrix_add(A, B)
print(f"A + B = {r_add}")
exp_add = [[8, 10, 12], [14, 16, 18]]
print(f"  {'✅' if r_add == exp_add else '❌'} Expected {exp_add}")

C = [[1, 2], [3, 4], [5, 6]]
r_mul = matrix_multiply(A, C)
print(f"\nA × C = {r_mul}")
exp_mul = [[22, 28], [49, 64]]
print(f"  {'✅' if r_mul == exp_mul else '❌'} Expected {exp_mul}")

r_trans = matrix_transpose(A)
print(f"\nA^T = {r_trans}")
exp_trans = [[1, 4], [2, 5], [3, 6]]
print(f"  {'✅' if r_trans == exp_trans else '❌'} Expected {exp_trans}")


# =========================================================
# TASK 4: Caesar Cipher
# =========================================================
"""
Implement Caesar cipher encryption and decryption using for loops.
  - Shift each letter by 'shift' positions in the alphabet
  - Wrap around: z + 1 = a
  - Preserve case: A stays uppercase, a stays lowercase
  - Non-alpha characters unchanged

def caesar_encrypt(text, shift) → encrypted text
def caesar_decrypt(text, shift) → decrypted text

Expected:
  caesar_encrypt("Hello World!", 3)  → "Khoor Zruog!"
  caesar_decrypt("Khoor Zruog!", 3)  → "Hello World!"
"""

def caesar_encrypt(text, shift):
    # YOUR CODE HERE
    pass

def caesar_decrypt(text, shift):
    # YOUR CODE HERE
    pass

# Test
print("\n=== Task 4: Caesar Cipher ===")
c_tests = [
    ("Hello World!", 3, "Khoor Zruog!"),
    ("abc XYZ", 1, "bcd YZA"),
    ("Python 3.12!", 13, "Clguba 3.12!"),
]
for plain, shift, expected in c_tests:
    encrypted = caesar_encrypt(plain, shift)
    decrypted = caesar_decrypt(expected, shift)
    e_status = "✅" if encrypted == expected else "❌"
    d_status = "✅" if decrypted == plain else "❌"
    print(f"  {e_status} encrypt('{plain}', {shift}) = '{encrypted}'")
    print(f"  {d_status} decrypt('{expected}', {shift}) = '{decrypted}'")


# =========================================================
# TASK 5: Data Pipeline with Iteration
# =========================================================
"""
Process a list of sales records through a pipeline:
  1. Filter out records with amount <= 0
  2. Apply 10% tax to each record
  3. Group by category
  4. Calculate total per category
  5. Sort categories by total (descending)

Sales record: {"item": str, "category": str, "amount": float}

Return: list of (category, total) tuples, sorted by total descending

Expected (approx):
  process_sales(data) → [("Electronics", 770.0), ("Books", 71.5), ...]
"""

sales_data = [
    {"item": "Laptop", "category": "Electronics", "amount": 500},
    {"item": "Mouse", "category": "Electronics", "amount": 25},
    {"item": "Python Book", "category": "Books", "amount": 40},
    {"item": "Refund", "category": "Electronics", "amount": -50},
    {"item": "Desk", "category": "Furniture", "amount": 200},
    {"item": "Chair", "category": "Furniture", "amount": 150},
    {"item": "Novel", "category": "Books", "amount": 15},
    {"item": "Keyboard", "category": "Electronics", "amount": 75},
    {"item": "Bad Record", "category": "Other", "amount": 0},
    {"item": "Lamp", "category": "Furniture", "amount": 45},
]

def process_sales(sales):
    # YOUR CODE HERE
    pass

# Test
print("\n=== Task 5: Sales Pipeline ===")
result = process_sales(sales_data)
if result:
    print("  Category Totals (with 10% tax):")
    for category, total in result:
        print(f"    {category}: ${total:.2f}")


# =========================================================
# 🧪 TEST YOURSELF — Run this file!
# =========================================================
print("\n" + "=" * 50)
print("Review the output above to check your work!")
print("=" * 50)

# =========================================================
# 📤 SUBMISSION: Save and submit this file.
# =========================================================

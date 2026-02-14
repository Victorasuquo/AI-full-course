"""
===========================================================
📘 LESSON 5.1: OOP — INTRO TO CLASSES & OBJECTS
===========================================================
Week 5 | Day 1 | Estimated Time: 50-60 minutes
Level: Intermediate
===========================================================

🎯 LEARNING OBJECTIVES:
    1. Understand OOP concepts (class, object, attribute, method)
    2. Define classes and create objects
    3. Distinguish class vs instance attributes
    4. Use methods to define behavior
    5. Understand self parameter

📚 THEORY:
    CLASS: A blueprint/template for creating objects
    OBJECT: An instance of a class
    ATTRIBUTE: Data stored in an object
    METHOD: Function defined inside a class
    self: Reference to the current instance
===========================================================
"""

# =========================================================
# 📝 EXAMPLE 1: Your First Class
# =========================================================
print("=== First Class ===")

class Dog:
    """A simple Dog class."""
    
    # Class attribute — shared by ALL instances
    species = "Canis familiaris"
    
    def __init__(self, name, breed, age):
        """Initialize a Dog instance."""
        # Instance attributes — unique to each instance
        self.name = name
        self.breed = breed
        self.age = age
    
    def bark(self):
        """Make the dog bark."""
        return f"{self.name} says: Woof! 🐕"
    
    def describe(self):
        """Return a description of the dog."""
        return f"{self.name} is a {self.age}-year-old {self.breed}"

# Create objects (instances)
dog1 = Dog("Rex", "German Shepherd", 5)
dog2 = Dog("Bella", "Golden Retriever", 3)

print(f"Dog 1: {dog1.describe()}")
print(f"Dog 2: {dog2.describe()}")
print(f"Species (shared): {dog1.species}")
print(f"Bark: {dog1.bark()}")

# =========================================================
# 📝 EXAMPLE 2: Attributes in Depth
# =========================================================
print("\n=== Attributes ===")

class Student:
    """Demonstrates class vs instance attributes."""
    
    # Class attributes
    school = "Python Academy"
    student_count = 0
    
    def __init__(self, name, grade):
        # Instance attributes
        self.name = name
        self.grade = grade
        self.courses = []  # Each student gets their own list
        
        # Modify class attribute via the class
        Student.student_count += 1
        self.student_id = Student.student_count
    
    def enroll(self, course):
        self.courses.append(course)
    
    def info(self):
        return (f"[#{self.student_id}] {self.name} "
                f"(Grade {self.grade}) @ {self.school}")

s1 = Student("Alice", 10)
s2 = Student("Bob", 11)

s1.enroll("Math")
s1.enroll("Science")
s2.enroll("English")

print(f"Student 1: {s1.info()}")
print(f"  Courses: {s1.courses}")
print(f"Student 2: {s2.info()}")
print(f"  Courses: {s2.courses}")
print(f"Total students: {Student.student_count}")

# =========================================================
# 📝 EXAMPLE 3: Methods as Behavior
# =========================================================
print("\n=== Methods ===")

class BankAccount:
    """A simple bank account with methods."""
    
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.transactions = []
    
    def deposit(self, amount):
        if amount <= 0:
            return "❌ Amount must be positive"
        self.balance += amount
        self.transactions.append(f"+${amount:.2f}")
        return f"✅ Deposited ${amount:.2f}. Balance: ${self.balance:.2f}"
    
    def withdraw(self, amount):
        if amount <= 0:
            return "❌ Amount must be positive"
        if amount > self.balance:
            return f"❌ Insufficient funds (balance: ${self.balance:.2f})"
        self.balance -= amount
        self.transactions.append(f"-${amount:.2f}")
        return f"✅ Withdrew ${amount:.2f}. Balance: ${self.balance:.2f}"
    
    def get_statement(self):
        lines = [f"Account: {self.owner}", "─" * 30]
        for t in self.transactions:
            lines.append(f"  {t}")
        lines.append(f"  Balance: ${self.balance:.2f}")
        return "\n".join(lines)

acct = BankAccount("Alice", 1000)
print(acct.deposit(500))
print(acct.withdraw(200))
print(acct.withdraw(2000))
print(f"\n{acct.get_statement()}")

# =========================================================
# 📝 EXAMPLE 4: Objects Interacting
# =========================================================
print("\n=== Object Interaction ===")

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price
    
    def __repr__(self):
        return f"Product('{self.name}', ${self.price})"

class ShoppingCart:
    def __init__(self):
        self.items = []
    
    def add(self, product, quantity=1):
        self.items.append({"product": product, "quantity": quantity})
    
    def total(self):
        return sum(item["product"].price * item["quantity"] for item in self.items)
    
    def display(self):
        print("  🛒 Shopping Cart:")
        for item in self.items:
            p = item["product"]
            q = item["quantity"]
            print(f"    {p.name:15s} x{q} = ${p.price * q:.2f}")
        print(f"    {'─' * 30}")
        print(f"    {'Total':15s}     = ${self.total():.2f}")

laptop = Product("Laptop", 999.99)
mouse = Product("Mouse", 29.99)
keyboard = Product("Keyboard", 79.99)

cart = ShoppingCart()
cart.add(laptop)
cart.add(mouse, 2)
cart.add(keyboard)
cart.display()

# =========================================================
# 📝 EXAMPLE 5: Common Mistakes
# =========================================================
print("\n=== Common Mistakes ===")

# ❌ Mistake: Mutable class attribute shared by all instances
class BadList:
    items = []  # SHARED by all instances!

b1 = BadList()
b2 = BadList()
b1.items.append("hello")
print(f"b2.items (shared!): {b2.items}")  # ["hello"] — unexpected!

# ✅ Fix: Use instance attributes in __init__
class GoodList:
    def __init__(self):
        self.items = []  # Each instance gets its own list

g1 = GoodList()
g2 = GoodList()
g1.items.append("hello")
print(f"g2.items (isolated): {g2.items}")  # [] — correct!


# =========================================================
# ✏️  EXERCISE: exercise_oop_intro_classes_objects.py
# =========================================================

# =========================================================
# 📋 ASSIGNMENT:
# =========================================================
"""
BUILD: Library Book System

Classes:
  - Book(title, author, isbn, copies)
  - Library(name)
    - add_book(book)
    - checkout(isbn) → decrease copies
    - return_book(isbn) → increase copies
    - search(query) → find books by title/author
    - available_books() → books with copies > 0
"""

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. Classes are blueprints; objects are instances
2. __init__ initializes instance attributes
3. self refers to the current instance
4. Class attributes are shared; instance attributes are unique
5. Methods define behavior for objects
6. Objects can interact with each other
7. Avoid mutable class attributes (use __init__ instead)
"""

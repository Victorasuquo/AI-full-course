"""
===========================================================
✏️  EXERCISE 5.5: INHERITANCE & POLYMORPHISM
===========================================================
Week 5 | Practice | 5 Tasks
Ref: oop_inheritance_and_polymorphism.py
===========================================================
"""

# ─────────────────────────────────────────────
# TASK 1 — Shape Hierarchy
# ─────────────────────────────────────────────
# Create an abstract Shape hierarchy:
#   Shape (ABC):
#     - @abstractmethod area(), perimeter()
#     - describe(): f"{name}: area={area:.2f}, perimeter={perimeter:.2f}"
#
#   Circle(Shape): radius → area=πr², perimeter=2πr
#   Square(Shape): side → area=s², perimeter=4s
#   RightTriangle(Shape): a, b → area=ab/2, perimeter=a+b+√(a²+b²)
#
# Expected Output:
#   Circle: area=78.54, perimeter=31.42
#   Square: area=25.00, perimeter=20.00
#   RightTriangle: area=6.00, perimeter=12.00
# ─────────────────────────────────────────────

from abc import ABC, abstractmethod
import math

# YOUR CODE HERE


# ── Test ──
try:
    shapes = [Circle(5), Square(5), RightTriangle(3, 4)]
    for s in shapes:
        print(f"  {s.describe()}")
    
    assert abs(shapes[0].area() - 78.54) < 0.1
    assert abs(shapes[1].perimeter() - 20.0) < 0.01
    assert abs(shapes[2].area() - 6.0) < 0.01
    assert abs(shapes[2].perimeter() - 12.0) < 0.01
    
    try:
        Shape()
        assert False, "Should not instantiate abstract class"
    except TypeError:
        pass
    
    print("✅ Task 1 passed!")
except Exception as e:
    print(f"❌ Task 1 failed: {e}")


# ─────────────────────────────────────────────
# TASK 2 — Employee Hierarchy
# ─────────────────────────────────────────────
# Create:
#   Employee(ABC): name, emp_id
#     - @abstractmethod calculate_pay()
#     - __str__: f"{name} (ID: {emp_id})"
#
#   SalariedEmployee(Employee): annual_salary
#     - calculate_pay(): annual_salary / 12
#
#   HourlyEmployee(Employee): hourly_rate, hours_worked
#     - calculate_pay(): rate * hours (1.5× for hours > 40)
#
#   CommissionEmployee(SalariedEmployee): sales, commission_rate
#     - calculate_pay(): base pay + sales * commission_rate
#
# Expected Output:
#   Alice salary: $6250.00
#   Bob hourly (45h): $1075.00
#   Carol commission: $7750.00
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    alice = SalariedEmployee("Alice", "E001", 75000)
    bob = HourlyEmployee("Bob", "E002", 25, 45)
    carol = CommissionEmployee("Carol", "E003", 60000, 50000, 0.05)
    
    assert abs(alice.calculate_pay() - 6250.0) < 0.01
    # 40*25 + 5*37.5 = 1000 + 187.5 = 1187.5
    assert abs(bob.calculate_pay() - 1187.5) < 0.01
    # 60000/12 + 50000*0.05 = 5000 + 2500 = 7500
    assert abs(carol.calculate_pay() - 7500.0) < 0.01
    
    print("✅ Task 2 passed!")
except Exception as e:
    print(f"❌ Task 2 failed: {e}")


# ─────────────────────────────────────────────
# TASK 3 — Mixin Classes
# ─────────────────────────────────────────────
# Create these mixins:
#   TimestampMixin:
#     - created_at: auto-set in __init_subclass__ or init
#     - updated_at: auto-set on any setter change
#     - age_seconds(): seconds since creation
#
#   JsonMixin:
#     - to_dict(): returns __dict__ (exclude _ prefixed)
#     - to_json(): returns JSON string
#     - @classmethod from_dict(d): creates instance
#
# Create a Note class using both mixins:
#   Note(TimestampMixin, JsonMixin):
#     - __init__(title, content)
#     - update_content(new_content): updates + timestamp
#
# Expected Output:
#   Note: "Shopping List"
#   JSON: {"title": "Shopping List", "content": "..."}
# ─────────────────────────────────────────────

import json
from datetime import datetime

# YOUR CODE HERE


# ── Test ──
try:
    note = Note("Shopping List", "Buy milk and eggs")
    assert note.title == "Shopping List"
    assert note.content == "Buy milk and eggs"
    assert hasattr(note, 'created_at')
    
    d = note.to_dict()
    assert "title" in d
    assert "content" in d
    
    json_str = note.to_json()
    assert "Shopping List" in json_str
    
    note.update_content("Buy milk, eggs, and bread")
    assert note.content == "Buy milk, eggs, and bread"
    
    print("✅ Task 3 passed!")
except Exception as e:
    print(f"❌ Task 3 failed: {e}")


# ─────────────────────────────────────────────
# TASK 4 — Notification System (Polymorphism)
# ─────────────────────────────────────────────
# Create:
#   Notification(ABC):
#     - __init__(recipient, message)
#     - @abstractmethod send(): returns delivery string
#     - log(): returns f"[{type}] To: {recipient} — {message}"
#
#   EmailNotification(Notification): has 'subject' attr
#     - send(): "📧 Email sent to {recipient}: {subject}"
#
#   SMSNotification(Notification): has 'phone' attr
#     - send(): "📱 SMS sent to {phone}: {message[:50]}"
#
#   PushNotification(Notification): has 'device_id' attr
#     - send(): "🔔 Push sent to device {device_id}"
#
# Create send_all(notifications) that sends each one.
#
# Expected Output:
#   📧 Email sent to alice@test.com: Hello
#   📱 SMS sent to 555-1234: Meeting at 3pm
#   🔔 Push sent to device DEV001
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    notifications = [
        EmailNotification("alice@test.com", "Meeting reminder", "Hello"),
        SMSNotification("bob", "Meeting at 3pm", "555-1234"),
        PushNotification("carol", "New update", "DEV001"),
    ]
    
    results = send_all(notifications)
    assert len(results) == 3
    assert "Email" in results[0]
    assert "SMS" in results[1]
    assert "Push" in results[2]
    
    print("✅ Task 4 passed!")
except Exception as e:
    print(f"❌ Task 4 failed: {e}")


# ─────────────────────────────────────────────
# TASK 5 — Zoo Management (Comprehensive)
# ─────────────────────────────────────────────
# Build a mini zoo system:
#
#   Animal(ABC):
#     - name, species, age
#     - @abstractmethod speak()
#     - @abstractmethod diet()  → "herbivore"/"carnivore"/"omnivore"
#     - info(): f"{name} ({species}), age {age}"
#
#   Mammal(Animal): warm_blooded=True, fur_color
#   Bird(Animal): can_fly, wingspan
#   Reptile(Animal): is_venomous
#
#   Concrete classes (at least one of each):
#     Lion(Mammal), Parrot(Bird), Snake(Reptile)
#
#   Zoo class:
#     - add_animal(animal)
#     - animals_by_type(type_class): returns list
#     - feeding_schedule(): groups by diet type
#     - roll_call(): each animal speaks
#     - __len__: number of animals
#
# Expected Output:
#   🦁 Simba says: ROAR!
#   🦜 Polly says: Squawk!
#   🐍 Nagini says: Hisss!
#   Feeding: herbivore: [], carnivore: [Simba, Nagini], ...
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    zoo = Zoo()
    lion = Lion("Simba", 5, "golden")
    parrot = Parrot("Polly", 3, True, 0.3)
    snake = Snake("Nagini", 7, True)
    
    zoo.add_animal(lion)
    zoo.add_animal(parrot)
    zoo.add_animal(snake)
    
    assert len(zoo) == 3
    assert len(zoo.animals_by_type(Mammal)) == 1
    assert len(zoo.animals_by_type(Bird)) == 1
    
    schedule = zoo.feeding_schedule()
    assert isinstance(schedule, dict)
    
    calls = zoo.roll_call()
    assert len(calls) == 3
    
    print("✅ Task 5 passed!")
except Exception as e:
    print(f"❌ Task 5 failed: {e}")

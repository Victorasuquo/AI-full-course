"""
===========================================================
📘 LESSON 5.5: INHERITANCE & POLYMORPHISM
===========================================================
Week 5 | Day 2 | Estimated Time: 50-60 minutes
Level: Intermediate
===========================================================

🎯 LEARNING OBJECTIVES:
    1. Master single and multi-level inheritance
    2. Use super() correctly with MRO
    3. Override methods and extend behaviour
    4. Understand polymorphism and duck typing
    5. Create abstract base classes with abc
    6. Understand multiple inheritance and mixins

📚 THEORY:
    INHERITANCE TYPES:
    ─────────────────────────────────────────────
    Single       → Child inherits one Parent
    Multi-level  → Grandparent → Parent → Child
    Multiple     → Child inherits two+ Parents
    Mixin        → Utility class for mix-in behaviour
    
    POLYMORPHISM:
    ─────────────────────────────────────────────
    Override     → Same method name, different logic
    Duck typing  → "If it quacks like a duck…"
    ABC          → Abstract base class enforces interface
===========================================================
"""

# =========================================================
# 📝 EXAMPLE 1: Single Inheritance & super()
# =========================================================
print("=== Single Inheritance ===")

class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species
    
    def speak(self):
        return f"{self.name} makes a sound"
    
    def info(self):
        return f"{self.name} ({self.species})"
    
    def __repr__(self):
        return f"Animal('{self.name}', '{self.species}')"

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name, "Canine")
        self.breed = breed
        self.tricks = []
    
    def speak(self):          # Override
        return f"{self.name} says Woof!"
    
    def learn_trick(self, trick):
        self.tricks.append(trick)
    
    def show_tricks(self):
        if self.tricks:
            return f"{self.name} knows: {', '.join(self.tricks)}"
        return f"{self.name} has no tricks yet"

class Cat(Animal):
    def __init__(self, name, indoor=True):
        super().__init__(name, "Feline")
        self.indoor = indoor
    
    def speak(self):
        return f"{self.name} says Meow!"
    
    def status(self):
        return "indoor" if self.indoor else "outdoor"

dog = Dog("Rex", "German Shepherd")
cat = Cat("Whiskers")

print(dog.info())          # Inherited
print(dog.speak())         # Overridden
dog.learn_trick("shake")
dog.learn_trick("roll over")
print(dog.show_tricks())

print(cat.info())
print(cat.speak())
print(f"Cat is {cat.status()}")

# isinstance / issubclass
print(f"\nRex is Animal? {isinstance(dog, Animal)}")
print(f"Dog subclass of Animal? {issubclass(Dog, Animal)}")

# =========================================================
# 📝 EXAMPLE 2: Polymorphism
# =========================================================
print("\n=== Polymorphism ===")

animals = [Dog("Buddy", "Lab"), Cat("Luna"), Dog("Max", "Poodle"), Cat("Milo", False)]

# Same method name, different behaviour
for animal in animals:
    print(f"  {animal.info()} → {animal.speak()}")

# Functions that work with any "speakable" object
def roll_call(animal_list):
    print("\n🐾 Roll Call:")
    for a in animal_list:
        print(f"  {a.speak()}")

roll_call(animals)

# =========================================================
# 📝 EXAMPLE 3: Abstract Base Classes
# =========================================================
print("\n=== Abstract Base Classes ===")

from abc import ABC, abstractmethod
import math

class Shape(ABC):
    """Abstract shape — subclasses MUST implement area & perimeter."""
    
    @abstractmethod
    def area(self):
        pass
    
    @abstractmethod
    def perimeter(self):
        pass
    
    def describe(self):
        return (f"{self.__class__.__name__}: "
                f"area={self.area():.2f}, perimeter={self.perimeter():.2f}")

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)

class CircleShape(Shape):
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return math.pi * self.radius ** 2
    
    def perimeter(self):
        return 2 * math.pi * self.radius

class Triangle(Shape):
    def __init__(self, a, b, c):
        self.a, self.b, self.c = a, b, c
    
    def area(self):
        s = (self.a + self.b + self.c) / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))
    
    def perimeter(self):
        return self.a + self.b + self.c

# Can't instantiate abstract class
try:
    s = Shape()
except TypeError as e:
    print(f"❌ {e}")

shapes = [Rectangle(4, 6), CircleShape(5), Triangle(3, 4, 5)]
for shape in shapes:
    print(f"  {shape.describe()}")

# =========================================================
# 📝 EXAMPLE 4: Multi-level Inheritance & MRO
# =========================================================
print("\n=== Multi-level Inheritance & MRO ===")

class Vehicle:
    def __init__(self, make, year):
        self.make = make
        self.year = year
    
    def start(self):
        return f"{self.make} engine started"

class Car(Vehicle):
    def __init__(self, make, year, doors=4):
        super().__init__(make, year)
        self.doors = doors
    
    def start(self):
        return f"{self.make} car engine started (vroom)"

class ElectricCar(Car):
    def __init__(self, make, year, range_km, doors=4):
        super().__init__(make, year, doors)
        self.range_km = range_km
    
    def start(self):
        return f"{self.make} electric motor engaged (whirr) — range {self.range_km} km"

tesla = ElectricCar("Tesla", 2024, 500)
print(tesla.start())
print(f"Year: {tesla.year}, Doors: {tesla.doors}")

# Method Resolution Order
print(f"\nMRO: {[cls.__name__ for cls in ElectricCar.__mro__]}")

# =========================================================
# 📝 EXAMPLE 5: Mixins & Multiple Inheritance
# =========================================================
print("\n=== Mixins ===")

import json

class SerializeMixin:
    """Mixin that adds JSON serialization."""
    def to_json(self):
        return json.dumps(self.__dict__, indent=2, default=str)
    
    @classmethod
    def from_json(cls, json_str):
        data = json.loads(json_str)
        return cls(**data)

class LogMixin:
    """Mixin that adds logging."""
    _log = []
    
    def log(self, message):
        entry = f"[{self.__class__.__name__}] {message}"
        self._log.append(entry)
        print(f"  📝 {entry}")
    
    def show_log(self):
        return list(self._log)

class User(SerializeMixin, LogMixin):
    def __init__(self, username, email):
        self.username = username
        self.email = email
    
    def update_email(self, new_email):
        self.log(f"Email changed: {self.email} → {new_email}")
        self.email = new_email
    
    def __repr__(self):
        return f"User('{self.username}', '{self.email}')"

user = User("alice", "alice@example.com")
print(f"User: {user}")
print(f"JSON:\n{user.to_json()}")

user.update_email("alice@newdomain.com")
print(f"Updated: {user}")

print(f"\nMRO: {[c.__name__ for c in User.__mro__]}")

# =========================================================
# 📝 EXAMPLE 6: Duck Typing
# =========================================================
print("\n=== Duck Typing ===")

class FileLogger:
    def write(self, message):
        print(f"  [FILE] {message}")
    
    def close(self):
        print("  [FILE] Closed")

class ConsoleLogger:
    def write(self, message):
        print(f"  [CONSOLE] {message}")
    
    def close(self):
        print("  [CONSOLE] Done")

class NetworkLogger:
    def write(self, message):
        print(f"  [NETWORK] Sent: {message}")
    
    def close(self):
        print("  [NETWORK] Disconnected")

def process_data(logger):
    """Works with ANY object that has write() and close()."""
    logger.write("Processing started")
    logger.write("Data processed successfully")
    logger.close()

# All work — no shared base class needed
for logger in [FileLogger(), ConsoleLogger(), NetworkLogger()]:
    process_data(logger)
    print()

# =========================================================
# 📝 EXAMPLE 7: Composition vs Inheritance
# =========================================================
print("=== Composition vs Inheritance ===")

class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower
        self.running = False
    
    def start(self):
        self.running = True
        return f"Engine ({self.horsepower}hp) started"
    
    def stop(self):
        self.running = False
        return "Engine stopped"

class GPS:
    def navigate(self, destination):
        return f"Navigating to {destination}..."

class SmartCar:
    """Uses COMPOSITION — 'has a' engine and GPS."""
    def __init__(self, make, horsepower):
        self.make = make
        self.engine = Engine(horsepower)   # has-a
        self.gps = GPS()                    # has-a
    
    def start(self):
        return f"{self.make}: {self.engine.start()}"
    
    def go_to(self, destination):
        if not self.engine.running:
            self.start()
        return f"{self.make}: {self.gps.navigate(destination)}"

car = SmartCar("BMW", 300)
print(car.start())
print(car.go_to("Airport"))

print("\n💡 Rule of thumb:")
print("  • 'is-a' relationship → Inheritance (Dog IS AN Animal)")
print("  • 'has-a' relationship → Composition (Car HAS AN Engine)")


# =========================================================
# ✏️  EXERCISE: exercise_oop_inheritance_and_polymorphism.py
# =========================================================

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. Inheritance lets child classes reuse parent code
2. super() calls the parent's version of a method
3. Override methods to change behaviour in subclasses
4. Polymorphism: same interface, different implementations
5. ABC + @abstractmethod enforce method implementation
6. MRO determines method lookup order (C3 linearization)
7. Mixins add reusable features via multiple inheritance
8. Duck typing: behaviour matters, not type
9. Prefer composition over inheritance when possible
"""

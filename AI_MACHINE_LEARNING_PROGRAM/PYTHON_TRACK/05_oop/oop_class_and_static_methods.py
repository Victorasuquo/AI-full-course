"""
===========================================================
📘 LESSON 5.3: CLASS & STATIC METHODS
===========================================================
Week 5 | Day 2 | Estimated Time: 40-50 minutes
Level: Intermediate
===========================================================

🎯 LEARNING OBJECTIVES:
    1. Distinguish instance, class, and static methods
    2. Use @classmethod for alternative constructors
    3. Use @staticmethod for utility functions
    4. Apply class methods for factory patterns

📚 THEORY:
    METHOD TYPES:
    ─────────────────────────────────────────────
    Instance method: def method(self)    → operates on instance
    Class method:    @classmethod
                     def method(cls)     → operates on class
    Static method:   @staticmethod
                     def method()        → no access to class/instance
===========================================================
"""

# =========================================================
# 📝 EXAMPLE 1: Three Method Types
# =========================================================
print("=== Method Types ===")

class Pizza:
    """Demonstrates all three method types."""
    
    # Class attribute
    base_price = 8.0
    
    def __init__(self, size, toppings):
        # Instance attributes
        self.size = size
        self.toppings = toppings
    
    # Instance method — uses self
    def price(self):
        """Calculate price based on size and toppings."""
        size_multiplier = {"small": 1.0, "medium": 1.5, "large": 2.0}
        base = self.base_price * size_multiplier.get(self.size, 1.0)
        return base + len(self.toppings) * 1.50
    
    # Class method — uses cls (the class itself)
    @classmethod
    def margherita(cls, size="medium"):
        """Factory: create a margherita pizza."""
        return cls(size, ["mozzarella", "tomato", "basil"])
    
    @classmethod
    def set_base_price(cls, price):
        """Modify the base price for all pizzas."""
        cls.base_price = price
    
    # Static method — no self or cls
    @staticmethod
    def is_valid_size(size):
        """Check if size is valid (utility function)."""
        return size in ("small", "medium", "large")
    
    def __repr__(self):
        return f"Pizza('{self.size}', {self.toppings})"

# Instance method
custom = Pizza("large", ["pepperoni", "mushrooms", "olives"])
print(f"Custom pizza: {custom}")
print(f"Price: ${custom.price():.2f}")

# Class method (alternative constructor)
marg = Pizza.margherita("small")
print(f"\nMargherita: {marg}")
print(f"Price: ${marg.price():.2f}")

# Static method
print(f"\nIs 'medium' valid? {Pizza.is_valid_size('medium')}")
print(f"Is 'huge' valid? {Pizza.is_valid_size('huge')}")

# =========================================================
# 📝 EXAMPLE 2: Alternative Constructors
# =========================================================
print("\n=== Alternative Constructors ===")

class Date:
    def __init__(self, year, month, day):
        self.year = year
        self.month = month
        self.day = day
    
    @classmethod
    def from_string(cls, date_str):
        """Create Date from 'YYYY-MM-DD' string."""
        year, month, day = map(int, date_str.split("-"))
        return cls(year, month, day)
    
    @classmethod
    def from_timestamp(cls, timestamp):
        """Create Date from Unix timestamp."""
        import datetime
        dt = datetime.datetime.fromtimestamp(timestamp)
        return cls(dt.year, dt.month, dt.day)
    
    @classmethod
    def today(cls):
        """Create Date for today."""
        import datetime
        t = datetime.date.today()
        return cls(t.year, t.month, t.day)
    
    def __repr__(self):
        return f"{self.year:04d}-{self.month:02d}-{self.day:02d}"

# Multiple ways to create a Date
d1 = Date(2024, 6, 15)
d2 = Date.from_string("2024-12-25")
d3 = Date.today()

print(f"Direct:     {d1}")
print(f"From string:{d2}")
print(f"Today:      {d3}")

# =========================================================
# 📝 EXAMPLE 3: Class Method for Registry Pattern
# =========================================================
print("\n=== Registry Pattern ===")

class Plugin:
    """Base class with auto-registration."""
    _registry = {}
    
    def __init_subclass__(cls, **kwargs):
        """Automatically register subclasses."""
        super().__init_subclass__(**kwargs)
        Plugin._registry[cls.__name__] = cls
    
    @classmethod
    def create(cls, plugin_name, *args, **kwargs):
        """Factory: create plugin by name."""
        if plugin_name not in cls._registry:
            raise ValueError(f"Unknown plugin: {plugin_name}")
        return cls._registry[plugin_name](*args, **kwargs)
    
    @classmethod
    def list_plugins(cls):
        return list(cls._registry.keys())

class JSONPlugin(Plugin):
    def process(self, data):
        return f"Processing JSON: {data}"

class CSVPlugin(Plugin):
    def process(self, data):
        return f"Processing CSV: {data}"

class XMLPlugin(Plugin):
    def process(self, data):
        return f"Processing XML: {data}"

print(f"Available plugins: {Plugin.list_plugins()}")

json_p = Plugin.create("JSONPlugin")
print(f"Result: {json_p.process('data.json')}")

# =========================================================
# 📝 EXAMPLE 4: Static Methods for Validation
# =========================================================
print("\n=== Static Utility Methods ===")

class User:
    def __init__(self, username, email, age):
        # Validate before setting
        if not User.is_valid_username(username):
            raise ValueError(f"Invalid username: {username}")
        if not User.is_valid_email(email):
            raise ValueError(f"Invalid email: {email}")
        
        self.username = username
        self.email = email
        self.age = age
    
    @staticmethod
    def is_valid_username(username):
        return (len(username) >= 3 
                and username.isalnum()
                and username[0].isalpha())
    
    @staticmethod
    def is_valid_email(email):
        return "@" in email and "." in email.split("@")[-1]
    
    @staticmethod
    def generate_username(first_name, last_name):
        """Generate a username from name parts."""
        base = (first_name[0] + last_name).lower()
        import random
        return base + str(random.randint(100, 999))
    
    def __repr__(self):
        return f"User('{self.username}', '{self.email}')"

user = User("alice123", "alice@mail.com", 25)
print(f"Valid user: {user}")

generated = User.generate_username("Alice", "Smith")
print(f"Generated username: {generated}")

# Test validation
for uname in ["abc", "12abc", "ab", "alice_123"]:
    print(f"  '{uname}' valid? {User.is_valid_username(uname)}")


# =========================================================
# ✏️  EXERCISE: exercise_oop_class_and_static_methods.py
# =========================================================

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. Instance methods: access self (instance data)
2. Class methods: access cls (class-level data)
3. Static methods: no access to self or cls (pure utility)
4. @classmethod is perfect for alternative constructors
5. @staticmethod is for functions logically related to the class
6. Factory pattern: class methods create instances dynamically
7. Use static methods for validation and utility functions
"""

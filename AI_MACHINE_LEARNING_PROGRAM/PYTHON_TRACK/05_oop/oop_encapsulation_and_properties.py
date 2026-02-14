"""
===========================================================
📘 LESSON 5.4: ENCAPSULATION & PROPERTIES
===========================================================
Week 5 | Day 2 | Estimated Time: 45-55 minutes
Level: Intermediate
===========================================================

🎯 LEARNING OBJECTIVES:
    1. Understand encapsulation (public, protected, private)
    2. Use @property for controlled attribute access
    3. Create getters, setters, and deleters
    4. Implement computed properties
    5. Use descriptors for reusable validation

📚 THEORY:
    NAMING CONVENTIONS:
    ─────────────────────────────────────────────
    name       → Public (anyone can access)
    _name      → Protected (convention: internal use)
    __name     → Private (name mangling: _ClassName__name)
    
    PROPERTIES:
    ─────────────────────────────────────────────
    @property          → getter (read access)
    @name.setter       → setter (write access)
    @name.deleter      → deleter (delete access)
===========================================================
"""

# =========================================================
# 📝 EXAMPLE 1: Naming Conventions
# =========================================================
print("=== Naming Conventions ===")

class Employee:
    def __init__(self, name, salary, ssn):
        self.name = name        # Public
        self._salary = salary    # Protected (convention)
        self.__ssn = ssn         # Private (name mangled)
    
    def get_ssn_last_four(self):
        """Controlled access to private data."""
        return f"***-**-{self.__ssn[-4:]}"

emp = Employee("Alice", 75000, "123-45-6789")

print(f"Public - name: {emp.name}")
print(f"Protected - _salary: {emp._salary}")  # Works but discouraged
print(f"Private - ssn: {emp.get_ssn_last_four()}")

# Name mangling
try:
    print(emp.__ssn)
except AttributeError as e:
    print(f"❌ emp.__ssn → {e}")

# Still accessible via mangled name (but DON'T do this)
print(f"Mangled name: {emp._Employee__ssn}")

# =========================================================
# 📝 EXAMPLE 2: Properties — Getters & Setters
# =========================================================
print("\n=== Properties ===")

class Circle:
    def __init__(self, radius):
        self.radius = radius  # Uses the setter!
    
    @property
    def radius(self):
        """Get the radius."""
        return self._radius
    
    @radius.setter
    def radius(self, value):
        """Set radius with validation."""
        if value < 0:
            raise ValueError("Radius cannot be negative")
        self._radius = value
    
    @property
    def diameter(self):
        """Computed property — always 2 × radius."""
        return self._radius * 2
    
    @property
    def area(self):
        """Computed property — π × r²."""
        import math
        return math.pi * self._radius ** 2
    
    @property
    def circumference(self):
        import math
        return 2 * math.pi * self._radius
    
    def __repr__(self):
        return f"Circle(radius={self._radius})"

c = Circle(5)
print(f"Circle: {c}")
print(f"Radius: {c.radius}")
print(f"Diameter: {c.diameter}")
print(f"Area: {c.area:.2f}")
print(f"Circumference: {c.circumference:.2f}")

c.radius = 10
print(f"\nAfter resize: {c}, area={c.area:.2f}")

try:
    c.radius = -5
except ValueError as e:
    print(f"❌ {e}")

# =========================================================
# 📝 EXAMPLE 3: Property with History
# =========================================================
print("\n=== Property with History ===")

class TrackedValue:
    """A value that remembers all its previous values."""
    
    def __init__(self, name, initial_value):
        self._name = name
        self._value = initial_value
        self._history = [initial_value]
    
    @property
    def value(self):
        return self._value
    
    @value.setter
    def value(self, new_value):
        self._history.append(new_value)
        self._value = new_value
    
    @property
    def history(self):
        return list(self._history)  # Return copy
    
    @property
    def changes(self):
        return len(self._history) - 1

stock = TrackedValue("AAPL", 150.0)
stock.value = 155.0
stock.value = 148.0
stock.value = 162.0

print(f"Current: {stock.value}")
print(f"History: {stock.history}")
print(f"Changes: {stock.changes}")

# =========================================================
# 📝 EXAMPLE 4: Encapsulation in Practice
# =========================================================
print("\n=== Practical Encapsulation ===")

class BankAccount:
    """Encapsulated bank account — no direct balance access."""
    
    _interest_rate = 0.02  # 2% annual
    
    def __init__(self, owner, initial_balance=0):
        self._owner = owner
        self._balance = initial_balance
        self._transactions = []
        self._frozen = False
    
    @property
    def balance(self):
        return self._balance
    
    @property
    def owner(self):
        return self._owner
    
    @property
    def is_frozen(self):
        return self._frozen
    
    def deposit(self, amount):
        if self._frozen:
            raise RuntimeError("Account is frozen")
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self._balance += amount
        self._transactions.append(("deposit", amount))
        return self._balance
    
    def withdraw(self, amount):
        if self._frozen:
            raise RuntimeError("Account is frozen")
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount
        self._transactions.append(("withdraw", amount))
        return self._balance
    
    def freeze(self):
        self._frozen = True
    
    def unfreeze(self):
        self._frozen = False
    
    def apply_interest(self):
        interest = self._balance * self._interest_rate
        self._balance += interest
        self._transactions.append(("interest", interest))
        return interest
    
    @property
    def statement(self):
        lines = [f"Account: {self._owner}", "─" * 35]
        for type_, amount in self._transactions:
            symbol = "+" if type_ != "withdraw" else "-"
            lines.append(f"  {type_:12s} {symbol}${amount:>10.2f}")
        lines.append("─" * 35)
        lines.append(f"  {'Balance':12s}  ${self._balance:>10.2f}")
        return "\n".join(lines)

acct = BankAccount("Alice", 1000)
acct.deposit(500)
acct.withdraw(200)
acct.apply_interest()
print(acct.statement)

# Can't modify balance directly
try:
    acct.balance = 999999
except AttributeError:
    print("\n❌ Cannot set balance directly (read-only property)")

# =========================================================
# 📝 EXAMPLE 5: Descriptor Protocol
# =========================================================
print("\n=== Descriptors ===")

class ValidatedField:
    """Reusable descriptor for validated fields."""
    
    def __init__(self, name, field_type, min_val=None, max_val=None):
        self.name = name
        self.field_type = field_type
        self.min_val = min_val
        self.max_val = max_val
    
    def __set_name__(self, owner, name):
        self.storage_name = f"_{name}"
    
    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return getattr(obj, self.storage_name, None)
    
    def __set__(self, obj, value):
        if not isinstance(value, self.field_type):
            raise TypeError(f"{self.name} must be {self.field_type.__name__}")
        if self.min_val is not None and value < self.min_val:
            raise ValueError(f"{self.name} must be >= {self.min_val}")
        if self.max_val is not None and value > self.max_val:
            raise ValueError(f"{self.name} must be <= {self.max_val}")
        setattr(obj, self.storage_name, value)

class Product:
    name = ValidatedField("name", str)
    price = ValidatedField("price", (int, float), min_val=0)
    quantity = ValidatedField("quantity", int, min_val=0, max_val=10000)
    
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
    
    def __repr__(self):
        return f"Product('{self.name}', ${self.price}, qty={self.quantity})"

p = Product("Widget", 9.99, 100)
print(f"Product: {p}")

try:
    p.price = -5
except ValueError as e:
    print(f"❌ {e}")

try:
    p.quantity = "lots"
except TypeError as e:
    print(f"❌ {e}")


# =========================================================
# ✏️  EXERCISE: exercise_oop_encapsulation_and_properties.py
# =========================================================

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. _name is a convention for internal use; __name is name-mangled
2. @property creates a getter; @x.setter creates a setter
3. Properties enable validation on attribute assignment
4. Computed properties calculate values dynamically
5. Encapsulation hides implementation details
6. Descriptors provide reusable attribute validation
7. Read-only properties: define getter only, no setter
"""

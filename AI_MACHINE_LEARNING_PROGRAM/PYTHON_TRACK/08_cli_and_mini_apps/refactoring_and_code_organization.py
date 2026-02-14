"""
===========================================================
  📘 LESSON 8.5: REFACTORING & CODE ORGANIZATION
===========================================================
Week 8 · Day 5 · ~60 min · Intermediate
===========================================================

Learning Objectives:
  1. Recognize code smells and when to refactor
  2. Apply common refactoring techniques
  3. Organize code into modules and layers
  4. Follow the Single Responsibility Principle (SRP)
  5. Extract functions, classes, and modules
  6. Write clean, maintainable Python code
"""

# ─── 1. CODE SMELLS ────────────────────────────

print("=== Example 1: Recognizing code smells ===")

# ❌ SMELL: Long function doing too many things
def process_order_BAD(order_data):
    """Processes an order — does EVERYTHING in one function."""
    # validate
    if not order_data.get("customer"):
        return {"error": "No customer"}
    if not order_data.get("items"):
        return {"error": "No items"}
    for item in order_data["items"]:
        if item.get("quantity", 0) <= 0:
            return {"error": f"Invalid qty for {item.get('name')}"}
    # calculate totals
    subtotal = 0
    for item in order_data["items"]:
        subtotal += item["price"] * item["quantity"]
    tax = subtotal * 0.08
    total = subtotal + tax
    # format output
    lines = [f"Order for {order_data['customer']}"]
    for item in order_data["items"]:
        lines.append(f"  {item['name']}: ${item['price']:.2f} x {item['quantity']}")
    lines.append(f"  Subtotal: ${subtotal:.2f}")
    lines.append(f"  Tax: ${tax:.2f}")
    lines.append(f"  Total: ${total:.2f}")
    return {"total": total, "receipt": "\n".join(lines)}


# ✅ REFACTORED: Separated into focused functions
def validate_order(order_data):
    """Validate order data, return errors list."""
    errors = []
    if not order_data.get("customer"):
        errors.append("Customer name is required")
    if not order_data.get("items"):
        errors.append("At least one item is required")
    else:
        for item in order_data["items"]:
            if item.get("quantity", 0) <= 0:
                errors.append(f"Invalid quantity for {item.get('name', '?')}")
    return errors


def calculate_totals(items, tax_rate=0.08):
    """Calculate order totals."""
    subtotal = sum(item["price"] * item["quantity"] for item in items)
    tax = subtotal * tax_rate
    return {"subtotal": subtotal, "tax": tax, "total": subtotal + tax}


def format_receipt(customer, items, totals):
    """Format a printable receipt."""
    lines = [f"Order for {customer}", "-" * 30]
    for item in items:
        lines.append(f"  {item['name']}: ${item['price']:.2f} x {item['quantity']}")
    lines.append("-" * 30)
    lines.append(f"  Subtotal: ${totals['subtotal']:.2f}")
    lines.append(f"  Tax:      ${totals['tax']:.2f}")
    lines.append(f"  Total:    ${totals['total']:.2f}")
    return "\n".join(lines)


def process_order_GOOD(order_data):
    """Process an order — orchestrates clean helpers."""
    errors = validate_order(order_data)
    if errors:
        return {"error": "; ".join(errors)}
    
    totals = calculate_totals(order_data["items"])
    receipt = format_receipt(order_data["customer"], order_data["items"], totals)
    return {"total": totals["total"], "receipt": receipt}


# Demo
order = {
    "customer": "Alice",
    "items": [
        {"name": "Widget", "price": 9.99, "quantity": 3},
        {"name": "Gadget", "price": 24.99, "quantity": 1},
    ]
}
result = process_order_GOOD(order)
print(result["receipt"])


# ─── 2. EXTRACT CLASS ──────────────────────────

print("\n=== Example 2: Extract class pattern ===")

# ❌ BEFORE: data + logic mixed in dicts
def user_full_name_BAD(user_dict):
    return f"{user_dict['first']} {user_dict['last']}"

def user_email_BAD(user_dict):
    return user_dict.get("email", "").lower()


# ✅ AFTER: Extract a proper class
class User:
    """Encapsulates user data and behavior."""
    
    def __init__(self, first, last, email=""):
        self.first = first
        self.last = last
        self.email = email.lower().strip()
    
    @property
    def full_name(self):
        return f"{self.first} {self.last}"
    
    @property
    def initials(self):
        return f"{self.first[0]}{self.last[0]}".upper()
    
    def __repr__(self):
        return f"User({self.full_name!r}, {self.email!r})"

user = User("Alice", "Smith", "Alice@Example.com")
print(f"  {user.full_name} ({user.initials}) — {user.email}")


# ─── 3. REPLACE CONDITIONALS WITH POLYMORPHISM ─

print("\n=== Example 3: Polymorphism over if/elif ===")

# ❌ BEFORE: Long if/elif chain
def calculate_area_BAD(shape_type, **kwargs):
    if shape_type == "circle":
        return 3.14159 * kwargs["radius"] ** 2
    elif shape_type == "rectangle":
        return kwargs["width"] * kwargs["height"]
    elif shape_type == "triangle":
        return 0.5 * kwargs["base"] * kwargs["height"]
    else:
        raise ValueError(f"Unknown shape: {shape_type}")


# ✅ AFTER: Strategy / polymorphism
import math

class Shape:
    """Base shape with area calculation."""
    def area(self):
        raise NotImplementedError

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return math.pi * self.radius ** 2

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height

class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height
    def area(self):
        return 0.5 * self.base * self.height

shapes = [Circle(5), Rectangle(4, 6), Triangle(3, 8)]
for s in shapes:
    print(f"  {s.__class__.__name__}: area = {s.area():.2f}")


# ─── 4. DRY — DON'T REPEAT YOURSELF ────────────

print("\n=== Example 4: Eliminating duplication ===")

# ❌ BEFORE: Repeated validation logic
def validate_username_BAD(name):
    if not name:
        return "Username cannot be empty"
    if len(name) < 3:
        return "Username must be at least 3 characters"
    if len(name) > 50:
        return "Username must be at most 50 characters"
    return None

def validate_city_BAD(name):
    if not name:
        return "City cannot be empty"
    if len(name) < 2:
        return "City must be at least 2 characters"
    if len(name) > 100:
        return "City must be at most 100 characters"
    return None


# ✅ AFTER: Generic validator factory
def length_validator(field_name, min_len=1, max_len=255):
    """Create a reusable length validator."""
    def validate(value):
        if not value:
            return f"{field_name} cannot be empty"
        if len(value) < min_len:
            return f"{field_name} must be at least {min_len} characters"
        if len(value) > max_len:
            return f"{field_name} must be at most {max_len} characters"
        return None
    return validate

validate_username = length_validator("Username", 3, 50)
validate_city = length_validator("City", 2, 100)

print(f"  {validate_username('Al')}")       # Too short
print(f"  {validate_username('Alice')}")     # None (valid)
print(f"  {validate_city('')}")              # Empty


# ─── 5. LAYERED ARCHITECTURE ───────────────────

print("\n=== Example 5: Separation of concerns ===")

# Layer 1: Data / Models
class Task:
    def __init__(self, title, done=False):
        self.title = title
        self.done = done
    def __repr__(self):
        status = "✅" if self.done else "📋"
        return f"{status} {self.title}"

# Layer 2: Business Logic / Service
class TaskService:
    def __init__(self):
        self.tasks = []
    
    def add(self, title):
        task = Task(title)
        self.tasks.append(task)
        return task
    
    def complete(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index].done = True
            return self.tasks[index]
        raise IndexError(f"Invalid task index: {index}")
    
    def pending(self):
        return [t for t in self.tasks if not t.done]
    
    def completed(self):
        return [t for t in self.tasks if t.done]

# Layer 3: Presentation / CLI (thin)
class TaskCLI:
    def __init__(self, service):
        self.service = service
    
    def display_tasks(self):
        for i, task in enumerate(self.service.tasks):
            print(f"  {i+1}. {task}")
    
    def display_stats(self):
        total = len(self.service.tasks)
        done = len(self.service.completed())
        print(f"  📊 {done}/{total} completed")

# Demo
svc = TaskService()
svc.add("Learn refactoring")
svc.add("Write tests")
svc.add("Build CLI app")
svc.complete(0)

cli = TaskCLI(svc)
cli.display_tasks()
cli.display_stats()


# ─── 6. REFACTORING CHECKLIST ──────────────────

print("\n=== Example 6: Clean code principles ===")

principles = {
    "SRP": "Single Responsibility — each function/class does ONE thing",
    "DRY": "Don't Repeat Yourself — extract common logic",
    "KISS": "Keep It Simple — prefer clarity over cleverness",
    "YAGNI": "You Aren't Gonna Need It — don't build what you don't need",
    "Naming": "Use descriptive names — code is read 10x more than written",
    "Small": "Small functions (< 20 lines), small classes, small modules",
    "Tests": "Refactor WITH tests — never without a safety net",
}

for abbr, desc in principles.items():
    print(f"  {abbr:8s} → {desc}")

# Code organization patterns:
print("\n  Project structure pattern:")
print("""
  my_cli_app/
  ├── main.py          ← Entry point, arg parsing
  ├── commands/        ← One module per command
  │   ├── __init__.py
  │   ├── add.py
  │   ├── list.py
  │   └── delete.py
  ├── models/          ← Data classes
  │   ├── __init__.py
  │   └── task.py
  ├── services/        ← Business logic
  │   ├── __init__.py
  │   └── task_service.py
  ├── utils/           ← Shared helpers
  │   ├── __init__.py
  │   ├── formatting.py
  │   └── validation.py
  └── tests/
      ├── test_models.py
      ├── test_services.py
      └── test_commands.py
""")


# ─── KEY TAKEAWAYS ──────────────────────────────
"""
📌 KEY TAKEAWAYS:
 • Long functions → Extract into focused helpers
 • Dicts with logic → Extract a proper class
 • if/elif chains → Polymorphism or dispatch tables
 • Repeated code → Generic factories/decorators (DRY)
 • Separate layers: Data → Service → Presentation
 • Follow SRP, DRY, KISS, YAGNI
 • Always refactor WITH tests as your safety net

Next: exercise_refactoring_and_code_organization.py
"""

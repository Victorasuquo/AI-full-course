"""
===========================================================
📘 LESSON 5.2: __init__ AND INSTANCE METHODS
===========================================================
Week 5 | Day 1 | Estimated Time: 45-55 minutes
Level: Intermediate
===========================================================

🎯 LEARNING OBJECTIVES:
    1. Master __init__ patterns (defaults, validation)
    2. Understand dunder methods (__str__, __repr__, __len__)
    3. Implement comparison methods (__eq__, __lt__)
    4. Use __add__, __contains__, __getitem__
    5. Make objects printable and sortable
===========================================================
"""

# =========================================================
# 📝 EXAMPLE 1: __init__ Patterns
# =========================================================
print("=== __init__ Patterns ===")

class Temperature:
    """Temperature with validation and conversion."""
    
    SCALES = ("celsius", "fahrenheit", "kelvin")
    
    def __init__(self, value, scale="celsius"):
        """Initialize with validation."""
        scale = scale.lower()
        if scale not in self.SCALES:
            raise ValueError(f"Scale must be one of {self.SCALES}")
        
        self._value = float(value)
        self._scale = scale
        
        # Validate minimum (absolute zero)
        if self.to_kelvin() < 0:
            raise ValueError("Temperature below absolute zero!")
    
    def to_celsius(self):
        if self._scale == "celsius":
            return self._value
        elif self._scale == "fahrenheit":
            return (self._value - 32) * 5 / 9
        else:
            return self._value - 273.15
    
    def to_fahrenheit(self):
        c = self.to_celsius()
        return c * 9 / 5 + 32
    
    def to_kelvin(self):
        return self.to_celsius() + 273.15

t1 = Temperature(100, "celsius")
print(f"100°C = {t1.to_fahrenheit():.1f}°F = {t1.to_kelvin():.1f}K")

t2 = Temperature(72, "fahrenheit")
print(f"72°F = {t2.to_celsius():.1f}°C")

# =========================================================
# 📝 EXAMPLE 2: __str__ and __repr__
# =========================================================
print("\n=== __str__ and __repr__ ===")

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __str__(self):
        """Human-readable string (for print/str)."""
        return f"({self.x}, {self.y})"
    
    def __repr__(self):
        """Developer string (for debugging, repr)."""
        return f"Point({self.x}, {self.y})"

p = Point(3, 4)
print(f"str(p):  {str(p)}")     # Uses __str__
print(f"repr(p): {repr(p)}")    # Uses __repr__
print(f"In list: {[p]}")        # Uses __repr__

# =========================================================
# 📝 EXAMPLE 3: Comparison Methods
# =========================================================
print("\n=== Comparison Methods ===")

from functools import total_ordering

@total_ordering  # Auto-generates <=, >, >= from __eq__ and __lt__
class Student:
    def __init__(self, name, gpa):
        self.name = name
        self.gpa = gpa
    
    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.gpa == other.gpa
    
    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.gpa < other.gpa
    
    def __repr__(self):
        return f"Student('{self.name}', {self.gpa})"

students = [
    Student("Alice", 3.8),
    Student("Bob", 3.5),
    Student("Charlie", 3.9),
    Student("Diana", 3.5),
]

print(f"Sorted: {sorted(students)}")
print(f"Bob == Diana (same GPA): {students[1] == students[3]}")
print(f"Alice > Bob: {students[0] > students[1]}")
print(f"Max: {max(students)}")

# =========================================================
# 📝 EXAMPLE 4: Arithmetic Dunders
# =========================================================
print("\n=== Arithmetic Dunders ===")

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    
    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)
    
    def __mul__(self, scalar):
        return Vector(self.x * scalar, self.y * scalar)
    
    def __rmul__(self, scalar):
        return self.__mul__(scalar)
    
    def __abs__(self):
        return (self.x**2 + self.y**2) ** 0.5
    
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y
    
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

v1 = Vector(3, 4)
v2 = Vector(1, 2)

print(f"v1 + v2 = {v1 + v2}")
print(f"v1 - v2 = {v1 - v2}")
print(f"v1 * 3  = {v1 * 3}")
print(f"2 * v2  = {2 * v2}")
print(f"|v1|    = {abs(v1)}")

# =========================================================
# 📝 EXAMPLE 5: Container Dunders
# =========================================================
print("\n=== Container Dunders ===")

class Playlist:
    """A music playlist with container behavior."""
    
    def __init__(self, name):
        self.name = name
        self._songs = []
    
    def add(self, song):
        self._songs.append(song)
    
    def __len__(self):
        return len(self._songs)
    
    def __getitem__(self, index):
        return self._songs[index]
    
    def __contains__(self, song):
        return song in self._songs
    
    def __iter__(self):
        return iter(self._songs)
    
    def __repr__(self):
        return f"Playlist('{self.name}', {len(self)} songs)"

playlist = Playlist("Road Trip")
playlist.add("Bohemian Rhapsody")
playlist.add("Hotel California")
playlist.add("Stairway to Heaven")

print(f"Playlist: {playlist}")
print(f"Length: {len(playlist)}")
print(f"First song: {playlist[0]}")
print(f"Has 'Hotel California': {'Hotel California' in playlist}")
print(f"All songs:")
for i, song in enumerate(playlist, 1):
    print(f"  {i}. {song}")

# =========================================================
# 📝 EXAMPLE 6: __hash__ and Using Objects as Dict Keys
# =========================================================
print("\n=== Hashable Objects ===")

class Color:
    def __init__(self, r, g, b):
        self.r = r
        self.g = g
        self.b = b
    
    def __eq__(self, other):
        return (self.r, self.g, self.b) == (other.r, other.g, other.b)
    
    def __hash__(self):
        return hash((self.r, self.g, self.b))
    
    def __repr__(self):
        return f"Color({self.r}, {self.g}, {self.b})"

red = Color(255, 0, 0)
green = Color(0, 255, 0)
blue = Color(0, 0, 255)

# Can use as dict keys and in sets!
color_names = {red: "Red", green: "Green", blue: "Blue"}
print(f"color_names[red] = {color_names[red]}")

unique_colors = {red, green, blue, Color(255, 0, 0)}
print(f"Unique colors: {len(unique_colors)} (red counted once)")


# =========================================================
# ✏️  EXERCISE: exercise_oop_init_and_instance_methods.py
# =========================================================

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. __init__ initializes attributes; add validation here
2. __str__ for human-readable; __repr__ for debugging
3. @total_ordering auto-generates comparisons from __eq__ + __lt__
4. __add__, __mul__ enable operator overloading
5. __len__, __getitem__, __contains__ make objects act like containers
6. __iter__ makes objects usable in for loops
7. __hash__ + __eq__ allow objects as dict keys / set members
"""

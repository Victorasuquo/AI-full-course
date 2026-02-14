"""
===========================================================
  📘 LESSON 10.3: SIMPLE ORM LAYER
===========================================================
Week 10 · Day 3 · ~60 min · Intermediate
===========================================================

Learning Objectives:
  1. Understand the ORM (Object-Relational Mapping) concept
  2. Map Python classes to database tables
  3. Build a mini ORM framework from scratch
  4. Implement CRUD operations as class methods
  5. Handle relationships between models
  6. Use the Active Record pattern
"""

import sqlite3
from datetime import datetime

# ─── 1. WHY AN ORM? ───────────────────────────

print("=== Example 1: Raw SQL vs ORM approach ===")

# Raw SQL approach
print("  Raw SQL:")
print('    cursor.execute("SELECT * FROM users WHERE age > ?", (25,))')
print('    rows = cursor.fetchall()')
print('    # rows are tuples — no structure')

# ORM approach
print("\n  ORM approach:")
print('    users = User.where(age__gt=25)')
print('    # users are Python objects with attributes')
print('    # user.name, user.age, user.save(), user.delete()')


# ─── 2. BASE MODEL CLASS ──────────────────────

print("\n=== Example 2: Building a base Model class ===")

class Database:
    """Singleton database connection manager."""
    _instance = None
    
    @classmethod
    def get_connection(cls):
        if cls._instance is None:
            cls._instance = sqlite3.connect(":memory:")
            cls._instance.row_factory = sqlite3.Row
            cls._instance.execute("PRAGMA foreign_keys = ON")
        return cls._instance
    
    @classmethod
    def close(cls):
        if cls._instance:
            cls._instance.close()
            cls._instance = None


class Field:
    """Describes a database column."""
    def __init__(self, field_type, primary_key=False, nullable=True,
                 unique=False, default=None):
        self.field_type = field_type
        self.primary_key = primary_key
        self.nullable = nullable
        self.unique = unique
        self.default = default
    
    def to_sql(self):
        type_map = {
            "int": "INTEGER",
            "str": "TEXT",
            "float": "REAL",
            "bool": "INTEGER",
            "datetime": "TIMESTAMP",
        }
        sql = type_map.get(self.field_type, "TEXT")
        if self.primary_key:
            sql += " PRIMARY KEY AUTOINCREMENT"
        if not self.nullable:
            sql += " NOT NULL"
        if self.unique:
            sql += " UNIQUE"
        if self.default is not None:
            if isinstance(self.default, str):
                sql += f" DEFAULT '{self.default}'"
            else:
                sql += f" DEFAULT {self.default}"
        return sql


class Model:
    """Base class for ORM models (Active Record pattern)."""
    
    # Subclasses define their table name
    _table_name = None
    # Subclasses define fields as class attributes
    id = Field("int", primary_key=True)
    
    def __init__(self, **kwargs):
        # Set field values from kwargs
        for key, value in kwargs.items():
            setattr(self, key, value)
        if not hasattr(self, "id") or self.id is Field:
            self.id = None
    
    @classmethod
    def _get_fields(cls):
        """Get all Field definitions from the class."""
        fields = {}
        for klass in reversed(cls.__mro__):
            for key, value in vars(klass).items():
                if isinstance(value, Field):
                    fields[key] = value
        return fields
    
    @classmethod
    def create_table(cls):
        """Create the database table for this model."""
        conn = Database.get_connection()
        fields = cls._get_fields()
        columns = []
        for name, field in fields.items():
            columns.append(f"{name} {field.to_sql()}")
        
        sql = f"CREATE TABLE IF NOT EXISTS {cls._table_name} ({', '.join(columns)})"
        conn.execute(sql)
        conn.commit()
        return sql
    
    def save(self):
        """Insert or update the record."""
        conn = Database.get_connection()
        fields = self._get_fields()
        
        if self.id is None:
            # INSERT
            columns = [k for k in fields if k != "id"]
            values = [getattr(self, k, None) for k in columns]
            placeholders = ", ".join(["?"] * len(columns))
            sql = f"INSERT INTO {self._table_name} ({', '.join(columns)}) VALUES ({placeholders})"
            cursor = conn.execute(sql, values)
            self.id = cursor.lastrowid
            conn.commit()
        else:
            # UPDATE
            columns = [k for k in fields if k != "id"]
            values = [getattr(self, k, None) for k in columns]
            set_clause = ", ".join(f"{k} = ?" for k in columns)
            sql = f"UPDATE {self._table_name} SET {set_clause} WHERE id = ?"
            conn.execute(sql, values + [self.id])
            conn.commit()
        
        return self
    
    def delete(self):
        """Delete this record from the database."""
        if self.id is None:
            return
        conn = Database.get_connection()
        conn.execute(f"DELETE FROM {self._table_name} WHERE id = ?", (self.id,))
        conn.commit()
        self.id = None
    
    @classmethod
    def find(cls, id):
        """Find a record by primary key."""
        conn = Database.get_connection()
        row = conn.execute(
            f"SELECT * FROM {cls._table_name} WHERE id = ?", (id,)
        ).fetchone()
        if row:
            return cls(**dict(row))
        return None
    
    @classmethod
    def all(cls):
        """Retrieve all records."""
        conn = Database.get_connection()
        rows = conn.execute(f"SELECT * FROM {cls._table_name}").fetchall()
        return [cls(**dict(row)) for row in rows]
    
    @classmethod
    def where(cls, **conditions):
        """Filter records by conditions."""
        conn = Database.get_connection()
        clauses = []
        values = []
        
        for key, value in conditions.items():
            if "__" in key:
                field, op = key.rsplit("__", 1)
                ops = {"gt": ">", "lt": "<", "gte": ">=", "lte": "<=",
                       "ne": "!=", "like": "LIKE"}
                clauses.append(f"{field} {ops.get(op, '=')} ?")
            else:
                clauses.append(f"{key} = ?")
            values.append(value)
        
        where = " AND ".join(clauses) if clauses else "1=1"
        sql = f"SELECT * FROM {cls._table_name} WHERE {where}"
        rows = conn.execute(sql, values).fetchall()
        return [cls(**dict(row)) for row in rows]
    
    @classmethod
    def count(cls):
        conn = Database.get_connection()
        return conn.execute(f"SELECT COUNT(*) FROM {cls._table_name}").fetchone()[0]
    
    def __repr__(self):
        fields = self._get_fields()
        attrs = ", ".join(f"{k}={getattr(self, k, None)!r}" for k in fields)
        return f"{self.__class__.__name__}({attrs})"

print("  Model base class with CRUD operations created")


# ─── 3. DEFINING MODELS ───────────────────────

print("\n=== Example 3: User and Post models ===")

class User(Model):
    _table_name = "users"
    
    id = Field("int", primary_key=True)
    name = Field("str", nullable=False)
    email = Field("str", nullable=False, unique=True)
    age = Field("int")
    active = Field("bool", default=1)

class Post(Model):
    _table_name = "posts"
    
    id = Field("int", primary_key=True)
    user_id = Field("int", nullable=False)
    title = Field("str", nullable=False)
    content = Field("str")
    likes = Field("int", default=0)

# Create tables
User.create_table()
Post.create_table()
print("  ✅ Tables created for User and Post")


# ─── 4. CRUD OPERATIONS ───────────────────────

print("\n=== Example 4: Using the ORM ===")

# Create
alice = User(name="Alice", email="alice@example.com", age=30, active=1)
alice.save()
print(f"  Created: {alice}")

bob = User(name="Bob", email="bob@example.com", age=25, active=1)
bob.save()

charlie = User(name="Charlie", email="charlie@example.com", age=35, active=1)
charlie.save()

print(f"  Total users: {User.count()}")

# Read
found = User.find(1)
print(f"\n  Find by id=1: {found}")

all_users = User.all()
print(f"  All users: {len(all_users)}")
for u in all_users:
    print(f"    {u}")

# Update
alice.age = 31
alice.save()
print(f"\n  Updated Alice: {User.find(1)}")

# Filter
young = User.where(age__lt=30)
print(f"\n  Users under 30: {young}")


# ─── 5. ADDING POSTS ──────────────────────────

print("\n=== Example 5: Related data ===")

posts = [
    Post(user_id=1, title="Hello World", content="First post!", likes=10),
    Post(user_id=1, title="Python Tips", content="ORM is cool", likes=25),
    Post(user_id=2, title="Learning SQL", content="Joins are fun", likes=5),
    Post(user_id=3, title="Advanced ORM", content="Build your own", likes=15),
]

for post in posts:
    post.save()

print(f"  Created {Post.count()} posts")

# Query Alice's posts
alice_posts = Post.where(user_id=1)
print(f"\n  Alice's posts:")
for p in alice_posts:
    print(f"    {p.title} ({p.likes} likes)")

# Popular posts
popular = Post.where(likes__gte=10)
print(f"\n  Posts with 10+ likes: {len(popular)}")


# ─── 6. DELETE AND ADVANCED QUERIES ───────────

print("\n=== Example 6: Delete and chain queries ===")

# Delete a post
post_to_delete = Post.find(3)
print(f"  Deleting: {post_to_delete}")
post_to_delete.delete()
print(f"  Posts remaining: {Post.count()}")

# Method chaining simulation
class QueryBuilder:
    """SQL query builder for more complex queries."""
    
    def __init__(self, model_class):
        self.model = model_class
        self._where = []
        self._values = []
        self._order = None
        self._limit = None
    
    def filter(self, **kwargs):
        for key, value in kwargs.items():
            if "__" in key:
                field, op = key.rsplit("__", 1)
                ops = {"gt": ">", "lt": "<", "gte": ">=", "lte": "<=", "like": "LIKE"}
                self._where.append(f"{field} {ops[op]} ?")
            else:
                self._where.append(f"{key} = ?")
            self._values.append(value)
        return self  # Enable chaining
    
    def order_by(self, field, desc=False):
        self._order = f"{field} {'DESC' if desc else 'ASC'}"
        return self
    
    def limit(self, n):
        self._limit = n
        return self
    
    def execute(self):
        conn = Database.get_connection()
        sql = f"SELECT * FROM {self.model._table_name}"
        if self._where:
            sql += " WHERE " + " AND ".join(self._where)
        if self._order:
            sql += f" ORDER BY {self._order}"
        if self._limit:
            sql += f" LIMIT {self._limit}"
        
        rows = conn.execute(sql, self._values).fetchall()
        return [self.model(**dict(r)) for r in rows]

# Usage
results = (QueryBuilder(Post)
    .filter(likes__gte=5)
    .order_by("likes", desc=True)
    .limit(5)
    .execute()
)

print(f"\n  Top posts by likes:")
for p in results:
    print(f"    {p.title}: {p.likes} likes")


# ─── 7. MODEL WITH VALIDATION ─────────────────

print("\n=== Example 7: Model with validation ===")

class ValidatedModel(Model):
    """Model with built-in validation."""
    
    _validators = {}
    
    def validate(self):
        errors = []
        fields = self._get_fields()
        
        for field_name, field in fields.items():
            value = getattr(self, field_name, None)
            
            # Check required (not nullable)
            if not field.nullable and value is None and not field.primary_key:
                errors.append(f"{field_name} is required")
            
            # Run custom validators
            if field_name in self._validators:
                for validator in self._validators[field_name]:
                    error = validator(value)
                    if error:
                        errors.append(f"{field_name}: {error}")
        
        return errors
    
    def save(self):
        errors = self.validate()
        if errors:
            raise ValueError(f"Validation failed: {'; '.join(errors)}")
        return super().save()

class Product(ValidatedModel):
    _table_name = "products"
    
    id = Field("int", primary_key=True)
    name = Field("str", nullable=False)
    price = Field("float", nullable=False)
    quantity = Field("int", default=0)
    
    _validators = {
        "price": [lambda v: "must be positive" if v is not None and v <= 0 else None],
        "name": [lambda v: "must be at least 2 chars" if v and len(v) < 2 else None],
    }

Product.create_table()

# Valid product
widget = Product(name="Widget", price=9.99, quantity=100)
widget.save()
print(f"  Created: {widget}")

# Invalid product
try:
    bad = Product(name="X", price=-5, quantity=0)
    bad.save()
except ValueError as e:
    print(f"  ❌ Validation error: {e}")


# ─── CLEANUP ───────────────────────────────────
Database.close()


# ─── KEY TAKEAWAYS ──────────────────────────────
"""
📌 KEY TAKEAWAYS:
 • ORM maps Python classes to database tables
 • Active Record: each model instance = one database row
 • Field() defines column type, constraints, defaults
 • Model.save() handles both INSERT and UPDATE
 • Model.find(id), Model.all(), Model.where() for queries
 • QueryBuilder enables method chaining
 • Add validation before saving to ensure data integrity
 • Production ORMs: SQLAlchemy, Peewee, Django ORM

Next: exercise_simple_orm_layer.py
"""

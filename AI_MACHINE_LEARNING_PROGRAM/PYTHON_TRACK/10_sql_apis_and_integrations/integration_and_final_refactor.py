"""
===========================================================
  📘 LESSON 10.5: INTEGRATION AND FINAL REFACTOR
===========================================================
Week 10 · Day 5 · ~60 min · Intermediate
===========================================================

Learning Objectives:
  1. Integrate database, API, and processing layers
  2. Apply design patterns for clean architecture
  3. Implement the Repository pattern
  4. Use dependency injection
  5. Build a complete layered application
  6. Review best practices from the entire course
"""

import sqlite3
import json
from datetime import datetime
from abc import ABC, abstractmethod

# ─── 1. LAYERED ARCHITECTURE ──────────────────

print("=== Example 1: Application layers ===")

print("""
  ┌─────────────────────────────┐
  │     Presentation Layer      │  ← CLI, Web UI, API
  ├─────────────────────────────┤
  │       Service Layer         │  ← Business logic
  ├─────────────────────────────┤
  │     Repository Layer        │  ← Data access
  ├─────────────────────────────┤
  │       Database / API        │  ← Storage / External
  └─────────────────────────────┘
  
  Each layer only talks to the one below it.
  Changes in one layer don't affect others.
""")


# ─── 2. REPOSITORY PATTERN ────────────────────

print("=== Example 2: Repository pattern ===")

# Abstract repository interface
class Repository(ABC):
    """Abstract base for all repositories."""
    
    @abstractmethod
    def find_by_id(self, id):
        pass
    
    @abstractmethod
    def find_all(self):
        pass
    
    @abstractmethod
    def save(self, entity):
        pass
    
    @abstractmethod
    def delete(self, id):
        pass


# In-memory implementation (for testing)
class InMemoryRepository(Repository):
    """Repository backed by a dictionary (for testing)."""
    
    def __init__(self):
        self._data = {}
        self._next_id = 1
    
    def find_by_id(self, id):
        return self._data.get(id)
    
    def find_all(self):
        return list(self._data.values())
    
    def save(self, entity):
        if entity.get("id") is None:
            entity["id"] = self._next_id
            self._next_id += 1
        self._data[entity["id"]] = entity
        return entity
    
    def delete(self, id):
        return self._data.pop(id, None)
    
    def find_by(self, **kwargs):
        results = []
        for entity in self._data.values():
            if all(entity.get(k) == v for k, v in kwargs.items()):
                results.append(entity)
        return results


# SQLite implementation
class SQLiteRepository(Repository):
    """Repository backed by SQLite."""
    
    def __init__(self, db_path, table_name, columns):
        self.db_path = db_path
        self.table = table_name
        self.columns = columns
        self._init_db()
    
    def _get_conn(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
    
    def _init_db(self):
        conn = self._get_conn()
        cols = ", ".join(f"{c['name']} {c['type']}" for c in self.columns)
        conn.execute(f"CREATE TABLE IF NOT EXISTS {self.table} ({cols})")
        conn.commit()
        conn.close()
    
    def find_by_id(self, id):
        conn = self._get_conn()
        row = conn.execute(f"SELECT * FROM {self.table} WHERE id = ?", (id,)).fetchone()
        conn.close()
        return dict(row) if row else None
    
    def find_all(self):
        conn = self._get_conn()
        rows = conn.execute(f"SELECT * FROM {self.table}").fetchall()
        conn.close()
        return [dict(r) for r in rows]
    
    def save(self, entity):
        conn = self._get_conn()
        col_names = [c["name"] for c in self.columns if c["name"] != "id"]
        
        if entity.get("id") is None:
            values = [entity.get(c) for c in col_names]
            placeholders = ", ".join(["?"] * len(col_names))
            cursor = conn.execute(
                f"INSERT INTO {self.table} ({', '.join(col_names)}) VALUES ({placeholders})",
                values
            )
            entity["id"] = cursor.lastrowid
        else:
            set_clause = ", ".join(f"{c} = ?" for c in col_names)
            values = [entity.get(c) for c in col_names] + [entity["id"]]
            conn.execute(f"UPDATE {self.table} SET {set_clause} WHERE id = ?", values)
        
        conn.commit()
        conn.close()
        return entity
    
    def delete(self, id):
        conn = self._get_conn()
        conn.execute(f"DELETE FROM {self.table} WHERE id = ?", (id,))
        conn.commit()
        conn.close()

print("  ✅ Repository pattern with InMemory and SQLite backends")


# ─── 3. SERVICE LAYER ─────────────────────────

print("\n=== Example 3: Service layer (business logic) ===")

class UserService:
    """Business logic for user management."""
    
    def __init__(self, user_repo):
        self.repo = user_repo  # Dependency injection!
    
    def register(self, name, email, age):
        """Register a new user with validation."""
        # Business rules
        if not name or len(name) < 2:
            raise ValueError("Name must be at least 2 characters")
        if not email or "@" not in email:
            raise ValueError("Invalid email address")
        if age is not None and (age < 0 or age > 150):
            raise ValueError("Age must be between 0 and 150")
        
        # Check for duplicates
        existing = self.repo.find_by(email=email) if hasattr(self.repo, "find_by") else []
        if existing:
            raise ValueError(f"Email {email} already registered")
        
        user = {
            "name": name,
            "email": email,
            "age": age,
            "active": True,
            "created_at": datetime.now().isoformat(),
        }
        return self.repo.save(user)
    
    def deactivate(self, user_id):
        """Deactivate a user account."""
        user = self.repo.find_by_id(user_id)
        if not user:
            raise ValueError(f"User {user_id} not found")
        user["active"] = False
        return self.repo.save(user)
    
    def get_active_users(self):
        """Get all active users."""
        all_users = self.repo.find_all()
        return [u for u in all_users if u.get("active")]
    
    def get_stats(self):
        """Get user statistics."""
        users = self.repo.find_all()
        active = [u for u in users if u.get("active")]
        ages = [u["age"] for u in users if u.get("age") is not None]
        
        return {
            "total_users": len(users),
            "active_users": len(active),
            "avg_age": round(sum(ages) / len(ages), 1) if ages else 0,
        }

# Usage with InMemory repo (easy testing!)
repo = InMemoryRepository()
service = UserService(repo)

# Register users
service.register("Alice", "alice@example.com", 30)
service.register("Bob", "bob@example.com", 25)
service.register("Charlie", "charlie@example.com", 35)

print(f"  Stats: {service.get_stats()}")

# Validation
try:
    service.register("X", "bad", None)
except ValueError as e:
    print(f"  ❌ Validation: {e}")


# ─── 4. DEPENDENCY INJECTION ──────────────────

print("\n=== Example 4: Dependency injection ===")

class ServiceContainer:
    """Simple dependency injection container."""
    
    def __init__(self):
        self._factories = {}
        self._instances = {}
    
    def register(self, name, factory, singleton=True):
        self._factories[name] = (factory, singleton)
    
    def resolve(self, name):
        if name in self._instances:
            return self._instances[name]
        
        if name not in self._factories:
            raise KeyError(f"Service '{name}' not registered")
        
        factory, singleton = self._factories[name]
        instance = factory(self)
        
        if singleton:
            self._instances[name] = instance
        
        return instance

# Setup container
container = ServiceContainer()
container.register("user_repo", lambda c: InMemoryRepository())
container.register("user_service", lambda c: UserService(c.resolve("user_repo")))

# Usage
user_service = container.resolve("user_service")
user_service.register("Diana", "diana@example.com", 28)
print(f"  Users via container: {len(user_service.repo.find_all())}")


# ─── 5. EVENT SYSTEM ──────────────────────────

print("\n=== Example 5: Event-driven architecture ===")

class EventBus:
    """Simple publish-subscribe event system."""
    
    def __init__(self):
        self._listeners = {}
    
    def on(self, event_name, handler):
        self._listeners.setdefault(event_name, []).append(handler)
    
    def emit(self, event_name, data=None):
        for handler in self._listeners.get(event_name, []):
            handler(data)
    
    def off(self, event_name, handler=None):
        if handler:
            self._listeners.get(event_name, []).remove(handler)
        else:
            self._listeners.pop(event_name, None)

# Usage
bus = EventBus()

# Register handlers
bus.on("user.created", lambda data: print(f"  📧 Welcome email sent to {data['email']}"))
bus.on("user.created", lambda data: print(f"  📊 Analytics: new user {data['name']}"))
bus.on("user.deleted", lambda data: print(f"  🗑️ Cleanup for user {data['id']}"))

# Emit events
bus.emit("user.created", {"name": "Eve", "email": "eve@example.com"})
bus.emit("user.deleted", {"id": 1})


# ─── 6. CONFIGURATION MANAGEMENT ──────────────

print("\n=== Example 6: Application configuration ===")

class AppConfig:
    """Layered configuration with defaults, file, and env overrides."""
    
    _defaults = {
        "app_name": "MyApp",
        "debug": False,
        "database": {
            "path": ":memory:",
            "echo": False,
        },
        "api": {
            "base_url": "https://api.example.com",
            "timeout": 30,
            "retries": 3,
        },
        "logging": {
            "level": "INFO",
            "file": None,
        },
    }
    
    def __init__(self, overrides=None):
        self._config = self._deep_copy(self._defaults)
        if overrides:
            self._deep_merge(self._config, overrides)
    
    def _deep_copy(self, d):
        if isinstance(d, dict):
            return {k: self._deep_copy(v) for k, v in d.items()}
        return d
    
    def _deep_merge(self, base, override):
        for key, value in override.items():
            if key in base and isinstance(base[key], dict) and isinstance(value, dict):
                self._deep_merge(base[key], value)
            else:
                base[key] = value
    
    def get(self, key_path, default=None):
        keys = key_path.split(".")
        value = self._config
        for key in keys:
            if isinstance(value, dict) and key in value:
                value = value[key]
            else:
                return default
        return value
    
    def set(self, key_path, value):
        keys = key_path.split(".")
        d = self._config
        for key in keys[:-1]:
            d = d.setdefault(key, {})
        d[keys[-1]] = value
    
    def __repr__(self):
        return json.dumps(self._config, indent=2)

config = AppConfig({"debug": True, "database": {"path": "app.db"}})
print(f"  App name: {config.get('app_name')}")
print(f"  Debug: {config.get('debug')}")
print(f"  DB path: {config.get('database.path')}")
print(f"  API timeout: {config.get('api.timeout')}")


# ─── 7. PUTTING IT ALL TOGETHER ───────────────

print("\n=== Example 7: Complete application architecture ===")

class Application:
    """Ties everything together — the application root."""
    
    def __init__(self, config=None):
        self.config = AppConfig(config or {})
        self.events = EventBus()
        self.container = ServiceContainer()
        self._setup_services()
    
    def _setup_services(self):
        self.container.register(
            "user_repo", lambda c: InMemoryRepository()
        )
        self.container.register(
            "user_service",
            lambda c: UserService(c.resolve("user_repo"))
        )
    
    @property
    def users(self):
        return self.container.resolve("user_service")
    
    def run(self):
        """Application entry point."""
        print(f"\n  🚀 {self.config.get('app_name')} starting...")
        print(f"     Debug: {self.config.get('debug')}")
        
        # Demo operations
        self.users.register("Alice", "alice@demo.com", 30)
        self.users.register("Bob", "bob@demo.com", 25)
        
        stats = self.users.get_stats()
        print(f"     Users: {stats['total_users']}")
        print(f"     Avg age: {stats['avg_age']}")
        
        print(f"  ✅ {self.config.get('app_name')} ready!")

# Run the application
app = Application({"app_name": "Demo App", "debug": True})
app.run()


# ─── 8. COURSE REVIEW CHECKLIST ───────────────

print("\n=== Example 8: 10-Week Python Course Review ===")

course_review = {
    "Week 1 — Basics": ["Variables", "Types", "Input/Output", "Operators"],
    "Week 2 — Data Types": ["Lists", "Dicts", "Sets", "Tuples", "Strings"],
    "Week 3 — Control Flow": ["if/elif/else", "for/while", "Functions", "Scope"],
    "Week 4 — Advanced": ["Comprehensions", "Generators", "Decorators", "Lambda"],
    "Week 5 — OOP": ["Classes", "Inheritance", "Polymorphism", "Dunder methods"],
    "Week 6 — Files/Errors": ["File I/O", "Exceptions", "Modules", "JSON/CSV"],
    "Week 7 — Packages": ["venv", "pip", "Unit testing", "TDD", "Packaging"],
    "Week 8 — CLI Apps": ["argparse", "Menus", "Config files", "Error handling"],
    "Week 9 — Data Science": ["Statistics", "Pandas", "Cleaning", "Visualization"],
    "Week 10 — Integration": ["SQLite", "APIs", "ORM", "Asyncio", "Architecture"],
}

for week, topics in course_review.items():
    print(f"  ✅ {week}")
    for topic in topics:
        print(f"       • {topic}")

print(f"\n  🎓 Congratulations on completing the Python Track!")


# ─── KEY TAKEAWAYS ──────────────────────────────
"""
📌 KEY TAKEAWAYS:
 • Layered architecture separates concerns
 • Repository pattern abstracts data access
 • Service layer contains business logic
 • Dependency injection makes code testable
 • Event bus enables loose coupling
 • Configuration management handles environments
 • Integration ties all patterns together
 • Clean code = readable, testable, maintainable

Next: exercise_integration_and_final_refactor.py
"""

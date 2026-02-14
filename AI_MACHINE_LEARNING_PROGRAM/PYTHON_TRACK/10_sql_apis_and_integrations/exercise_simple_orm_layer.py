"""
===========================================================
  📝 EXERCISE 10.3: SIMPLE ORM LAYER
===========================================================
Complete 5 tasks to practice ORM patterns.
"""

import sqlite3

# ─── TASK 1: Field definition system ─────────
"""
Write a class `Column` that describes a database column:
  - __init__(self, col_type, primary_key=False, nullable=True,
             unique=False, default=None, foreign_key=None)
  - to_sql(name) → returns SQL column definition string

Column types: "integer", "text", "real", "boolean"
boolean maps to INTEGER in SQLite.
foreign_key is a string like "users.id"
"""
# Expected:
#   Column("integer", primary_key=True).to_sql("id")
#   → "id INTEGER PRIMARY KEY AUTOINCREMENT"
#   Column("text", nullable=False, unique=True).to_sql("email")
#   → "email TEXT NOT NULL UNIQUE"

# YOUR CODE HERE


# --- Test ---
try:
    c1 = Column("integer", primary_key=True)
    assert "PRIMARY KEY" in c1.to_sql("id")
    assert "AUTOINCREMENT" in c1.to_sql("id")
    
    c2 = Column("text", nullable=False, unique=True)
    sql2 = c2.to_sql("email")
    assert "NOT NULL" in sql2 and "UNIQUE" in sql2
    
    c3 = Column("real", default=0.0)
    assert "DEFAULT" in c3.to_sql("price")
    
    c4 = Column("integer", foreign_key="users.id")
    assert "REFERENCES users(id)" in c4.to_sql("user_id")
    
    print("✅ Task 1 passed!")
except Exception as e:
    print(f"❌ Task 1 failed: {e}")


# ─── TASK 2: Table class ─────────────────────
"""
Write a class `Table`:
  - __init__(self, name, columns_dict) 
    → columns_dict = {"col_name": Column(...), ...}
  - create_sql() → returns CREATE TABLE SQL string
  - insert_sql() → returns INSERT SQL with ? placeholders
  - select_sql(where=None, order_by=None, limit=None)
    → returns SELECT SQL string
  - column_names() → list of column names (excluding primary key)
"""

# YOUR CODE HERE


# --- Test ---
try:
    t = Table("users", {
        "id": Column("integer", primary_key=True),
        "name": Column("text", nullable=False),
        "email": Column("text", unique=True),
        "age": Column("integer"),
    })
    
    create = t.create_sql()
    assert "CREATE TABLE" in create
    assert "users" in create
    assert "PRIMARY KEY" in create
    
    insert = t.insert_sql()
    assert "INSERT INTO users" in insert
    assert "?" in insert
    
    select = t.select_sql(where="age > ?", order_by="name ASC", limit=10)
    assert "WHERE age > ?" in select
    assert "ORDER BY name ASC" in select
    assert "LIMIT 10" in select
    
    cols = t.column_names()
    assert "id" not in cols  # Exclude PK
    assert "name" in cols
    
    print("✅ Task 2 passed!")
except Exception as e:
    print(f"❌ Task 2 failed: {e}")


# ─── TASK 3: ActiveRecord model ──────────────
"""
Write a class `ActiveRecord`:
  - Class attributes: _table (str), _columns (dict of Column)
  - __init__(self, **kwargs) → set attributes
  - save(cls_conn) → INSERT if new, UPDATE if existing
  - delete(cls_conn) → DELETE by id
  - @classmethod find(cls, conn, id) → return instance or None
  - @classmethod all(cls, conn) → return list of instances
  - @classmethod where(cls, conn, **conditions) → filtered list
  - __repr__ → show class name and field values

Use an in-memory SQLite connection for testing.
"""

# YOUR CODE HERE


# --- Test ---
try:
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    
    class User(ActiveRecord):
        _table = "users"
        _columns = {
            "id": Column("integer", primary_key=True),
            "name": Column("text", nullable=False),
            "email": Column("text", unique=True),
            "age": Column("integer"),
        }
    
    # Create table
    User.create_table(conn)
    
    # Create
    alice = User(name="Alice", email="alice@test.com", age=30)
    alice.save(conn)
    assert alice.id is not None
    
    bob = User(name="Bob", email="bob@test.com", age=25)
    bob.save(conn)
    
    # Read
    found = User.find(conn, alice.id)
    assert found.name == "Alice"
    
    all_users = User.all(conn)
    assert len(all_users) == 2
    
    # Update
    alice.age = 31
    alice.save(conn)
    assert User.find(conn, alice.id).age == 31
    
    # Filter
    young = User.where(conn, age=25)
    assert len(young) == 1
    assert young[0].name == "Bob"
    
    # Delete
    bob.delete(conn)
    assert User.find(conn, bob.id) is None
    
    conn.close()
    print("✅ Task 3 passed!")
except Exception as e:
    print(f"❌ Task 3 failed: {e}")


# ─── TASK 4: Query builder ───────────────────
"""
Write a class `Query` with chainable methods:
  - __init__(self, table_name)
  - select(*columns) → set columns to return (default: *)
  - where(condition, value) → add WHERE clause
  - order_by(column, direction="ASC")
  - limit(n) → set LIMIT
  - offset(n) → set OFFSET
  - build() → return (sql_string, params_list)

Support chaining: Query("users").select("name", "age").where("age > ?", 25).limit(10).build()
"""

# YOUR CODE HERE


# --- Test ---
try:
    sql, params = (Query("users")
        .select("name", "age")
        .where("age > ?", 25)
        .where("active = ?", 1)
        .order_by("name")
        .limit(10)
        .offset(5)
        .build())
    
    assert "SELECT name, age FROM users" in sql
    assert "WHERE age > ? AND active = ?" in sql
    assert "ORDER BY name ASC" in sql
    assert "LIMIT 10" in sql
    assert "OFFSET 5" in sql
    assert params == [25, 1]
    
    # Simple query
    sql2, params2 = Query("posts").build()
    assert sql2 == "SELECT * FROM posts"
    assert params2 == []
    
    print("✅ Task 4 passed!")
except Exception as e:
    print(f"❌ Task 4 failed: {e}")


# ─── TASK 5: Migration system ────────────────
"""
Write a class `Migrator` that manages database schema changes:
  - __init__(self, conn) → uses a "migrations" table to track applied ones
  - add(name, up_sql, down_sql) → register a migration
  - migrate() → apply all pending migrations in order
  - rollback(steps=1) → undo the last N migrations
  - status() → return list of {"name": str, "applied": bool}

Migrations table tracks which migrations have been applied.
"""

# YOUR CODE HERE


# --- Test ---
try:
    conn = sqlite3.connect(":memory:")
    m = Migrator(conn)
    
    m.add("001_create_users",
        "CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT)",
        "DROP TABLE users")
    m.add("002_add_email",
        "ALTER TABLE users ADD COLUMN email TEXT",
        "")  # SQLite can't drop columns easily
    
    # Check status before migration
    status = m.status()
    assert len(status) == 2
    assert all(not s["applied"] for s in status)
    
    # Migrate
    m.migrate()
    status = m.status()
    assert all(s["applied"] for s in status)
    
    # Verify table exists
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (name, email) VALUES (?, ?)", ("Alice", "a@b.com"))
    conn.commit()
    
    # Rollback last migration
    m.rollback(1)
    status = m.status()
    assert status[0]["applied"] is True
    assert status[1]["applied"] is False
    
    conn.close()
    print("✅ Task 5 passed!")
except Exception as e:
    print(f"❌ Task 5 failed: {e}")


print("\n🎯 All tasks attempted! Review results above.")

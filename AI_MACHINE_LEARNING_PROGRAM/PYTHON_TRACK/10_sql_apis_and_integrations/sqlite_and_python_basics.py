"""
===========================================================
  📘 LESSON 10.1: SQLITE AND PYTHON BASICS
===========================================================
Week 10 · Day 1 · ~60 min · Intermediate
===========================================================

Learning Objectives:
  1. Understand relational databases and SQL fundamentals
  2. Use Python's built-in sqlite3 module
  3. Create tables, insert, query, update, delete data
  4. Use parameterized queries (prevent SQL injection)
  5. Work with transactions and error handling
  6. Build a reusable Database helper class
"""

import sqlite3
import os

# ─── 1. CONNECTING TO SQLITE ──────────────────

print("=== Example 1: SQLite connection ===")

# In-memory database (temporary, lost when program exits)
conn = sqlite3.connect(":memory:")
print(f"  Connected to in-memory database")
print(f"  SQLite version: {sqlite3.sqlite_version}")

# File-based database (persistent)
# conn = sqlite3.connect("my_database.db")

# Always use a cursor to execute SQL
cursor = conn.cursor()
print(f"  Cursor created: {type(cursor)}")


# ─── 2. CREATING TABLES ───────────────────────

print("\n=== Example 2: Creating tables ===")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        age INTEGER,
        active BOOLEAN DEFAULT 1,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS posts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        title TEXT NOT NULL,
        content TEXT,
        likes INTEGER DEFAULT 0,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
""")

conn.commit()
print("  ✅ Tables 'users' and 'posts' created")


# ─── 3. INSERTING DATA ────────────────────────

print("\n=== Example 3: Inserting data ===")

# Single insert with parameterized query (SAFE)
cursor.execute(
    "INSERT INTO users (name, email, age) VALUES (?, ?, ?)",
    ("Alice", "alice@example.com", 30)
)

# ⚠️ NEVER do this (SQL injection risk):
# cursor.execute(f"INSERT INTO users ... VALUES ('{name}', ...)")

# Multiple inserts with executemany
users_data = [
    ("Bob", "bob@example.com", 25),
    ("Charlie", "charlie@example.com", 35),
    ("Diana", "diana@example.com", 28),
    ("Eve", "eve@example.com", 32),
]
cursor.executemany(
    "INSERT INTO users (name, email, age) VALUES (?, ?, ?)",
    users_data
)

conn.commit()
print(f"  Inserted {cursor.rowcount + 1} users")

# Insert posts
posts_data = [
    (1, "Hello World", "My first post!", 10),
    (1, "Python Tips", "SQLite is built-in!", 25),
    (2, "Learning SQL", "Databases are fun", 5),
    (3, "Advanced Python", "OOP and decorators", 15),
    (4, "Data Science", "Pandas is great", 20),
]
cursor.executemany(
    "INSERT INTO posts (user_id, title, content, likes) VALUES (?, ?, ?, ?)",
    posts_data
)
conn.commit()
print(f"  Inserted {len(posts_data)} posts")


# ─── 4. QUERYING DATA ─────────────────────────

print("\n=== Example 4: SELECT queries ===")

# Fetch all
cursor.execute("SELECT * FROM users")
all_users = cursor.fetchall()
print(f"  All users ({len(all_users)}):")
for user in all_users:
    print(f"    {user}")

# Fetch one
cursor.execute("SELECT * FROM users WHERE name = ?", ("Alice",))
alice = cursor.fetchone()
print(f"\n  Alice: {alice}")

# Column names via description
print(f"\n  Column names: {[desc[0] for desc in cursor.description]}")

# Use Row factory for dict-like access
conn.row_factory = sqlite3.Row
cursor2 = conn.cursor()
cursor2.execute("SELECT * FROM users WHERE age > ?", (28,))
for row in cursor2.fetchall():
    print(f"  {dict(row)}")


# ─── 5. FILTERING AND SORTING ─────────────────

print("\n=== Example 5: WHERE, ORDER BY, LIMIT ===")

# WHERE with multiple conditions
cursor.execute("""
    SELECT name, age FROM users
    WHERE age >= ? AND active = ?
    ORDER BY age DESC
    LIMIT 3
""", (25, 1))

for row in cursor.fetchall():
    print(f"  {row[0]}, age {row[1]}")

# LIKE pattern matching
cursor.execute("SELECT name FROM users WHERE name LIKE ?", ("%li%",))
print(f"\n  Names containing 'li': {[r[0] for r in cursor.fetchall()]}")

# IN clause
cursor.execute("SELECT name FROM users WHERE age IN (?, ?, ?)", (25, 30, 35))
print(f"  Ages 25/30/35: {[r[0] for r in cursor.fetchall()]}")


# ─── 6. AGGREGATE FUNCTIONS ───────────────────

print("\n=== Example 6: COUNT, SUM, AVG, MIN, MAX ===")

aggregates = {
    "COUNT": "SELECT COUNT(*) FROM users",
    "AVG age": "SELECT AVG(age) FROM users",
    "MIN age": "SELECT MIN(age) FROM users",
    "MAX age": "SELECT MAX(age) FROM users",
    "SUM likes": "SELECT SUM(likes) FROM posts",
}

for label, sql in aggregates.items():
    cursor.execute(sql)
    result = cursor.fetchone()[0]
    print(f"  {label}: {result}")

# GROUP BY
print("\n  Posts per user:")
cursor.execute("""
    SELECT u.name, COUNT(p.id) as post_count, SUM(p.likes) as total_likes
    FROM users u
    LEFT JOIN posts p ON u.id = p.user_id
    GROUP BY u.id
    ORDER BY total_likes DESC
""")
for row in cursor.fetchall():
    print(f"    {row[0]}: {row[1]} posts, {row[2] or 0} likes")


# ─── 7. UPDATE AND DELETE ─────────────────────

print("\n=== Example 7: UPDATE and DELETE ===")

# Update
cursor.execute(
    "UPDATE users SET age = ? WHERE name = ?",
    (31, "Alice")
)
conn.commit()
print(f"  Updated {cursor.rowcount} row(s)")

# Verify
cursor.execute("SELECT name, age FROM users WHERE name = ?", ("Alice",))
print(f"  Alice now: {cursor.fetchone()}")

# Delete
cursor.execute("DELETE FROM posts WHERE likes < ?", (10,))
conn.commit()
print(f"  Deleted {cursor.rowcount} low-engagement post(s)")


# ─── 8. TRANSACTIONS ──────────────────────────

print("\n=== Example 8: Transactions ===")

try:
    # Start transaction (automatic in Python sqlite3)
    cursor.execute(
        "INSERT INTO users (name, email, age) VALUES (?, ?, ?)",
        ("Frank", "frank@example.com", 40)
    )
    cursor.execute(
        "INSERT INTO posts (user_id, title, content) VALUES (?, ?, ?)",
        (6, "Frank's Post", "Transaction demo")
    )
    conn.commit()
    print("  ✅ Transaction committed")
except sqlite3.Error as e:
    conn.rollback()
    print(f"  ❌ Transaction rolled back: {e}")


# ─── 9. DATABASE HELPER CLASS ─────────────────

print("\n=== Example 9: Database helper class ===")

class Database:
    """Reusable SQLite database wrapper."""
    
    def __init__(self, db_path=":memory:"):
        self.db_path = db_path
        self.conn = None
    
    def __enter__(self):
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute("PRAGMA foreign_keys = ON")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            self.conn.rollback()
        else:
            self.conn.commit()
        self.conn.close()
    
    def execute(self, sql, params=()):
        return self.conn.execute(sql, params)
    
    def executemany(self, sql, params_list):
        return self.conn.executemany(sql, params_list)
    
    def fetchone(self, sql, params=()):
        row = self.conn.execute(sql, params).fetchone()
        return dict(row) if row else None
    
    def fetchall(self, sql, params=()):
        rows = self.conn.execute(sql, params).fetchall()
        return [dict(r) for r in rows]
    
    def table_exists(self, name):
        result = self.fetchone(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (name,)
        )
        return result is not None

# Usage with context manager
with Database() as db:
    db.execute("CREATE TABLE test (id INTEGER PRIMARY KEY, value TEXT)")
    db.execute("INSERT INTO test (value) VALUES (?)", ("hello",))
    result = db.fetchone("SELECT * FROM test WHERE id = ?", (1,))
    print(f"  Context manager result: {result}")
    print(f"  Table exists: {db.table_exists('test')}")


# ─── CLEANUP ───────────────────────────────────
conn.close()
print("\n  ✅ Connection closed")


# ─── KEY TAKEAWAYS ──────────────────────────────
"""
📌 KEY TAKEAWAYS:
 • sqlite3 is built into Python — no installation needed
 • Always use parameterized queries (?, ?) — NEVER f-strings
 • conn.commit() saves changes; conn.rollback() undoes them
 • Use context managers (with) for automatic cleanup
 • sqlite3.Row enables dict-like access to query results
 • PRAGMA foreign_keys = ON enables foreign key enforcement
 • For production, consider PostgreSQL or MySQL

Next: exercise_sqlite_and_python_basics.py
"""

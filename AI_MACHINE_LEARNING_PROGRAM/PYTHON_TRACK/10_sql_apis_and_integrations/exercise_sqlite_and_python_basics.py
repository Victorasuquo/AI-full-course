"""
===========================================================
  📝 EXERCISE 10.1: SQLITE AND PYTHON BASICS
===========================================================
Complete 5 tasks to practice database operations.
"""

import sqlite3

# ─── TASK 1: Create and populate a database ──
"""
Write a function `create_inventory_db()` that:
  1. Creates an in-memory SQLite database
  2. Creates a table "products" with columns:
     - id (INTEGER PRIMARY KEY AUTOINCREMENT)
     - name (TEXT NOT NULL)
     - category (TEXT)
     - price (REAL NOT NULL)
     - quantity (INTEGER DEFAULT 0)
  3. Inserts these products:
     ("Laptop", "Electronics", 999.99, 50)
     ("Mouse", "Electronics", 29.99, 200)
     ("Desk", "Furniture", 249.99, 30)
     ("Chair", "Furniture", 199.99, 45)
     ("Keyboard", "Electronics", 79.99, 150)
     ("Lamp", "Furniture", 49.99, 80)
  4. Returns the connection object
"""

# YOUR CODE HERE


# --- Test ---
try:
    conn = create_inventory_db()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM products")
    assert cursor.fetchone()[0] == 6
    cursor.execute("SELECT name FROM products WHERE category = 'Electronics'")
    elec = [r[0] for r in cursor.fetchall()]
    assert "Laptop" in elec and "Mouse" in elec
    conn.close()
    print("✅ Task 1 passed!")
except Exception as e:
    print(f"❌ Task 1 failed: {e}")


# ─── TASK 2: Query functions ─────────────────
"""
Write these functions that take a connection and return results:

a) `get_expensive_products(conn, min_price)` 
   → list of (name, price) tuples, sorted by price DESC

b) `get_category_summary(conn)`
   → list of (category, product_count, avg_price, total_value) tuples
   total_value = sum(price * quantity) for that category
   Round avg_price to 2 decimal places

c) `search_products(conn, keyword)`
   → list of (name, category) tuples where name contains keyword (case-insensitive)
"""

# YOUR CODE HERE


# --- Test ---
try:
    conn = create_inventory_db()
    
    expensive = get_expensive_products(conn, 100)
    assert len(expensive) == 3  # Laptop, Desk, Chair
    assert expensive[0][0] == "Laptop"  # Most expensive first
    
    summary = get_category_summary(conn)
    assert len(summary) == 2  # Electronics, Furniture
    
    results = search_products(conn, "key")
    assert len(results) == 1
    assert results[0][0] == "Keyboard"
    
    conn.close()
    print("✅ Task 2 passed!")
except Exception as e:
    print(f"❌ Task 2 failed: {e}")


# ─── TASK 3: Update operations ───────────────
"""
Write these functions:

a) `restock(conn, product_name, amount)` 
   → Adds `amount` to quantity for that product. Returns new quantity.

b) `apply_discount(conn, category, percent)` 
   → Reduces price by percent% for all products in that category.
   Returns number of products updated.

c) `remove_out_of_stock(conn)` 
   → Deletes products with quantity = 0. Returns count deleted.
"""

# YOUR CODE HERE


# --- Test ---
try:
    conn = create_inventory_db()
    
    new_qty = restock(conn, "Mouse", 50)
    assert new_qty == 250
    
    updated = apply_discount(conn, "Electronics", 10)
    assert updated == 3
    cursor = conn.cursor()
    cursor.execute("SELECT price FROM products WHERE name = 'Laptop'")
    assert abs(cursor.fetchone()[0] - 899.99) < 0.02  # ~10% off 999.99
    
    # Set a product to 0 quantity, then remove
    cursor.execute("UPDATE products SET quantity = 0 WHERE name = 'Lamp'")
    conn.commit()
    deleted = remove_out_of_stock(conn)
    assert deleted == 1
    
    conn.close()
    print("✅ Task 3 passed!")
except Exception as e:
    print(f"❌ Task 3 failed: {e}")


# ─── TASK 4: Transaction management ──────────
"""
Write a function `transfer_stock(conn, from_product, to_product, amount)`
that transfers stock from one product to another.

Requirements:
  - Both products must exist (raise ValueError if not)
  - Source must have enough quantity (raise ValueError if not)
  - Use a transaction: if any step fails, roll back ALL changes
  - Return tuple (from_new_qty, to_new_qty)
"""

# YOUR CODE HERE


# --- Test ---
try:
    conn = create_inventory_db()
    
    from_qty, to_qty = transfer_stock(conn, "Mouse", "Keyboard", 50)
    assert from_qty == 150  # 200 - 50
    assert to_qty == 200    # 150 + 50
    
    # Try to transfer more than available
    try:
        transfer_stock(conn, "Desk", "Chair", 100)
        assert False, "Should have raised ValueError"
    except ValueError:
        pass
    
    # Verify desk quantity unchanged after failed transfer
    cursor = conn.cursor()
    cursor.execute("SELECT quantity FROM products WHERE name = 'Desk'")
    assert cursor.fetchone()[0] == 30
    
    conn.close()
    print("✅ Task 4 passed!")
except Exception as e:
    print(f"❌ Task 4 failed: {e}")


# ─── TASK 5: Database helper class ───────────
"""
Write a class `ProductDB` that wraps sqlite3 with:
  - __init__(self, db_path=":memory:")  → connect and create table
  - add(self, name, category, price, qty) → insert, return id
  - get(self, id) → dict or None
  - list_all(self) → list of dicts
  - update(self, id, **kwargs) → update fields, return True/False
  - delete(self, id) → return True/False
  - stats(self) → {"total_products": N, "total_value": X, "categories": N}
  - close(self) → close connection
  
  Support context manager protocol (__enter__/__exit__).
"""

# YOUR CODE HERE


# --- Test ---
try:
    with ProductDB() as db:
        id1 = db.add("Widget", "Tools", 15.99, 100)
        id2 = db.add("Gadget", "Tools", 25.99, 50)
        id3 = db.add("Thingamajig", "Misc", 9.99, 200)
        
        assert db.get(id1)["name"] == "Widget"
        assert len(db.list_all()) == 3
        
        assert db.update(id1, price=19.99) is True
        assert db.get(id1)["price"] == 19.99
        
        assert db.delete(id3) is True
        assert db.get(id3) is None
        
        stats = db.stats()
        assert stats["total_products"] == 2
        assert stats["categories"] == 1  # Only "Tools" left
    
    print("✅ Task 5 passed!")
except Exception as e:
    print(f"❌ Task 5 failed: {e}")


print("\n🎯 All tasks attempted! Review results above.")

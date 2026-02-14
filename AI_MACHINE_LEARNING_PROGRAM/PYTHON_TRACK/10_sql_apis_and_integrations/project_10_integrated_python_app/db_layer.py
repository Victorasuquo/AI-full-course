"""
===========================================================
  🏗️ PROJECT 10: Database Layer
===========================================================
Provides SQLite-backed storage with ORM-like models.
"""

import sqlite3
from datetime import datetime


class Database:
    """SQLite database connection manager."""
    
    def __init__(self, db_path=":memory:"):
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute("PRAGMA foreign_keys = ON")
        self._create_tables()
    
    def _create_tables(self):
        """Initialize all database tables."""
        self.conn.executescript("""
            CREATE TABLE IF NOT EXISTS contacts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE,
                phone TEXT,
                category TEXT DEFAULT 'general',
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            
            CREATE TABLE IF NOT EXISTS interactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                contact_id INTEGER NOT NULL,
                type TEXT NOT NULL,
                description TEXT,
                date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (contact_id) REFERENCES contacts(id) ON DELETE CASCADE
            );
            
            CREATE TABLE IF NOT EXISTS tags (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL
            );
            
            CREATE TABLE IF NOT EXISTS contact_tags (
                contact_id INTEGER,
                tag_id INTEGER,
                PRIMARY KEY (contact_id, tag_id),
                FOREIGN KEY (contact_id) REFERENCES contacts(id) ON DELETE CASCADE,
                FOREIGN KEY (tag_id) REFERENCES tags(id) ON DELETE CASCADE
            );
        """)
        self.conn.commit()
    
    def execute(self, sql, params=()):
        cursor = self.conn.execute(sql, params)
        self.conn.commit()
        return cursor
    
    def fetchone(self, sql, params=()):
        row = self.conn.execute(sql, params).fetchone()
        return dict(row) if row else None
    
    def fetchall(self, sql, params=()):
        return [dict(r) for r in self.conn.execute(sql, params).fetchall()]
    
    def close(self):
        self.conn.close()
    
    def __enter__(self):
        return self
    
    def __exit__(self, *args):
        self.close()


class ContactRepository:
    """Data access for contacts."""
    
    def __init__(self, db):
        self.db = db
    
    def create(self, name, email=None, phone=None, category="general", notes=None):
        """Create a new contact."""
        cursor = self.db.execute(
            """INSERT INTO contacts (name, email, phone, category, notes)
               VALUES (?, ?, ?, ?, ?)""",
            (name, email, phone, category, notes)
        )
        return self.find_by_id(cursor.lastrowid)
    
    def find_by_id(self, id):
        """Find a contact by ID."""
        return self.db.fetchone("SELECT * FROM contacts WHERE id = ?", (id,))
    
    def find_all(self, limit=100, offset=0):
        """Get all contacts with pagination."""
        return self.db.fetchall(
            "SELECT * FROM contacts ORDER BY name LIMIT ? OFFSET ?",
            (limit, offset)
        )
    
    def search(self, query):
        """Search contacts by name or email."""
        pattern = f"%{query}%"
        return self.db.fetchall(
            "SELECT * FROM contacts WHERE name LIKE ? OR email LIKE ?",
            (pattern, pattern)
        )
    
    def find_by_category(self, category):
        """Get contacts in a category."""
        return self.db.fetchall(
            "SELECT * FROM contacts WHERE category = ? ORDER BY name",
            (category,)
        )
    
    def update(self, id, **kwargs):
        """Update a contact's fields."""
        if not kwargs:
            return None
        kwargs["updated_at"] = datetime.now().isoformat()
        set_clause = ", ".join(f"{k} = ?" for k in kwargs)
        values = list(kwargs.values()) + [id]
        self.db.execute(
            f"UPDATE contacts SET {set_clause} WHERE id = ?", values
        )
        return self.find_by_id(id)
    
    def delete(self, id):
        """Delete a contact."""
        self.db.execute("DELETE FROM contacts WHERE id = ?", (id,))
    
    def count(self):
        """Count total contacts."""
        result = self.db.fetchone("SELECT COUNT(*) as cnt FROM contacts")
        return result["cnt"] if result else 0
    
    def get_categories(self):
        """Get list of unique categories with counts."""
        return self.db.fetchall(
            "SELECT category, COUNT(*) as count FROM contacts GROUP BY category ORDER BY count DESC"
        )


class InteractionRepository:
    """Data access for contact interactions."""
    
    def __init__(self, db):
        self.db = db
    
    def add(self, contact_id, interaction_type, description=None):
        cursor = self.db.execute(
            "INSERT INTO interactions (contact_id, type, description) VALUES (?, ?, ?)",
            (contact_id, interaction_type, description)
        )
        return self.db.fetchone("SELECT * FROM interactions WHERE id = ?", (cursor.lastrowid,))
    
    def get_for_contact(self, contact_id):
        return self.db.fetchall(
            "SELECT * FROM interactions WHERE contact_id = ? ORDER BY date DESC",
            (contact_id,)
        )
    
    def get_recent(self, limit=10):
        return self.db.fetchall(
            """SELECT i.*, c.name as contact_name
               FROM interactions i
               JOIN contacts c ON i.contact_id = c.id
               ORDER BY i.date DESC LIMIT ?""",
            (limit,)
        )


class TagRepository:
    """Data access for tags."""
    
    def __init__(self, db):
        self.db = db
    
    def create(self, name):
        self.db.execute("INSERT OR IGNORE INTO tags (name) VALUES (?)", (name,))
        return self.db.fetchone("SELECT * FROM tags WHERE name = ?", (name,))
    
    def add_to_contact(self, contact_id, tag_name):
        tag = self.create(tag_name)
        self.db.execute(
            "INSERT OR IGNORE INTO contact_tags (contact_id, tag_id) VALUES (?, ?)",
            (contact_id, tag["id"])
        )
    
    def get_contact_tags(self, contact_id):
        return self.db.fetchall(
            """SELECT t.name FROM tags t
               JOIN contact_tags ct ON t.id = ct.tag_id
               WHERE ct.contact_id = ?""",
            (contact_id,)
        )
    
    def find_contacts_by_tag(self, tag_name):
        return self.db.fetchall(
            """SELECT c.* FROM contacts c
               JOIN contact_tags ct ON c.id = ct.contact_id
               JOIN tags t ON ct.tag_id = t.id
               WHERE t.name = ?""",
            (tag_name,)
        )


if __name__ == "__main__":
    # Quick demo
    with Database() as db:
        contacts = ContactRepository(db)
        interactions = InteractionRepository(db)
        tags = TagRepository(db)
        
        # Create contacts
        alice = contacts.create("Alice Smith", "alice@example.com", "555-0101", "friend")
        bob = contacts.create("Bob Jones", "bob@example.com", "555-0102", "work")
        
        # Add interactions
        interactions.add(alice["id"], "email", "Sent project update")
        interactions.add(bob["id"], "call", "Discussed proposal")
        
        # Tags
        tags.add_to_contact(alice["id"], "python")
        tags.add_to_contact(alice["id"], "developer")
        tags.add_to_contact(bob["id"], "python")
        
        print(f"Contacts: {contacts.count()}")
        print(f"Alice's tags: {[t['name'] for t in tags.get_contact_tags(alice['id'])]}")
        print(f"Python contacts: {[c['name'] for c in tags.find_contacts_by_tag('python')]}")
        print("✅ Database layer working!")

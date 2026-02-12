"""
===========================================================
🏗️ PROJECT 2: CONTACT LIST MANAGER
===========================================================
Week 2 | Final Project
Difficulty: ⭐⭐⭐ (Intermediate)
Estimated Time: 90-120 minutes
===========================================================

📋 REQUIREMENTS:
    Build a contact list manager using ONLY:
    strings, lists, tuples, booleans, and basic I/O.

    Features:
    1. Add a contact (name, phone, email, city)
    2. View all contacts (formatted table)
    3. Search contacts by name (partial match)
    4. Delete a contact by name
    5. Sort contacts (by name or by city)
    6. Show statistics (total contacts, cities)
    7. Exit

📌 DATA STRUCTURE:
    Each contact is a tuple: (name, phone, email, city)
    All contacts stored in a list: contacts = [...]

📌 EXPECTED INTERACTION:
    ══════════════════════════════════════
     📋 CONTACT LIST MANAGER
    ══════════════════════════════════════
     [1] Add Contact
     [2] View All Contacts
     [3] Search Contact
     [4] Delete Contact
     [5] Sort Contacts
     [6] Statistics
     [0] Exit
    ══════════════════════════════════════
    Choice: 1
    Name:  John Doe
    Phone: 555-1234
    Email: john@example.com
    City:  New York
    ✅ Contact added!

    Choice: 2
    ┌──────────────┬────────────┬──────────────────┬───────────┐
    │ Name         │ Phone      │ Email            │ City      │
    ├──────────────┼────────────┼──────────────────┼───────────┤
    │ John Doe     │ 555-1234   │ john@example.com │ New York  │
    └──────────────┴────────────┴──────────────────┴───────────┘

📌 YOUR IMPLEMENTATION:
===========================================================
"""


def display_menu():
    """Display the main menu."""
    # YOUR CODE HERE
    pass


def add_contact(contacts):
    """
    Add a new contact to the list.
    
    Args:
        contacts: List of contact tuples
    Returns:
        Updated contacts list
    """
    # YOUR CODE HERE
    # 1. Get name, phone, email, city from input()
    # 2. Validate: name not empty, email contains @
    # 3. Create tuple and append to contacts
    # 4. Return updated list
    pass


def view_contacts(contacts):
    """Display all contacts in a formatted table."""
    # YOUR CODE HERE
    # Handle empty list case
    # Print formatted table with headers and borders
    pass


def search_contacts(contacts):
    """Search contacts by name (partial, case-insensitive match)."""
    # YOUR CODE HERE
    # 1. Get search term from input
    # 2. Find all contacts where name contains the term
    # 3. Display matching contacts
    pass


def delete_contact(contacts):
    """Delete a contact by name."""
    # YOUR CODE HERE
    # 1. Get name from input
    # 2. Find and remove matching contact
    # 3. Confirm deletion
    pass


def sort_contacts(contacts):
    """Sort contacts by name or city."""
    # YOUR CODE HERE
    # 1. Ask: sort by [1] Name or [2] City
    # 2. Use sorted() with appropriate key
    # 3. Return sorted list
    pass


def show_statistics(contacts):
    """Show contact list statistics."""
    # YOUR CODE HERE
    # Total contacts, unique cities, contacts per city
    pass


def main():
    """Main program loop."""
    contacts = []
    
    # Pre-load some sample contacts for testing
    sample_contacts = [
        ("Alice Smith", "555-0101", "alice@email.com", "New York"),
        ("Bob Jones", "555-0202", "bob@email.com", "Chicago"),
        ("Charlie Brown", "555-0303", "charlie@email.com", "New York"),
    ]
    contacts.extend(sample_contacts)
    
    print("══════════════════════════════════════")
    print(" 📋 CONTACT LIST MANAGER")
    print("══════════════════════════════════════")
    
    # YOUR CODE HERE — main loop
    # 1. Display menu
    # 2. Get user choice
    # 3. Call appropriate function
    # 4. Loop until exit


if __name__ == "__main__":
    main()


# ─────────────────────────────────────────────────────────
# 🧪 TEST SCENARIOS:
# ─────────────────────────────────────────────────────────
"""
1. Add 3 contacts, view all — should show formatted table
2. Search "alice" — should find "Alice Smith" (case-insensitive)
3. Delete "Bob Jones" — should remove and confirm
4. Sort by city — contacts grouped by city
5. Statistics — show counts and unique cities
6. Add contact with invalid email — should reject
7. Search for non-existent name — should show "not found"
"""

# ─────────────────────────────────────────────────────────
# 🌟 BONUS CHALLENGES:
# ─────────────────────────────────────────────────────────
"""
1. Add "Edit Contact" feature
2. Prevent duplicate names
3. Validate phone number format
4. Add "Export to CSV" (write to file)
5. Add categories/tags to contacts
"""

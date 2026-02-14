"""
===========================================================
  📘 LESSON 8.2: SIMPLE MENU-DRIVEN APPS
===========================================================
Week 8 · Day 2 · ~60 min · Intermediate
===========================================================

Learning Objectives:
  1. Build interactive menu-driven CLI applications
  2. Implement the main loop / dispatch pattern
  3. Handle user input validation and error recovery
  4. Use dictionaries as command dispatchers
  5. Structure menus with clear user feedback
  6. Build nested/hierarchical menus
"""

# ─── 1. BASIC MENU LOOP ────────────────────────

print("=== Example 1: Basic menu loop pattern ===")

def basic_menu_demo():
    """Minimal menu-driven loop (simulated)."""
    
    def show_menu():
        print("\n╔════════════════════════╗")
        print("║   📋 TASK MANAGER     ║")
        print("╠════════════════════════╣")
        print("║ 1. Add task            ║")
        print("║ 2. View tasks          ║")
        print("║ 3. Remove task         ║")
        print("║ 0. Exit                ║")
        print("╚════════════════════════╝")
    
    # Simulated user inputs
    simulated_inputs = ["1", "2", "0"]
    tasks = []
    
    for user_input in simulated_inputs:
        show_menu()
        print(f"  [simulated input: {user_input}]")
        
        if user_input == "1":
            tasks.append("Sample task")
            print("  ✅ Task added!")
        elif user_input == "2":
            if tasks:
                for i, t in enumerate(tasks, 1):
                    print(f"  {i}. {t}")
            else:
                print("  📭 No tasks yet.")
        elif user_input == "0":
            print("  👋 Goodbye!")
            break
        else:
            print("  ⚠️  Invalid choice, try again.")

basic_menu_demo()


# ─── 2. DISPATCH PATTERN ───────────────────────

print("\n=== Example 2: Dictionary dispatch ===")

class ContactBook:
    """Contact book using dispatch pattern."""
    
    def __init__(self):
        self.contacts = {}
        self.commands = {
            "1": ("Add contact", self.add_contact),
            "2": ("Search contacts", self.search_contacts),
            "3": ("List all", self.list_contacts),
            "4": ("Delete contact", self.delete_contact),
            "0": ("Exit", None),
        }
    
    def show_menu(self):
        print("\n📇 CONTACT BOOK")
        print("-" * 30)
        for key, (label, _) in self.commands.items():
            print(f"  [{key}] {label}")
        print("-" * 30)
    
    def add_contact(self, name=None, phone=None):
        name = name or "John Doe"
        phone = phone or "555-0001"
        self.contacts[name] = phone
        print(f"  ✅ Added: {name} → {phone}")
    
    def search_contacts(self, query=None):
        query = query or ""
        matches = {k: v for k, v in self.contacts.items()
                   if query.lower() in k.lower()}
        if matches:
            for name, phone in matches.items():
                print(f"  📞 {name}: {phone}")
        else:
            print("  No contacts found.")
    
    def list_contacts(self):
        if not self.contacts:
            print("  📭 No contacts.")
            return
        for name, phone in sorted(self.contacts.items()):
            print(f"  {name}: {phone}")
    
    def delete_contact(self, name=None):
        name = name or "John Doe"
        if name in self.contacts:
            del self.contacts[name]
            print(f"  🗑  Deleted: {name}")
        else:
            print(f"  ⚠️  '{name}' not found.")
    
    def run_command(self, choice):
        if choice in self.commands:
            label, handler = self.commands[choice]
            if handler:
                handler()
                return True
            return False  # Exit
        print("  ⚠️  Invalid choice.")
        return True

# Demo
book = ContactBook()
book.add_contact("Alice", "555-1234")
book.add_contact("Bob", "555-5678")
book.list_contacts()
book.search_contacts("ali")


# ─── 3. INPUT VALIDATION HELPERS ───────────────

print("\n=== Example 3: Robust input helpers ===")

def get_validated_input(prompt, validator, error_msg="Invalid input"):
    """Get input that passes a validator function.
    
    Args:
        prompt: Prompt string to display.
        validator: Function that takes input and returns (valid, value).
        error_msg: Message to show on invalid input.
    
    Returns simulated value for demo.
    """
    # In real app: while True: try input()
    pass


def validate_int(value, min_val=None, max_val=None):
    """Validate an integer within bounds."""
    try:
        n = int(value)
        if min_val is not None and n < min_val:
            return False, f"Must be >= {min_val}"
        if max_val is not None and n > max_val:
            return False, f"Must be <= {max_val}"
        return True, n
    except ValueError:
        return False, "Not a valid integer"


def validate_choice(value, choices):
    """Validate that value is in allowed choices."""
    if value in choices:
        return True, value
    return False, f"Must be one of: {', '.join(choices)}"


def validate_non_empty(value):
    """Validate non-empty stripped string."""
    stripped = value.strip()
    if stripped:
        return True, stripped
    return False, "Cannot be empty"


# Demo validators
print(validate_int("42", min_val=1, max_val=100))     # (True, 42)
print(validate_int("abc"))                              # (False, "Not a valid integer")
print(validate_choice("b", ["a", "b", "c"]))           # (True, "b")
print(validate_non_empty("  hello  "))                  # (True, "hello")


# ─── 4. FORMATTED OUTPUT ───────────────────────

print("\n=== Example 4: Rich text formatting ===")

class TableFormatter:
    """Format data as ASCII tables."""
    
    @staticmethod
    def format_table(headers, rows, col_widths=None):
        """Format data as an ASCII table."""
        if col_widths is None:
            col_widths = []
            for i, h in enumerate(headers):
                max_w = len(str(h))
                for row in rows:
                    if i < len(row):
                        max_w = max(max_w, len(str(row[i])))
                col_widths.append(max_w + 2)
        
        # Header
        line = "+"
        for w in col_widths:
            line += "-" * w + "+"
        
        header_row = "|"
        for h, w in zip(headers, col_widths):
            header_row += f" {str(h):<{w-1}}" + "|"
        
        output = [line, header_row, line]
        
        # Data rows
        for row in rows:
            data_row = "|"
            for val, w in zip(row, col_widths):
                data_row += f" {str(val):<{w-1}}" + "|"
            output.append(data_row)
        
        output.append(line)
        return "\n".join(output)
    
    @staticmethod
    def progress_bar(current, total, width=30, fill="█", empty="░"):
        """Create an ASCII progress bar."""
        pct = current / total if total > 0 else 0
        filled = int(width * pct)
        bar = fill * filled + empty * (width - filled)
        return f"[{bar}] {pct:.0%} ({current}/{total})"

# Demo table
headers = ["ID", "Task", "Priority", "Status"]
rows = [
    [1, "Learn argparse", "High", "✅ Done"],
    [2, "Build CLI app", "High", "🔄 In Progress"],
    [3, "Write tests", "Medium", "📋 Todo"],
]
print(TableFormatter.format_table(headers, rows))

# Progress bar
print()
for i in range(0, 11, 2):
    print(f"  {TableFormatter.progress_bar(i, 10)}")


# ─── 5. NESTED MENUS ───────────────────────────

print("\n=== Example 5: Nested / hierarchical menus ===")

class MenuNode:
    """Represents a menu with possible sub-menus."""
    
    def __init__(self, title, items=None):
        self.title = title
        self.items = items or {}  # {key: (label, handler_or_MenuNode)}
    
    def add_item(self, key, label, handler):
        self.items[key] = (label, handler)
    
    def display(self):
        print(f"\n{'─' * 35}")
        print(f"  {self.title}")
        print(f"{'─' * 35}")
        for key, (label, _) in self.items.items():
            prefix = "📁" if isinstance(_, MenuNode) else "  "
            print(f"  [{key}] {prefix} {label}")
        print(f"  [0]    ← Back / Exit")
        print(f"{'─' * 35}")

# Build a hierarchical menu
settings_menu = MenuNode("⚙️  Settings")
settings_menu.add_item("1", "Theme", lambda: print("    Current theme: Dark"))
settings_menu.add_item("2", "Language", lambda: print("    Language: English"))

file_menu = MenuNode("📂 File Operations")
file_menu.add_item("1", "Open", lambda: print("    Opening..."))
file_menu.add_item("2", "Save", lambda: print("    Saving..."))

main_menu = MenuNode("🏠 Main Menu")
main_menu.add_item("1", "File Operations", file_menu)
main_menu.add_item("2", "Settings", settings_menu)
main_menu.add_item("3", "About", lambda: print("    CLI App v1.0"))

# Display hierarchy
main_menu.display()
file_menu.display()


# ─── 6. COLORED OUTPUT ─────────────────────────

print("\n=== Example 6: ANSI colors (terminal-aware) ===")

class Colors:
    """ANSI color codes for terminal output."""
    RESET   = "\033[0m"
    RED     = "\033[31m"
    GREEN   = "\033[32m"
    YELLOW  = "\033[33m"
    BLUE    = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN    = "\033[36m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    
    @classmethod
    def colorize(cls, text, color):
        return f"{color}{text}{cls.RESET}"
    
    @classmethod
    def success(cls, msg):
        return cls.colorize(f"✅ {msg}", cls.GREEN)
    
    @classmethod
    def error(cls, msg):
        return cls.colorize(f"❌ {msg}", cls.RED)
    
    @classmethod
    def warning(cls, msg):
        return cls.colorize(f"⚠️  {msg}", cls.YELLOW)
    
    @classmethod
    def info(cls, msg):
        return cls.colorize(f"ℹ️  {msg}", cls.CYAN)

print(Colors.success("Operation completed"))
print(Colors.error("File not found"))
print(Colors.warning("Low disk space"))
print(Colors.info("Processing 42 items..."))


# ─── KEY TAKEAWAYS ──────────────────────────────
"""
📌 KEY TAKEAWAYS:
 • The main loop + dispatch pattern is the core of menu-driven apps
 • Use dicts to map choices to handlers — cleaner than if/elif chains
 • Always validate user input with clear error messages
 • ASCII tables and progress bars improve the UX
 • Nested MenuNode trees enable hierarchical navigation
 • ANSI codes add color but test for terminal support first
 • Keep the UI layer separate from business logic

Next: exercise_simple_menu_driven_apps.py
"""

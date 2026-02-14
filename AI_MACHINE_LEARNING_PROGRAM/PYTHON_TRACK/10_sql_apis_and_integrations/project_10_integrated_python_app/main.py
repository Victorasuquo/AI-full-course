"""
===========================================================
  🏗️ PROJECT 10: Integrated Python App — Main Entry Point
===========================================================
A Contact Management System that integrates:
  - SQLite database (db_layer.py)
  - API client (api_client.py)
  - Data processing & reports (data_processing.py)

Usage:
  python main.py                  # Interactive menu
  python main.py --demo           # Run demo with sample data
  python main.py --report         # Generate report
  python main.py --export csv     # Export contacts
"""

import sys
import os

# Add project directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from db_layer import Database, ContactRepository, InteractionRepository, TagRepository
from api_client import APIClient
from data_processing import ContactAnalyzer, ReportGenerator, DataExporter


class ContactManagerApp:
    """Main application — ties all layers together."""
    
    def __init__(self, db_path=":memory:"):
        self.db = Database(db_path)
        self.contacts = ContactRepository(self.db)
        self.interactions = InteractionRepository(self.db)
        self.tags = TagRepository(self.db)
        self.api = APIClient()
        self.analyzer = ContactAnalyzer(self.contacts, self.interactions, self.tags)
        self.reporter = ReportGenerator(self.analyzer)
        self.exporter = DataExporter(self.contacts, self.tags)
    
    def seed_demo_data(self):
        """Populate with sample data for demo."""
        demo_contacts = [
            ("Alice Smith", "alice@example.com", "555-0101", "friend", "College roommate"),
            ("Bob Jones", "bob@test.com", "555-0102", "work", "Project manager"),
            ("Charlie Brown", "charlie@acme.com", "555-0103", "work", "Client contact"),
            ("Diana Prince", "diana@example.com", None, "friend", "Met at conference"),
            ("Eve Wilson", None, "555-0105", "family", None),
            ("Frank Castle", "frank@test.com", "555-0106", "work", "Engineer"),
            ("Grace Hopper", "grace@example.com", "555-0107", "mentor", "CS pioneer"),
            ("Henry Ford", "henry@acme.com", None, "work", None),
        ]
        
        for name, email, phone, cat, notes in demo_contacts:
            c = self.contacts.create(name, email, phone, cat, notes)
            
            # Add some interactions
            if email:
                self.interactions.add(c["id"], "email", f"Initial email to {name}")
            if phone:
                self.interactions.add(c["id"], "call", f"Introductory call with {name}")
        
        # Add tags
        tag_assignments = [
            (1, ["python", "developer", "tech"]),
            (2, ["manager", "project"]),
            (3, ["client", "acme"]),
            (4, ["tech", "speaker"]),
            (6, ["developer", "engineer"]),
            (7, ["mentor", "legend", "tech"]),
        ]
        for contact_id, tag_list in tag_assignments:
            for tag in tag_list:
                self.tags.add_to_contact(contact_id, tag)
        
        print(f"  ✅ Seeded {len(demo_contacts)} contacts with interactions and tags")
    
    def menu_loop(self):
        """Interactive menu-driven interface."""
        print("\n" + "=" * 50)
        print("  📇 CONTACT MANAGER")
        print("=" * 50)
        
        menu = {
            "1": ("List all contacts", self._list_contacts),
            "2": ("Add a contact", self._add_contact),
            "3": ("Search contacts", self._search_contacts),
            "4": ("View contact details", self._view_contact),
            "5": ("Enrich contact (API)", self._enrich_contact),
            "6": ("Add interaction", self._add_interaction),
            "7": ("Generate report", self._generate_report),
            "8": ("Export data", self._export_data),
            "9": ("Database stats", self._show_stats),
            "0": ("Exit", None),
        }
        
        while True:
            print("\n  ── MENU ──")
            for key, (label, _) in menu.items():
                print(f"  [{key}] {label}")
            
            choice = input("\n  Choose: ").strip()
            
            if choice == "0":
                print("  👋 Goodbye!")
                break
            
            action = menu.get(choice)
            if action and action[1]:
                try:
                    action[1]()
                except Exception as e:
                    print(f"  ❌ Error: {e}")
            else:
                print("  ⚠️  Invalid choice")
    
    def _list_contacts(self):
        contacts = self.contacts.find_all()
        if not contacts:
            print("  No contacts found.")
            return
        print(f"\n  {'ID':>4}  {'Name':<20}  {'Email':<25}  {'Category':<10}")
        print(f"  {'─'*4}  {'─'*20}  {'─'*25}  {'─'*10}")
        for c in contacts:
            print(f"  {c['id']:>4}  {c['name']:<20}  {c.get('email', 'N/A'):<25}  {c.get('category', ''):<10}")
    
    def _add_contact(self):
        name = input("  Name: ").strip()
        if not name:
            print("  ⚠️  Name required")
            return
        email = input("  Email (optional): ").strip() or None
        phone = input("  Phone (optional): ").strip() or None
        category = input("  Category [general]: ").strip() or "general"
        notes = input("  Notes (optional): ").strip() or None
        
        c = self.contacts.create(name, email, phone, category, notes)
        print(f"  ✅ Contact #{c['id']} created: {c['name']}")
    
    def _search_contacts(self):
        query = input("  Search: ").strip()
        results = self.contacts.search(query)
        if not results:
            print("  No results found.")
            return
        for c in results:
            print(f"  [{c['id']}] {c['name']} — {c.get('email', 'N/A')}")
    
    def _view_contact(self):
        try:
            id = int(input("  Contact ID: ").strip())
        except ValueError:
            print("  ⚠️  Invalid ID")
            return
        
        c = self.contacts.find_by_id(id)
        if not c:
            print("  ⚠️  Contact not found")
            return
        
        print(f"\n  ── Contact #{c['id']} ──")
        print(f"  Name:     {c['name']}")
        print(f"  Email:    {c.get('email', 'N/A')}")
        print(f"  Phone:    {c.get('phone', 'N/A')}")
        print(f"  Category: {c.get('category', 'N/A')}")
        print(f"  Notes:    {c.get('notes', 'N/A')}")
        
        contact_tags = self.tags.get_contact_tags(id)
        if contact_tags:
            print(f"  Tags:     {', '.join(t['name'] for t in contact_tags)}")
        
        history = self.interactions.get_for_contact(id)
        if history:
            print(f"\n  Interactions ({len(history)}):")
            for h in history[:5]:
                print(f"    [{h['type']}] {h.get('description', 'N/A')} — {h['date']}")
    
    def _enrich_contact(self):
        try:
            id = int(input("  Contact ID: ").strip())
        except ValueError:
            print("  ⚠️  Invalid ID")
            return
        
        c = self.contacts.find_by_id(id)
        if not c or not c.get("email"):
            print("  ⚠️  Contact not found or no email")
            return
        
        print(f"  🔍 Enriching {c['name']}...")
        result = self.api.enrich(c["email"])
        
        if result.get("status") == 200:
            data = result["data"]
            company = data.get("company", {})
            print(f"  Company:  {company.get('company', 'N/A')}")
            print(f"  Industry: {company.get('industry', 'N/A')}")
            print(f"  Size:     {company.get('size', 'N/A')}")
            
            social = data.get("social", [])
            if social:
                print(f"  Social:   {', '.join(social)}")
            
            # Update notes
            notes = c.get("notes", "") or ""
            notes += f"\n[Enriched] Company: {company.get('company', 'N/A')}"
            self.contacts.update(id, notes=notes.strip())
            self.interactions.add(id, "enrichment", "Contact enriched via API")
            print("  ✅ Contact updated with enrichment data")
        else:
            print(f"  ❌ API error: {result.get('error', 'Unknown')}")
    
    def _add_interaction(self):
        try:
            id = int(input("  Contact ID: ").strip())
        except ValueError:
            print("  ⚠️  Invalid ID")
            return
        
        c = self.contacts.find_by_id(id)
        if not c:
            print("  ⚠️  Contact not found")
            return
        
        itype = input("  Type (email/call/meeting/note): ").strip()
        desc = input("  Description: ").strip()
        
        self.interactions.add(id, itype, desc)
        print(f"  ✅ Interaction recorded for {c['name']}")
    
    def _generate_report(self):
        print(self.reporter.full_report())
    
    def _export_data(self):
        fmt = input("  Format (csv/json): ").strip().lower()
        if fmt == "csv":
            print(self.exporter.to_csv())
        elif fmt == "json":
            print(self.exporter.to_json())
        else:
            print("  ⚠️  Supported formats: csv, json")
    
    def _show_stats(self):
        overview = self.analyzer.overview()
        print(f"\n  📊 Database Statistics:")
        print(f"  Total contacts: {overview['total_contacts']}")
        print(f"  Categories: {overview['categories']}")
        print(f"  Recent interactions: {overview['recent_interactions']}")
        print(f"  API requests: {self.api.stats}")
    
    def close(self):
        self.db.close()


def main():
    args = sys.argv[1:]
    app = ContactManagerApp()
    
    try:
        if "--demo" in args:
            print("  🎯 Running demo mode...")
            app.seed_demo_data()
            app._list_contacts()
            app._generate_report()
        
        elif "--report" in args:
            app.seed_demo_data()
            print(app.reporter.full_report())
        
        elif "--export" in args:
            app.seed_demo_data()
            idx = args.index("--export")
            fmt = args[idx + 1] if idx + 1 < len(args) else "csv"
            if fmt == "json":
                print(app.exporter.to_json())
            else:
                print(app.exporter.to_csv())
        
        else:
            app.seed_demo_data()
            app.menu_loop()
    
    finally:
        app.close()


if __name__ == "__main__":
    main()

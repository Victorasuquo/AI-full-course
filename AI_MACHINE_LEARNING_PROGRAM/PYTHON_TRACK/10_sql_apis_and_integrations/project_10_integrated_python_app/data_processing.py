"""
===========================================================
  🏗️ PROJECT 10: Data Processing Layer
===========================================================
Provides data analysis, reporting, and export functions.
"""

import json
import math
from datetime import datetime


class ContactAnalyzer:
    """Analyzes contact data and generates insights."""
    
    def __init__(self, contacts_repo, interactions_repo, tags_repo):
        self.contacts = contacts_repo
        self.interactions = interactions_repo
        self.tags = tags_repo
    
    def overview(self):
        """Generate a high-level overview of the contact database."""
        all_contacts = self.contacts.find_all(limit=10000)
        categories = self.contacts.get_categories()
        recent = self.interactions.get_recent(limit=50)
        
        return {
            "total_contacts": len(all_contacts),
            "categories": {c["category"]: c["count"] for c in categories},
            "recent_interactions": len(recent),
            "generated_at": datetime.now().isoformat(),
        }
    
    def category_breakdown(self):
        """Detailed breakdown by category."""
        categories = self.contacts.get_categories()
        result = []
        
        for cat in categories:
            contacts = self.contacts.find_by_category(cat["category"])
            emails = sum(1 for c in contacts if c.get("email"))
            phones = sum(1 for c in contacts if c.get("phone"))
            
            result.append({
                "category": cat["category"],
                "count": cat["count"],
                "with_email": emails,
                "with_phone": phones,
                "completeness": round(
                    (emails + phones) / (cat["count"] * 2) * 100, 1
                ) if cat["count"] > 0 else 0,
            })
        
        return result
    
    def interaction_summary(self):
        """Summarize interactions by type."""
        recent = self.interactions.get_recent(limit=1000)
        by_type = {}
        by_contact = {}
        
        for i in recent:
            itype = i.get("type", "unknown")
            by_type[itype] = by_type.get(itype, 0) + 1
            
            cname = i.get("contact_name", "Unknown")
            by_contact[cname] = by_contact.get(cname, 0) + 1
        
        return {
            "by_type": by_type,
            "by_contact": dict(sorted(
                by_contact.items(), key=lambda x: -x[1]
            )[:10]),
            "total": len(recent),
        }
    
    def data_quality_report(self):
        """Assess data quality across contacts."""
        contacts = self.contacts.find_all(limit=10000)
        issues = []
        
        for c in contacts:
            contact_issues = []
            if not c.get("email"):
                contact_issues.append("missing_email")
            if not c.get("phone"):
                contact_issues.append("missing_phone")
            if not c.get("notes"):
                contact_issues.append("missing_notes")
            if c.get("category") == "general":
                contact_issues.append("uncategorized")
            
            if contact_issues:
                issues.append({
                    "contact": c["name"],
                    "id": c["id"],
                    "issues": contact_issues,
                })
        
        total = len(contacts)
        complete = total - len(issues)
        
        return {
            "total_contacts": total,
            "complete": complete,
            "incomplete": len(issues),
            "completeness_pct": round(complete / total * 100, 1) if total else 0,
            "issues": issues[:20],  # Top 20 issues
        }


class ReportGenerator:
    """Generates formatted text reports."""
    
    def __init__(self, analyzer):
        self.analyzer = analyzer
    
    def _bar(self, value, max_value, width=30, symbol="█"):
        """Generate a proportional bar."""
        bar_len = int(value / max_value * width) if max_value > 0 else 0
        return symbol * bar_len
    
    def _table(self, headers, rows):
        """Generate an ASCII table."""
        widths = [len(h) for h in headers]
        for row in rows:
            for i, val in enumerate(row):
                widths[i] = max(widths[i], len(str(val)))
        
        lines = []
        lines.append("┌" + "┬".join("─" * (w + 2) for w in widths) + "┐")
        lines.append("│" + "│".join(f" {h:^{widths[i]}} " for i, h in enumerate(headers)) + "│")
        lines.append("├" + "┼".join("─" * (w + 2) for w in widths) + "┤")
        for row in rows:
            cells = []
            for i, val in enumerate(row):
                if isinstance(val, (int, float)):
                    cells.append(f" {str(val):>{widths[i]}} ")
                else:
                    cells.append(f" {str(val):<{widths[i]}} ")
            lines.append("│" + "│".join(cells) + "│")
        lines.append("└" + "┴".join("─" * (w + 2) for w in widths) + "┘")
        return "\n".join(lines)
    
    def full_report(self):
        """Generate a comprehensive report."""
        lines = []
        
        lines.append("=" * 60)
        lines.append("  📊 CONTACT MANAGEMENT REPORT")
        lines.append(f"  Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        lines.append("=" * 60)
        
        # Overview
        overview = self.analyzer.overview()
        lines.append(f"\n📋 OVERVIEW")
        lines.append(f"  Total Contacts: {overview['total_contacts']}")
        lines.append(f"  Recent Interactions: {overview['recent_interactions']}")
        
        # Categories
        lines.append(f"\n📁 CATEGORIES")
        cats = self.analyzer.category_breakdown()
        if cats:
            max_count = max(c["count"] for c in cats)
            cat_rows = []
            for c in cats:
                cat_rows.append([
                    c["category"],
                    c["count"],
                    c["with_email"],
                    c["with_phone"],
                    f"{c['completeness']}%"
                ])
            lines.append(self._table(
                ["Category", "Count", "Email", "Phone", "Complete"],
                cat_rows
            ))
            
            lines.append("\n  Distribution:")
            for c in cats:
                bar = self._bar(c["count"], max_count)
                lines.append(f"    {c['category']:15s} │{bar} {c['count']}")
        
        # Interactions
        lines.append(f"\n💬 INTERACTIONS")
        interactions = self.analyzer.interaction_summary()
        if interactions["by_type"]:
            max_i = max(interactions["by_type"].values())
            for itype, count in interactions["by_type"].items():
                bar = self._bar(count, max_i, width=20)
                lines.append(f"    {itype:12s} │{bar} {count}")
        
        # Data Quality
        lines.append(f"\n🔍 DATA QUALITY")
        quality = self.analyzer.data_quality_report()
        lines.append(f"  Completeness: {quality['completeness_pct']}%")
        lines.append(f"  Complete records: {quality['complete']}/{quality['total_contacts']}")
        if quality["issues"]:
            lines.append(f"\n  Top Issues:")
            for issue in quality["issues"][:5]:
                lines.append(f"    • {issue['contact']}: {', '.join(issue['issues'])}")
        
        lines.append("\n" + "=" * 60)
        lines.append("  END OF REPORT")
        lines.append("=" * 60)
        
        return "\n".join(lines)


class DataExporter:
    """Export contacts in various formats."""
    
    def __init__(self, contacts_repo, tags_repo):
        self.contacts = contacts_repo
        self.tags = tags_repo
    
    def to_json(self, contacts=None):
        """Export contacts as JSON string."""
        if contacts is None:
            contacts = self.contacts.find_all(limit=10000)
        
        for contact in contacts:
            tags = self.tags.get_contact_tags(contact["id"])
            contact["tags"] = [t["name"] for t in tags]
        
        return json.dumps(contacts, indent=2, default=str)
    
    def to_csv(self, contacts=None):
        """Export contacts as CSV string."""
        if contacts is None:
            contacts = self.contacts.find_all(limit=10000)
        
        if not contacts:
            return ""
        
        headers = ["id", "name", "email", "phone", "category", "notes"]
        lines = [",".join(headers)]
        
        for c in contacts:
            row = []
            for h in headers:
                val = str(c.get(h, ""))
                if "," in val or '"' in val:
                    val = f'"{val}"'
                row.append(val)
            lines.append(",".join(row))
        
        return "\n".join(lines)
    
    def to_vcard(self, contact):
        """Export a single contact as vCard format."""
        parts = contact.get("name", "").split(" ", 1)
        first = parts[0] if parts else ""
        last = parts[1] if len(parts) > 1 else ""
        
        vcard = [
            "BEGIN:VCARD",
            "VERSION:3.0",
            f"N:{last};{first};;;",
            f"FN:{contact.get('name', '')}",
        ]
        if contact.get("email"):
            vcard.append(f"EMAIL:{contact['email']}")
        if contact.get("phone"):
            vcard.append(f"TEL:{contact['phone']}")
        if contact.get("notes"):
            vcard.append(f"NOTE:{contact['notes']}")
        vcard.append("END:VCARD")
        
        return "\n".join(vcard)


if __name__ == "__main__":
    from db_layer import Database, ContactRepository, InteractionRepository, TagRepository
    
    with Database() as db:
        contacts = ContactRepository(db)
        interactions = InteractionRepository(db)
        tags = TagRepository(db)
        
        # Seed data
        for name, email, cat in [
            ("Alice Smith", "alice@example.com", "friend"),
            ("Bob Jones", "bob@test.com", "work"),
            ("Charlie Brown", None, "general"),
        ]:
            c = contacts.create(name, email, category=cat)
            interactions.add(c["id"], "email", f"Initial contact with {name}")
        
        # Analyze
        analyzer = ContactAnalyzer(contacts, interactions, tags)
        reporter = ReportGenerator(analyzer)
        exporter = DataExporter(contacts, tags)
        
        print(reporter.full_report())
        print(f"\nCSV:\n{exporter.to_csv()}")
        print("\n✅ Data processing working!")

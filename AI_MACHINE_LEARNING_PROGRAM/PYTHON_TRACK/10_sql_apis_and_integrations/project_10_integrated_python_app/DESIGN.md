# 🏗️ Project 10: Integrated Python App

## 📋 Overview
A **Contact Management System** that integrates databases, APIs, and data
processing into a complete, layered application — the capstone project for
the 10-week Python Track.

## 🏛️ Architecture
```
┌───────────────────────────────────────┐
│          main.py (CLI Interface)      │ ← Presentation Layer
├───────────────────────────────────────┤
│  data_processing.py                   │ ← Business / Analysis Layer
│  (ContactAnalyzer, ReportGenerator,   │
│   DataExporter)                       │
├───────────────────────────────────────┤
│  db_layer.py          api_client.py   │ ← Data Access Layer
│  (Database,           (MockAPI,       │
│   ContactRepository,   APIClient,     │
│   InteractionRepo,     caching,       │
│   TagRepository)       retries)       │
├───────────────────────────────────────┤
│  SQLite               Mock HTTP API   │ ← Infrastructure
└───────────────────────────────────────┘
```

## 📂 Project Structure
```
project_10_integrated_python_app/
├── DESIGN.md           # This file — architecture & design docs
├── main.py             # CLI entry point with interactive menu
├── db_layer.py         # SQLite database + repository classes
├── api_client.py       # Mock API client with caching & retries
└── data_processing.py  # Analytics, reports, and data export
```

## 🚀 How to Run
```bash
# Interactive mode (menu-driven)
python main.py

# Demo mode — seed data and show report
python main.py --demo

# Generate report only
python main.py --report

# Export contacts
python main.py --export csv
python main.py --export json
```

## ✨ Features

### Database Layer (`db_layer.py`)
- SQLite with context manager support
- Contact CRUD (Create, Read, Update, Delete)
- Interaction tracking (email, call, meeting)
- Tag system with many-to-many relationships
- Search and category filtering
- Pagination support

### API Client (`api_client.py`)
- Mock external API (works offline)
- Contact enrichment (company info, social profiles)
- Email verification
- Response caching with TTL
- Automatic retry with backoff
- Request statistics

### Data Processing (`data_processing.py`)
- Contact analytics and insights
- Category breakdown with completeness scores
- Interaction summaries
- Data quality assessment
- Text-based report generation (tables, bar charts)
- Export to CSV, JSON, and vCard formats

### Main App (`main.py`)
- Interactive CLI menu
- All features accessible through menu options
- Demo data seeding
- Command-line arguments for automation

## 🎯 Learning Goals
1. **Layered Architecture** — Separate concerns across modules
2. **Repository Pattern** — Abstract data access from business logic
3. **API Integration** — Handle external data sources with caching
4. **Data Processing** — Analyze and transform structured data
5. **CLI Interface** — Build user-friendly terminal applications
6. **Integration Testing** — Verify components work together

## 📝 Grading Rubric
| Criteria                          | Points |
|-----------------------------------|--------|
| Database schema & CRUD operations | 15     |
| Repository pattern implementation | 10     |
| API client with caching/retry     | 15     |
| Data analysis & reporting         | 15     |
| CLI interface & user experience   | 10     |
| Code organization & architecture  | 15     |
| Error handling throughout         | 10     |
| Export functionality              | 10     |
| **Total**                         | **100**|

## 🌟 Stretch Goals
- [ ] Add SQLite full-text search (FTS5)
- [ ] Implement contact import from CSV/JSON files
- [ ] Add real API calls (with fallback to mock)
- [ ] Implement async operations with asyncio
- [ ] Add unit tests for all layers
- [ ] Create a simple web interface with `http.server`
- [ ] Add contact deduplication (fuzzy name matching)
- [ ] Implement undo/redo for contact modifications

## 🔗 Course Skills Used
| Week | Skill Applied                    |
|------|----------------------------------|
| 1    | Variables, input/output          |
| 2    | Lists, dicts, string formatting  |
| 3    | Control flow, functions          |
| 4    | Comprehensions, decorators       |
| 5    | OOP, classes, inheritance        |
| 6    | File I/O, JSON, error handling   |
| 7    | Testing concepts, project structure|
| 8    | CLI, argparse, menus             |
| 9    | Data analysis, statistics        |
| 10   | SQLite, APIs, architecture       |

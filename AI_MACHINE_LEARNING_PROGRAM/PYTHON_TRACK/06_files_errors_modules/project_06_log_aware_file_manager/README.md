# 🚀 Project 06 — Log-Aware File Manager

## 📋 Overview
A command-line file management tool that demonstrates file I/O (text, CSV, JSON),
custom exceptions, logging, and context managers — all Week 6 concepts in one project.

## 🏗️ File Structure
```
project_06_log_aware_file_manager/
├── file_manager.py    ← Main application (FileManager class + CLI)
└── README.md          ← This file
```

## ▶️ How to Run
```bash
cd project_06_log_aware_file_manager
python file_manager.py
```

## ✨ Features

### File Operations
- **Read/Write text files** with encoding support
- **Read/Write CSV** files (DictReader/DictWriter style)
- **Read/Write JSON** files (nested structures)
- **Copy, move, delete** files with safety checks
- **Search** files by glob pattern (recursive)
- **File info** — size, dates, extension metadata

### Error Handling
- Custom exception hierarchy (`FileManagerError` base)
- `FileNotFoundErr`, `FileAlreadyExistsError`, `InvalidFormatError`
- All errors caught, logged, and reported cleanly

### Logging
- Dual output: console (INFO+) and file (DEBUG+)
- Timestamped log file (`file_manager.log`)
- All operations logged with context
- Warnings for destructive operations (delete)

### Tracking
- Operation history with timestamps
- Workspace statistics (files, sizes, extensions)

## 📊 Concepts Demonstrated

| Concept | Where |
|---------|-------|
| Text File I/O | `read_text()`, `write_text()`, `append_text()` |
| CSV I/O | `read_csv()`, `write_csv()` |
| JSON I/O | `read_json()`, `write_json()` |
| Custom Exceptions | `FileManagerError` hierarchy |
| Exception Handling | Every operation wrapped in try/except |
| Logging | `setup_logger()`, dual handlers |
| pathlib | Path resolution, glob, metadata |
| Context Manager pattern | Resource cleanup |
| OOP | `FileManager` class with encapsulation |

## 📊 Grading Rubric

| Criteria | Points |
|----------|--------|
| Text file read/write/append operations | 10 |
| CSV read/write with DictReader/Writer | 15 |
| JSON read/write with nested structures | 15 |
| Custom exception hierarchy (3+ classes) | 15 |
| Proper try/except in all operations | 10 |
| Logging setup (console + file, levels) | 15 |
| File management (copy, move, delete, search) | 10 |
| Code quality & documentation | 10 |
| **Total** | **100** |

## 🎯 Stretch Goals
- [ ] Add a `convert()` method (CSV ↔ JSON)
- [ ] Implement file encryption/decryption
- [ ] Add a `watch()` mode that monitors directory changes
- [ ] Support YAML and TOML files
- [ ] Add file compression (zip/tar)
- [ ] Create an interactive menu (like Project 5)

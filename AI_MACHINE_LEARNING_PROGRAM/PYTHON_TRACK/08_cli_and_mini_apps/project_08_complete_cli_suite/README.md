# 🧰 Project 8 — Complete CLI Suite

## Overview
Build a modular, extensible command-line toolbox that demonstrates Week 8 skills:
argument parsing, menu systems, configuration, error handling, and clean code organization.

## Project Structure
```
project_08_complete_cli_suite/
├── README.md
└── cli_toolbox/
    ├── main.py                 ← Entry point, parser, dispatch
    ├── commands/
    │   ├── __init__.py
    │   └── calculator_command.py  ← calc eval/convert/stats
    └── utils/
        ├── __init__.py
        └── helpers.py           ← Table formatter, colors, progress
```

## How to Run

```bash
cd project_08_complete_cli_suite

# Evaluate expressions
python -m cli_toolbox.main calc eval "2 + 3 * 4"

# Unit conversion
python -m cli_toolbox.main calc convert 100 km mi

# Statistics
python -m cli_toolbox.main calc stats 10 20 30 40 50

# Help
python -m cli_toolbox.main --help
python -m cli_toolbox.main calc --help
```

## Features

### Calculator Command (`calc`)
| Sub-command | Description                   | Example                         |
|-------------|-------------------------------|---------------------------------|
| `eval`      | Evaluate math expression      | `calc eval "2+3*4" -p 2`       |
| `convert`   | Unit conversion               | `calc convert 100 km mi`       |
| `stats`     | Statistics on numbers         | `calc stats 1 2 3 4 5`         |

### Utilities
- **Table Formatter** — Auto-sized ASCII tables
- **ANSI Colors** — Colorized terminal output
- **Progress Bar** — Visual progress indicator
- **Confirm Prompt** — Safe yes/no user prompts

## Extending the Toolbox
1. Create a new file in `commands/` (e.g., `text_command.py`)
2. Implement a class with `name`, `setup_parser()`, and `execute()`
3. Register it in `main.py`'s command dict

## Grading Rubric

| Criteria                          | Points |
|-----------------------------------|--------|
| argparse with subcommands works   | 20     |
| Calculator command (3 sub-cmds)   | 20     |
| Error handling (user-friendly)    | 15     |
| Modular structure (commands/)     | 15     |
| Utility helpers (table, colors)   | 15     |
| Clean code & docstrings           | 15     |
| **Total**                         | **100**|

## Stretch Goals
- [ ] Add a `text` command (word count, find/replace, case conversion)
- [ ] Add a `file` command (list, search, rename, organize)
- [ ] Add config file support (`.cli_toolbox.ini`)
- [ ] Add command history and auto-complete
- [ ] Add an interactive (REPL) mode
- [ ] Add unit tests for all commands
- [ ] Package with pyproject.toml and make installable

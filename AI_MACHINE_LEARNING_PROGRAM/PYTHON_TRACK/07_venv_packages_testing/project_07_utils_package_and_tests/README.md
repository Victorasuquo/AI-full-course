# 📦 Project 7 — Utils Package & Tests

## Overview
Build a **reusable Python package** (`utils`) with two modules and comprehensive
unit tests. This project puts Week 7 concepts into practice: packaging, testing,
TDD, and project structure.

## Project Structure
```
project_07_utils_package_and_tests/
├── README.md
├── demo.py              ← Quick demo of all functions
├── utils/
│   ├── __init__.py      ← Package init with __all__ & public API
│   ├── math_utils.py    ← Statistics & numeric helpers
│   └── string_utils.py  ← Text processing & formatting
└── tests/
    ├── test_math_utils.py   ← 30+ tests for math_utils
    └── test_string_utils.py ← 25+ tests for string_utils
```

## How to Run

```bash
# Run the demo
cd project_07_utils_package_and_tests
python demo.py

# Run all tests
python -m pytest tests/ -v

# Run with coverage
python -m pytest tests/ --cov=utils --cov-report=term-missing

# Run a specific test file
python -m pytest tests/test_math_utils.py -v

# Run a specific test class
python -m pytest tests/test_math_utils.py::TestMean -v
```

## Features

### math_utils
| Function        | Description                                    |
|-----------------|------------------------------------------------|
| `mean()`        | Arithmetic mean of a sequence                  |
| `median()`      | Median value (handles even/odd length)         |
| `mode()`        | Most common value (tie → smallest)             |
| `std_dev()`     | Population or sample standard deviation        |
| `clamp()`       | Restrict a value to a range                    |
| `factorial()`   | n! for non-negative integers                   |
| `is_prime()`    | Primality test using 6k±1 optimization         |
| `fibonacci_seq()`| First n Fibonacci numbers                     |

### string_utils
| Function         | Description                                   |
|------------------|-----------------------------------------------|
| `slugify()`      | URL-friendly slug from text                   |
| `truncate()`     | Shorten text with suffix ("…")                |
| `word_count()`   | Case-insensitive word frequency dict          |
| `title_case()`   | Smart title case (lowers "a", "the", etc.)    |
| `reverse_words()`| Reverse word order                            |
| `caesar_cipher()`| Caesar cipher encrypt/decrypt                 |

## Grading Rubric

| Criteria                          | Points |
|-----------------------------------|--------|
| All functions implemented & work  | 30     |
| Package structure correct         | 15     |
| `__init__.py` with `__all__`      | 10     |
| 50+ unit tests pass               | 25     |
| Tests cover edge cases & errors   | 10     |
| Clean code, docstrings, types     | 10     |
| **Total**                         | **100**|

## Stretch Goals
- [ ] Add a `file_utils.py` module (read/write helpers)
- [ ] Add `pyproject.toml` and make it pip-installable
- [ ] Add type hints and run `mypy` with no errors
- [ ] Achieve 100% test coverage
- [ ] Add a CLI entry point with `argparse`
- [ ] Publish to TestPyPI

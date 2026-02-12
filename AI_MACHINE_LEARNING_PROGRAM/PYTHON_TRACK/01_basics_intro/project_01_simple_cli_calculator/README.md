# 🧮 Project 01: Simple CLI Calculator

## Overview
Build a fully functional command-line calculator in Python using only the concepts learned in Week 1 (print, input, variables, types, operators, functions).

## Usage
```bash
cd project_01_simple_cli_calculator
python calculator_app.py
```

## Features
- [x] Addition, Subtraction, Multiplication, Division
- [x] Floor Division, Modulo, Exponentiation
- [x] Input validation (handles non-numeric input)
- [x] Division by zero handling
- [x] Calculation history
- [x] Clean formatted output (4 decimal places)
- [x] Menu-driven interface with loop

## Test Cases
| Input | Operation | Expected Output |
|-------|-----------|-----------------|
| 15, 7.5 | Addition | 22.5000 |
| 100, 7 | Division | 14.2857 |
| 10, 0 | Division | Error: Cannot divide by zero |
| 2, 32 | Power | 4294967296.0000 |
| "abc" | Any | "Please enter a valid number" |

## Skills Practiced
- `print()` with formatting
- `input()` and type conversion
- Variables and data types
- Arithmetic operators
- Functions (def, return)
- Loops (while True)
- Error handling basics (try/except)

## Grading Rubric
| Criteria | Points |
|----------|--------|
| All 7 operations work correctly | 30 |
| Input validation (non-numbers) | 15 |
| Division by zero handled | 10 |
| Functions used for each operation | 15 |
| History feature works | 10 |
| Clean formatted output | 10 |
| Code follows PEP 8 | 10 |
| **Total** | **100** |

## Submission
1. Complete `calculator_app.py`
2. Test with all test cases above
3. Push to your GitHub repository
4. Submit the repository link

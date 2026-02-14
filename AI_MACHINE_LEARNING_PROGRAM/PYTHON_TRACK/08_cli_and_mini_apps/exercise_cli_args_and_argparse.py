"""
===========================================================
✏️  EXERCISE 8.1: CLI ARGUMENTS & ARGPARSE
===========================================================
Week 8 | Practice | 5 Tasks
Ref: cli_args_and_argparse.py
===========================================================
"""

import argparse

# ─────────────────────────────────────────────
# TASK 1 — File Converter CLI Parser
# ─────────────────────────────────────────────
# Build build_converter_parser() that returns a parser for:
#   converter input.csv -o output.json -f json
#   converter input.csv -f csv --delimiter ";"
#   converter input.csv --pretty --verbose
#
# Arguments:
#   input_file   (positional, required)
#   -o/--output  (optional, default: stdout)
#   -f/--format  (choices: json, csv, xml, default: json)
#   --delimiter  (default: ",")
#   --pretty     (flag)
#   -v/--verbose (flag)
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    p = build_converter_parser()
    args = p.parse_args(["data.csv", "-f", "json", "--pretty", "-v"])
    assert args.input_file == "data.csv"
    assert args.format == "json"
    assert args.pretty == True
    assert args.verbose == True
    
    args2 = p.parse_args(["data.csv"])
    assert args2.format == "json"
    assert args2.pretty == False
    print("✅ Task 1 passed!")
except Exception as e:
    print(f"❌ Task 1 failed: {e}")


# ─────────────────────────────────────────────
# TASK 2 — Subcommand CLI (git-like)
# ─────────────────────────────────────────────
# Build build_notes_cli() with subcommands:
#   notes add "My note" --tag important --tag work
#   notes list --tag work --limit 10
#   notes search "query" --case-sensitive
#   notes delete 42 --force
#
# "add": text (positional), --tag (append, multiple)
# "list": --tag (optional), --limit (int, default 20)
# "search": query (positional), --case-sensitive (flag)
# "delete": id (int), --force (flag)
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    p = build_notes_cli()
    
    args = p.parse_args(["add", "My note", "--tag", "important", "--tag", "work"])
    assert args.command == "add"
    assert args.text == "My note"
    assert args.tag == ["important", "work"]
    
    args = p.parse_args(["list", "--limit", "5"])
    assert args.command == "list"
    assert args.limit == 5
    
    args = p.parse_args(["search", "python", "--case-sensitive"])
    assert args.command == "search"
    assert args.query == "python"
    assert args.case_sensitive == True
    
    args = p.parse_args(["delete", "42", "--force"])
    assert args.command == "delete"
    assert args.id == 42
    assert args.force == True
    
    print("✅ Task 2 passed!")
except Exception as e:
    print(f"❌ Task 2 failed: {e}")


# ─────────────────────────────────────────────
# TASK 3 — Custom Argument Types
# ─────────────────────────────────────────────
# Write custom type functions:
#   date_type(s) → datetime.date  ("YYYY-MM-DD")
#   port_type(s) → int (1-65535)
#   email_type(s) → str (must contain @ and .)
#   path_type(s) → str (must be a valid-looking path)
#
# Each should raise argparse.ArgumentTypeError on invalid.
# ─────────────────────────────────────────────

from datetime import date

# YOUR CODE HERE


# ── Test ──
try:
    assert date_type("2024-01-15") == date(2024, 1, 15)
    assert port_type("8080") == 8080
    assert email_type("user@example.com") == "user@example.com"
    
    try:
        date_type("not-a-date")
        assert False, "Should raise"
    except argparse.ArgumentTypeError:
        pass
    
    try:
        port_type("99999")
        assert False, "Should raise"
    except argparse.ArgumentTypeError:
        pass
    
    try:
        email_type("notanemail")
        assert False, "Should raise"
    except argparse.ArgumentTypeError:
        pass
    
    print("✅ Task 3 passed!")
except Exception as e:
    print(f"❌ Task 3 failed: {e}")


# ─────────────────────────────────────────────
# TASK 4 — Argument Dispatcher
# ─────────────────────────────────────────────
# Write a class CLIDispatcher that:
#   - Registers command handlers: register(name, handler, parser_setup_fn)
#   - Builds the argparse parser with subcommands
#   - Dispatches parsed args to the right handler
#   - handler receives the argparse Namespace
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    dispatcher = CLIDispatcher("myapp", "My CLI app")
    
    results = []
    
    def setup_greet(parser):
        parser.add_argument("name")
        parser.add_argument("--loud", action="store_true")
    
    def handle_greet(args):
        msg = f"Hello, {args.name}!"
        if args.loud:
            msg = msg.upper()
        results.append(msg)
    
    def setup_calc(parser):
        parser.add_argument("a", type=int)
        parser.add_argument("b", type=int)
        parser.add_argument("--op", default="add")
    
    def handle_calc(args):
        if args.op == "add":
            results.append(args.a + args.b)
        elif args.op == "mul":
            results.append(args.a * args.b)
    
    dispatcher.register("greet", handle_greet, setup_greet)
    dispatcher.register("calc", handle_calc, setup_calc)
    
    dispatcher.dispatch(["greet", "Alice", "--loud"])
    dispatcher.dispatch(["calc", "3", "4", "--op", "mul"])
    
    assert results[0] == "HELLO, ALICE!"
    assert results[1] == 12
    print("✅ Task 4 passed!")
except Exception as e:
    print(f"❌ Task 4 failed: {e}")


# ─────────────────────────────────────────────
# TASK 5 — Help Text Generator
# ─────────────────────────────────────────────
# Write generate_man_page(parser) that takes an argparse
# parser and returns a formatted man-page style string:
#
# NAME
#     myapp — Description here
#
# SYNOPSIS
#     myapp [OPTIONS] arg1 arg2
#
# OPTIONS
#     -h, --help     Show help
#     -v, --verbose  Enable verbose output
#     ...
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    p = argparse.ArgumentParser(prog="myapp", description="My cool app")
    p.add_argument("input", help="Input file")
    p.add_argument("-v", "--verbose", action="store_true", help="Verbose output")
    p.add_argument("-o", "--output", help="Output file")
    
    man = generate_man_page(p)
    assert "NAME" in man
    assert "myapp" in man
    assert "SYNOPSIS" in man or "USAGE" in man
    assert "verbose" in man.lower()
    print("✅ Task 5 passed!")
except Exception as e:
    print(f"❌ Task 5 failed: {e}")

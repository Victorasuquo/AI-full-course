"""
===========================================================
  📘 LESSON 8.1: CLI ARGUMENTS & ARGPARSE
===========================================================
Week 8 · Day 1 · ~60 min · Intermediate
===========================================================

Learning Objectives:
  1. Understand sys.argv for raw command-line arguments
  2. Build robust CLIs with the argparse module
  3. Define positional args, optional flags, and sub-commands
  4. Add help text, types, choices, and default values
  5. Handle mutually exclusive groups and argument validation
  6. Structure reusable CLI patterns
"""

# ─── 1. RAW CLI ARGS WITH sys.argv ─────────────

import sys

# sys.argv is a list: ["script.py", "arg1", "arg2", ...]
# Index 0 is always the script name.

print("=== Example 1: sys.argv basics ===")
print(f"Script name: {sys.argv[0]}")
print(f"All args: {sys.argv}")
# Note: Running standalone → sys.argv = ['cli_args_and_argparse.py']

# Manual parsing (fragile — don't do this in production!)
def parse_manual():
    """Quick-and-dirty manual parsing."""
    args = sys.argv[1:]
    options = {}
    positional = []
    i = 0
    while i < len(args):
        if args[i].startswith("--"):
            key = args[i].lstrip("-")
            if i + 1 < len(args) and not args[i + 1].startswith("-"):
                options[key] = args[i + 1]
                i += 2
            else:
                options[key] = True
                i += 1
        else:
            positional.append(args[i])
            i += 1
    return positional, options

# positional, opts = parse_manual()


# ─── 2. ARGPARSE FUNDAMENTALS ──────────────────

import argparse

print("\n=== Example 2: Basic argparse ===")

def build_basic_parser():
    """Create a simple argument parser."""
    parser = argparse.ArgumentParser(
        prog="greet",
        description="A friendly greeting tool",
        epilog="Example: greet Alice --shout",
    )
    
    # Positional argument (required)
    parser.add_argument("name", help="Name of the person to greet")
    
    # Optional arguments (flags)
    parser.add_argument("-s", "--shout", action="store_true",
                        help="Print greeting in uppercase")
    parser.add_argument("-r", "--repeat", type=int, default=1,
                        help="Number of times to repeat (default: 1)")
    
    return parser

# Simulate CLI input for demonstration
demo_parser = build_basic_parser()
demo_args = demo_parser.parse_args(["Alice", "--shout", "-r", "3"])
print(f"Name: {demo_args.name}")
print(f"Shout: {demo_args.shout}")
print(f"Repeat: {demo_args.repeat}")

greeting = f"Hello, {demo_args.name}!"
if demo_args.shout:
    greeting = greeting.upper()
for _ in range(demo_args.repeat):
    print(greeting)


# ─── 3. ARGUMENT TYPES & CHOICES ───────────────

print("\n=== Example 3: Types, choices, defaults ===")

def build_converter_parser():
    parser = argparse.ArgumentParser(prog="convert")
    
    parser.add_argument("value", type=float,
                        help="Numeric value to convert")
    
    parser.add_argument("-f", "--from-unit", dest="from_unit",
                        choices=["km", "mi", "m", "ft"],
                        required=True, help="Source unit")
    
    parser.add_argument("-t", "--to-unit", dest="to_unit",
                        choices=["km", "mi", "m", "ft"],
                        required=True, help="Target unit")
    
    parser.add_argument("-p", "--precision", type=int, default=2,
                        help="Decimal precision (default: 2)")
    
    return parser

conv_parser = build_converter_parser()
args = conv_parser.parse_args(["100", "-f", "km", "-t", "mi", "-p", "4"])
print(f"Convert {args.value} {args.from_unit} → {args.to_unit} (precision={args.precision})")


# ─── 4. MUTUALLY EXCLUSIVE GROUPS ──────────────

print("\n=== Example 4: Mutually exclusive args ===")

def build_output_parser():
    parser = argparse.ArgumentParser(prog="process")
    parser.add_argument("input_file", help="Input file path")
    
    # --verbose and --quiet cannot be used together
    verbosity = parser.add_mutually_exclusive_group()
    verbosity.add_argument("-v", "--verbose", action="store_true",
                           help="Show detailed output")
    verbosity.add_argument("-q", "--quiet", action="store_true",
                           help="Suppress all output")
    
    parser.add_argument("-o", "--output", default="-",
                        help="Output file (default: stdout)")
    return parser

out_parser = build_output_parser()
args = out_parser.parse_args(["data.csv", "--verbose"])
print(f"Input: {args.input_file}, Verbose: {args.verbose}, Quiet: {args.quiet}")


# ─── 5. SUBCOMMANDS (SUB-PARSERS) ──────────────

print("\n=== Example 5: Subcommands ===")

def build_git_like_parser():
    """Build a CLI with subcommands like git add / git commit."""
    parser = argparse.ArgumentParser(prog="myapp")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Subcommand: init
    init_parser = subparsers.add_parser("init", help="Initialize a new project")
    init_parser.add_argument("project_name", help="Name of the project")
    init_parser.add_argument("--template", default="basic",
                             choices=["basic", "web", "api"],
                             help="Project template")
    
    # Subcommand: build
    build_parser = subparsers.add_parser("build", help="Build the project")
    build_parser.add_argument("--release", action="store_true",
                              help="Build in release mode")
    build_parser.add_argument("--target", default="all",
                              help="Build target")
    
    # Subcommand: test
    test_parser = subparsers.add_parser("test", help="Run tests")
    test_parser.add_argument("--coverage", action="store_true")
    test_parser.add_argument("pattern", nargs="?", default="*",
                             help="Test file pattern")
    
    return parser

git_parser = build_git_like_parser()

# Simulate different subcommands
for cmd in ["init myproject --template web",
            "build --release",
            "test --coverage"]:
    args = git_parser.parse_args(cmd.split())
    print(f"  Command: {args.command} → {args}")


# ─── 6. CUSTOM VALIDATION ──────────────────────

print("\n=== Example 6: Custom type & validation ===")

def positive_int(value):
    """Custom argparse type for positive integers."""
    try:
        ivalue = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"'{value}' is not a valid integer")
    if ivalue <= 0:
        raise argparse.ArgumentTypeError(f"'{value}' must be positive")
    return ivalue


def valid_file(path):
    """Custom type that checks if file exists."""
    import os
    if not os.path.exists(path):
        raise argparse.ArgumentTypeError(f"File not found: {path}")
    return path


def build_validated_parser():
    parser = argparse.ArgumentParser(prog="batch")
    parser.add_argument("--batch-size", type=positive_int, default=10,
                        help="Batch size (must be positive)")
    parser.add_argument("--workers", type=positive_int, default=4,
                        help="Number of worker threads")
    parser.add_argument("--name", type=str,
                        help="Job name (alphanumeric)")
    return parser

val_parser = build_validated_parser()
args = val_parser.parse_args(["--batch-size", "32", "--workers", "8"])
print(f"Batch size: {args.batch_size}, Workers: {args.workers}")


# ─── 7. FULL CLI APP PATTERN ───────────────────

print("\n=== Example 7: Complete CLI app pattern ===")

def create_app_parser():
    parser = argparse.ArgumentParser(
        prog="taskmaster",
        description="📋 TaskMaster — Command-line task manager",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  taskmaster add "Buy groceries" --priority high
  taskmaster list --status pending
  taskmaster done 3
  taskmaster export --format json
        """,
    )
    
    parser.add_argument("--version", action="version", version="%(prog)s 1.0.0")
    parser.add_argument("--debug", action="store_true", help="Enable debug mode")
    
    sub = parser.add_subparsers(dest="action", required=False)
    
    # add
    add_p = sub.add_parser("add", help="Add a new task")
    add_p.add_argument("title", help="Task title")
    add_p.add_argument("-p", "--priority", choices=["low", "medium", "high"],
                       default="medium")
    add_p.add_argument("-d", "--due", help="Due date (YYYY-MM-DD)")
    
    # list
    list_p = sub.add_parser("list", help="List tasks")
    list_p.add_argument("-s", "--status", choices=["all", "pending", "done"],
                        default="all")
    list_p.add_argument("-n", "--limit", type=int, help="Max tasks to show")
    
    # done
    done_p = sub.add_parser("done", help="Mark task as complete")
    done_p.add_argument("task_id", type=int, help="ID of task to complete")
    
    return parser

app_parser = create_app_parser()
for cmd in ['add "Study Python" -p high',
            'list -s pending -n 10',
            'done 5']:
    # Simple split (doesn't handle quoted strings perfectly)
    tokens = cmd.split()
    args = app_parser.parse_args(tokens)
    print(f"  {args}")


# ─── KEY TAKEAWAYS ──────────────────────────────
"""
📌 KEY TAKEAWAYS:
 • sys.argv gives raw access but is fragile for complex CLIs
 • argparse provides: types, choices, defaults, help, subcommands
 • Use add_argument() for positional args and --flags
 • add_mutually_exclusive_group() prevents conflicting flags
 • Subparsers let you build git-like multi-command CLIs
 • Custom type= functions handle validation elegantly
 • Always include prog, description, and epilog with examples

Next: exercise_cli_args_and_argparse.py
"""

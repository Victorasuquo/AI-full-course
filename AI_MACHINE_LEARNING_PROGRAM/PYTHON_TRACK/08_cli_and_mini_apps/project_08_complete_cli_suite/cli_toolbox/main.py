#!/usr/bin/env python3
"""
main.py — Entry point for the CLI Toolbox.

Usage:
    python -m cli_toolbox.main calc eval "2 + 3"
    python -m cli_toolbox.main calc convert 100 km mi
    python -m cli_toolbox.main calc stats 1 2 3 4 5
"""

import argparse
import sys

from cli_toolbox.commands.calculator_command import CalculatorCommand
from cli_toolbox.utils.helpers import colorize


def build_parser():
    """Build the main argument parser with all commands."""
    parser = argparse.ArgumentParser(
        prog="cli_toolbox",
        description="🧰 CLI Toolbox — A collection of useful command-line tools",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  cli_toolbox calc eval "2 + 3 * 4"
  cli_toolbox calc convert 100 km mi
  cli_toolbox calc stats 10 20 30 40 50

Add more commands by creating modules in cli_toolbox/commands/.
        """,
    )
    
    parser.add_argument("--version", action="version", version="cli_toolbox 1.0.0")
    parser.add_argument("--no-color", action="store_true",
                        help="Disable colored output")
    parser.add_argument("-v", "--verbose", action="store_true",
                        help="Enable verbose output")
    
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Register all commands
    commands = {
        "calc": CalculatorCommand,
        # Add more commands here:
        # "file": FileCommand,
        # "text": TextCommand,
    }
    
    for name, cmd_class in commands.items():
        cmd_class.setup_parser(subparsers)
    
    return parser, commands


def main(argv=None):
    """Main entry point."""
    parser, commands = build_parser()
    args = parser.parse_args(argv)
    
    if not args.command:
        parser.print_help()
        return 0
    
    if args.command in commands:
        try:
            return commands[args.command].execute(args)
        except KeyboardInterrupt:
            print(colorize("\n⚠️  Interrupted", "yellow"))
            return 130
        except Exception as e:
            print(colorize(f"❌ Error: {e}", "red"))
            if args.verbose:
                import traceback
                traceback.print_exc()
            return 1
    else:
        print(f"Unknown command: {args.command}")
        return 1


if __name__ == "__main__":
    sys.exit(main())

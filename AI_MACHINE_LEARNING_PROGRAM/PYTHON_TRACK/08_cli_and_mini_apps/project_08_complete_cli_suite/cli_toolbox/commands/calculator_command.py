"""
calculator_command.py — A multi-function calculator CLI command.

Supports: basic arithmetic, unit conversion, and statistics.
"""

import math
import argparse


class CalculatorCommand:
    """Calculator with sub-operations: calc, convert, stats."""
    
    name = "calc"
    help = "Calculator operations (arithmetic, conversion, statistics)"
    
    # ─── Parser Setup ─────────────────────────
    
    @classmethod
    def setup_parser(cls, subparsers):
        """Add the 'calc' command and its sub-commands."""
        parser = subparsers.add_parser(cls.name, help=cls.help)
        sub = parser.add_subparsers(dest="calc_action")
        
        # calc eval "2 + 3"
        eval_p = sub.add_parser("eval", help="Evaluate an expression")
        eval_p.add_argument("expression", help="Math expression to evaluate")
        eval_p.add_argument("-p", "--precision", type=int, default=4,
                            help="Decimal precision (default: 4)")
        
        # calc convert 100 km mi
        conv_p = sub.add_parser("convert", help="Unit conversion")
        conv_p.add_argument("value", type=float, help="Value to convert")
        conv_p.add_argument("from_unit", help="Source unit")
        conv_p.add_argument("to_unit", help="Target unit")
        
        # calc stats 1 2 3 4 5
        stats_p = sub.add_parser("stats", help="Statistics on numbers")
        stats_p.add_argument("numbers", nargs="+", type=float,
                             help="Numbers to analyse")
        
        return parser
    
    # ─── Handlers ─────────────────────────────
    
    @classmethod
    def execute(cls, args):
        """Dispatch to the right sub-handler."""
        if args.calc_action == "eval":
            return cls.do_eval(args)
        elif args.calc_action == "convert":
            return cls.do_convert(args)
        elif args.calc_action == "stats":
            return cls.do_stats(args)
        else:
            print("Usage: calc {eval|convert|stats} ...")
            return 1
    
    @classmethod
    def do_eval(cls, args):
        """Safely evaluate a math expression."""
        allowed = set("0123456789+-*/.() ")
        expr = args.expression
        if not all(ch in allowed for ch in expr):
            print(f"❌ Invalid characters in expression: {expr}")
            return 1
        try:
            result = eval(expr, {"__builtins__": {}}, {"math": math})
            print(f"  {expr} = {round(result, args.precision)}")
            return 0
        except Exception as e:
            print(f"❌ Error: {e}")
            return 1
    
    @classmethod
    def do_convert(cls, args):
        """Convert between units."""
        conversions = {
            ("km", "mi"): 0.621371,
            ("mi", "km"): 1.60934,
            ("m", "ft"): 3.28084,
            ("ft", "m"): 0.3048,
            ("kg", "lb"): 2.20462,
            ("lb", "kg"): 0.453592,
            ("c", "f"): lambda v: v * 9 / 5 + 32,
            ("f", "c"): lambda v: (v - 32) * 5 / 9,
        }
        key = (args.from_unit.lower(), args.to_unit.lower())
        if key not in conversions:
            print(f"❌ Unknown conversion: {args.from_unit} → {args.to_unit}")
            print(f"   Supported: {', '.join(f'{a}→{b}' for a, b in conversions)}")
            return 1
        
        factor = conversions[key]
        if callable(factor):
            result = factor(args.value)
        else:
            result = args.value * factor
        
        print(f"  {args.value} {args.from_unit} = {result:.4f} {args.to_unit}")
        return 0
    
    @classmethod
    def do_stats(cls, args):
        """Calculate statistics for a list of numbers."""
        nums = args.numbers
        n = len(nums)
        
        avg = sum(nums) / n
        sorted_nums = sorted(nums)
        if n % 2 == 0:
            median = (sorted_nums[n // 2 - 1] + sorted_nums[n // 2]) / 2
        else:
            median = sorted_nums[n // 2]
        
        variance = sum((x - avg) ** 2 for x in nums) / n
        std = math.sqrt(variance)
        
        print(f"  Count:   {n}")
        print(f"  Sum:     {sum(nums):.4f}")
        print(f"  Mean:    {avg:.4f}")
        print(f"  Median:  {median:.4f}")
        print(f"  Std Dev: {std:.4f}")
        print(f"  Min:     {min(nums):.4f}")
        print(f"  Max:     {max(nums):.4f}")
        return 0

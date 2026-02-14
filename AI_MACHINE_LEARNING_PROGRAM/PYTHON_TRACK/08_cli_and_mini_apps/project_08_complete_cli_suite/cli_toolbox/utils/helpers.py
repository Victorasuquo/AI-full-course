"""
helpers.py — Shared formatting and utility functions for the CLI toolbox.
"""


# ─── ANSI Colors ─────────────────────────────

COLORS = {
    "reset": "\033[0m",
    "red": "\033[31m",
    "green": "\033[32m",
    "yellow": "\033[33m",
    "blue": "\033[34m",
    "cyan": "\033[36m",
    "bold": "\033[1m",
    "dim": "\033[2m",
}


def colorize(text, color="reset"):
    """Wrap text with ANSI color codes."""
    code = COLORS.get(color, COLORS["reset"])
    return f"{code}{text}{COLORS['reset']}"


# ─── Table Formatting ────────────────────────

def format_table(headers, rows):
    """Format data as an ASCII table.
    
    Args:
        headers: List of column header strings.
        rows: List of row tuples/lists.
    
    Returns:
        Formatted table string.
    """
    # Calculate column widths
    widths = [len(str(h)) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            if i < len(widths):
                widths[i] = max(widths[i], len(str(cell)))
    
    # Build separator line
    sep = "+" + "+".join("-" * (w + 2) for w in widths) + "+"
    
    # Header row
    header = "|" + "|".join(f" {str(h):<{w}} " for h, w in zip(headers, widths)) + "|"
    
    # Data rows
    lines = [sep, header, sep]
    for row in rows:
        data = "|" + "|".join(
            f" {str(cell):<{w}} " for cell, w in zip(row, widths)
        ) + "|"
        lines.append(data)
    lines.append(sep)
    
    return "\n".join(lines)


# ─── Progress Bar ────────────────────────────

def progress_bar(current, total, width=30, label=""):
    """Create an ASCII progress bar string."""
    if total <= 0:
        pct = 0
    else:
        pct = current / total
    filled = int(width * pct)
    bar = "█" * filled + "░" * (width - filled)
    prefix = f"{label}: " if label else ""
    return f"{prefix}[{bar}] {pct:.0%} ({current}/{total})"


# ─── User Prompts ────────────────────────────

def confirm_prompt(message, default=False):
    """Ask user for yes/no confirmation.
    
    In non-interactive mode, returns the default.
    """
    suffix = "[Y/n]" if default else "[y/N]"
    try:
        answer = input(f"{message} {suffix}: ").strip().lower()
        if not answer:
            return default
        return answer in ("y", "yes")
    except (EOFError, KeyboardInterrupt):
        return default

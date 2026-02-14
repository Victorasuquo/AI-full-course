"""
===========================================================
  📘 LESSON 9.5: SIMPLE VISUALIZATION (MATPLOTLIB)
===========================================================
Week 9 · Day 5 · ~60 min · Intermediate
===========================================================

Learning Objectives:
  1. Install and import matplotlib
  2. Create line, bar, scatter, and pie charts
  3. Customize labels, titles, colors, legends
  4. Create subplots (multiple charts)
  5. Save figures to files
  6. Build text-based charts (no matplotlib fallback)

NOTE: pip install matplotlib
"""

import random
import math

# ─── 1. TEXT-BASED CHARTS (NO DEPENDENCIES) ───

print("=== Example 1: Text-based bar chart ===")

def text_bar_chart(data, title="", width=40, symbol="█"):
    """Create a horizontal bar chart in the terminal.
    
    data: dict of {label: value} or list of (label, value)
    """
    if isinstance(data, dict):
        items = list(data.items())
    else:
        items = list(data)
    
    if not items:
        return
    
    max_val = max(v for _, v in items)
    max_label = max(len(str(l)) for l, _ in items)
    
    if title:
        print(f"\n  {title}")
        print(f"  {'─' * (max_label + width + 15)}")
    
    for label, value in items:
        bar_len = int(value / max_val * width) if max_val > 0 else 0
        bar = symbol * bar_len
        print(f"  {str(label):>{max_label}s} │{bar} {value}")

sales = {"Mon": 120, "Tue": 180, "Wed": 150, "Thu": 200, "Fri": 250, "Sat": 310, "Sun": 280}
text_bar_chart(sales, "📊 Daily Sales")


# ─── 2. TEXT SCATTER PLOT ──────────────────────

print("\n=== Example 2: Text scatter plot ===")

def text_scatter(x_data, y_data, width=50, height=20, title=""):
    """Create a simple text-based scatter plot."""
    if not x_data or not y_data:
        return
    
    x_min, x_max = min(x_data), max(x_data)
    y_min, y_max = min(y_data), max(y_data)
    x_range = x_max - x_min or 1
    y_range = y_max - y_min or 1
    
    # Create grid
    grid = [[" " for _ in range(width)] for _ in range(height)]
    
    for x, y in zip(x_data, y_data):
        col = int((x - x_min) / x_range * (width - 1))
        row = height - 1 - int((y - y_min) / y_range * (height - 1))
        row = max(0, min(height - 1, row))
        col = max(0, min(width - 1, col))
        grid[row][col] = "●"
    
    if title:
        print(f"\n  {title}")
    
    # Print with axis
    for i, row in enumerate(grid):
        y_label = f"{y_max - i * y_range / (height - 1):6.1f}" if i % 4 == 0 else "      "
        print(f"  {y_label} │{''.join(row)}")
    
    print(f"         └{'─' * width}")
    print(f"          {x_min:<{width // 2}.1f}{x_max:>{width // 2}.1f}")

# Demo
random.seed(42)
x = [random.gauss(50, 15) for _ in range(50)]
y = [xi * 0.8 + random.gauss(0, 10) for xi in x]
text_scatter(x, y, title="📈 Correlation Plot")


# ─── 3. TEXT LINE CHART ────────────────────────

print("\n=== Example 3: Text line chart ===")

def text_line_chart(data, width=50, height=15, title=""):
    """Create a text-based line chart."""
    if not data:
        return
    
    min_val = min(data)
    max_val = max(data)
    val_range = max_val - min_val or 1
    
    if title:
        print(f"\n  {title}")
    
    for row in range(height):
        threshold = max_val - row * val_range / (height - 1)
        y_label = f"{threshold:6.1f}" if row % 3 == 0 else "      "
        line = ""
        for val in data:
            if abs(val - threshold) <= val_range / (height * 2):
                line += "─"
            elif val > threshold:
                line += "│" if abs(val - threshold) < val_range / height else " "
            else:
                line += " "
        # Sample to width
        if len(line) > width:
            step = len(line) / width
            line = "".join(line[int(i * step)] for i in range(width))
        print(f"  {y_label} │{line}")
    
    print(f"         └{'─' * min(len(data), width)}")

# Sine wave
sine_data = [math.sin(i * 0.1) * 10 + 10 for i in range(100)]
text_line_chart(sine_data, title="📉 Sine Wave")


# ─── 4. TEXT HISTOGRAM ─────────────────────────

print("\n=== Example 4: Text histogram ===")

def text_histogram(data, bins=10, width=40, title=""):
    """Create a text-based histogram."""
    if not data:
        return
    
    min_val = min(data)
    max_val = max(data)
    bin_width = (max_val - min_val) / bins
    
    counts = [0] * bins
    for val in data:
        idx = min(int((val - min_val) / bin_width), bins - 1)
        counts[idx] += 1
    
    max_count = max(counts) if counts else 1
    
    if title:
        print(f"\n  {title}")
    
    for i, count in enumerate(counts):
        low = min_val + i * bin_width
        high = low + bin_width
        bar = "█" * int(count / max_count * width)
        print(f"  {low:7.1f}-{high:.1f} │{bar} ({count})")

random.seed(42)
normal_data = [random.gauss(100, 15) for _ in range(500)]
text_histogram(normal_data, bins=12, title="📊 Normal Distribution")


# ─── 5. TEXT PIE CHART ─────────────────────────

print("\n=== Example 5: Text pie chart ===")

def text_pie_chart(data, title=""):
    """Create a text-based pie chart representation."""
    if isinstance(data, dict):
        items = list(data.items())
    else:
        items = list(data)
    
    total = sum(v for _, v in items)
    if total == 0:
        return
    
    symbols = "█▓▒░◆◇●○■□"
    
    if title:
        print(f"\n  {title}")
        print(f"  {'─' * 40}")
    
    bar_width = 30
    for i, (label, value) in enumerate(items):
        pct = value / total * 100
        bar = symbols[i % len(symbols)] * int(pct / 100 * bar_width)
        print(f"  {symbols[i % len(symbols)]} {label:12s}: {value:>6} ({pct:5.1f}%) {bar}")
    
    print(f"  {'─' * 40}")
    print(f"    Total: {total}")

languages = {
    "Python": 35,
    "JavaScript": 25,
    "TypeScript": 15,
    "Java": 12,
    "Go": 8,
    "Other": 5,
}
text_pie_chart(languages, "🥧 Programming Languages Survey")


# ─── 6. MATPLOTLIB (WHEN AVAILABLE) ───────────

print("\n=== Example 6: Matplotlib (if installed) ===")

try:
    import matplotlib
    matplotlib.use("Agg")  # Non-interactive backend
    import matplotlib.pyplot as plt
    
    # Line chart
    x = list(range(1, 13))
    y = [random.randint(80, 120) for _ in x]
    
    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    fig.suptitle("Data Visualization Examples", fontsize=14)
    
    # Line plot
    axes[0, 0].plot(x, y, marker="o", color="steelblue")
    axes[0, 0].set_title("Monthly Revenue")
    axes[0, 0].set_xlabel("Month")
    axes[0, 0].set_ylabel("Revenue ($K)")
    axes[0, 0].grid(True, alpha=0.3)
    
    # Bar chart
    categories = ["A", "B", "C", "D", "E"]
    values = [23, 45, 56, 78, 33]
    axes[0, 1].bar(categories, values, color=["#2196F3", "#4CAF50", "#FF9800", "#F44336", "#9C27B0"])
    axes[0, 1].set_title("Category Comparison")
    
    # Scatter plot
    xs = [random.gauss(50, 15) for _ in range(100)]
    ys = [x * 0.6 + random.gauss(20, 8) for x in xs]
    axes[1, 0].scatter(xs, ys, alpha=0.5, c="coral", edgecolors="gray")
    axes[1, 0].set_title("Scatter Plot")
    axes[1, 0].set_xlabel("X")
    axes[1, 0].set_ylabel("Y")
    
    # Pie chart
    sizes = [35, 25, 20, 15, 5]
    labels = ["Python", "JS", "TS", "Java", "Other"]
    axes[1, 1].pie(sizes, labels=labels, autopct="%1.1f%%", startangle=90)
    axes[1, 1].set_title("Language Share")
    
    plt.tight_layout()
    plt.savefig("/tmp/week9_demo_chart.png", dpi=100)
    print("  ✅ Chart saved to /tmp/week9_demo_chart.png")
    plt.close()

except ImportError:
    print("  ⚠️  matplotlib not installed — text charts above work as fallback")
    print("  Install with: pip install matplotlib")


# ─── KEY TAKEAWAYS ──────────────────────────────
"""
📌 KEY TAKEAWAYS:
 • Text charts work everywhere — no dependencies needed
 • text_bar_chart(), text_scatter(), text_histogram() for terminal viz
 • matplotlib: plt.plot(), plt.bar(), plt.scatter(), plt.pie()
 • plt.subplots() creates grids of charts
 • Always add titles, labels, and legends
 • plt.savefig() exports to PNG/PDF/SVG
 • Use Agg backend for non-interactive (script/server) use

Next: exercise_simple_visualization_matplotlib.py
"""

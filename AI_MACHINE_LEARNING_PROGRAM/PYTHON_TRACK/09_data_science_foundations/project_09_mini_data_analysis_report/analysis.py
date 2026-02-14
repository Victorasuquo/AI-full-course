"""
===========================================================
  🏗️ PROJECT 09: MINI DATA ANALYSIS REPORT
===========================================================
Analyze a sample dataset and produce a text-based report
with statistics and visualizations.

This script:
  1. Generates/loads sample data (sales records)
  2. Cleans the data
  3. Computes descriptive statistics
  4. Creates text-based visualizations
  5. Outputs a formatted report

Usage:
  python analysis.py
  python analysis.py --output report_output.txt
"""

import random
import math
import sys
from datetime import datetime, date, timedelta


# ══════════════════════════════════════════════
#  DATA GENERATION
# ══════════════════════════════════════════════

def generate_sales_data(n=200, seed=42):
    """Generate sample sales data with some messy values."""
    random.seed(seed)
    
    products = ["Widget A", "Widget B", "Gadget X", "Gadget Y", "Tool Z"]
    regions = ["North", "South", "East", "West"]
    reps = ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank"]
    
    records = []
    start_date = date(2024, 1, 1)
    
    for i in range(n):
        sale_date = start_date + timedelta(days=random.randint(0, 364))
        product = random.choice(products)
        region = random.choice(regions)
        rep = random.choice(reps)
        quantity = random.randint(1, 50)
        
        # Base price depends on product
        base_prices = {"Widget A": 25, "Widget B": 40, "Gadget X": 75,
                       "Gadget Y": 100, "Tool Z": 55}
        price = base_prices[product] * (1 + random.gauss(0, 0.1))
        revenue = round(quantity * price, 2)
        
        record = {
            "id": i + 1,
            "date": sale_date.isoformat(),
            "product": product,
            "region": region,
            "rep": rep,
            "quantity": quantity,
            "unit_price": round(price, 2),
            "revenue": revenue,
        }
        
        # Introduce some messy data (~5%)
        if random.random() < 0.03:
            record["revenue"] = None  # Missing revenue
        if random.random() < 0.02:
            record["quantity"] = -abs(record["quantity"])  # Negative quantity
        if random.random() < 0.02:
            record["rep"] = "  " + record["rep"].upper() + "  "  # Messy name
        
        records.append(record)
    
    return records


# ══════════════════════════════════════════════
#  DATA CLEANING
# ══════════════════════════════════════════════

def clean_data(records):
    """Clean and validate sales data."""
    cleaned = []
    issues = []
    
    for rec in records:
        record = dict(rec)  # Copy
        row_issues = []
        
        # Clean rep name
        if isinstance(record["rep"], str):
            record["rep"] = record["rep"].strip().title()
        
        # Fix negative quantities
        if isinstance(record["quantity"], (int, float)) and record["quantity"] < 0:
            row_issues.append(f"Row {record['id']}: Negative quantity → absolute value")
            record["quantity"] = abs(record["quantity"])
        
        # Handle missing revenue
        if record["revenue"] is None:
            if record["quantity"] and record["unit_price"]:
                record["revenue"] = round(record["quantity"] * record["unit_price"], 2)
                row_issues.append(f"Row {record['id']}: Missing revenue → recalculated")
            else:
                row_issues.append(f"Row {record['id']}: Missing revenue → skipped")
                issues.extend(row_issues)
                continue
        
        cleaned.append(record)
        issues.extend(row_issues)
    
    return cleaned, issues


# ══════════════════════════════════════════════
#  STATISTICS
# ══════════════════════════════════════════════

def calc_mean(values):
    return sum(values) / len(values) if values else 0

def calc_median(values):
    s = sorted(values)
    n = len(s)
    if n == 0:
        return 0
    mid = n // 2
    return (s[mid - 1] + s[mid]) / 2 if n % 2 == 0 else s[mid]

def calc_std(values):
    if len(values) < 2:
        return 0
    m = calc_mean(values)
    return math.sqrt(sum((x - m) ** 2 for x in values) / (len(values) - 1))

def calc_percentile(values, p):
    s = sorted(values)
    k = (len(s) - 1) * p / 100
    f = int(k)
    c = f + 1
    if c >= len(s):
        return s[-1]
    return s[f] + (k - f) * (s[c] - s[f])


def descriptive_stats(values, label=""):
    """Compute comprehensive descriptive statistics."""
    return {
        "label": label,
        "count": len(values),
        "mean": round(calc_mean(values), 2),
        "median": round(calc_median(values), 2),
        "std_dev": round(calc_std(values), 2),
        "min": min(values),
        "max": max(values),
        "q1": round(calc_percentile(values, 25), 2),
        "q3": round(calc_percentile(values, 75), 2),
        "total": round(sum(values), 2),
    }


def group_by(records, key):
    """Group records by a key field."""
    groups = {}
    for rec in records:
        k = rec[key]
        groups.setdefault(k, []).append(rec)
    return groups


# ══════════════════════════════════════════════
#  TEXT VISUALIZATIONS
# ══════════════════════════════════════════════

def bar_chart(data, title="", width=40, symbol="█"):
    """Generate horizontal bar chart string."""
    if isinstance(data, dict):
        items = list(data.items())
    else:
        items = list(data)
    
    if not items:
        return ""
    
    max_val = max(abs(v) for _, v in items)
    max_label = max(len(str(l)) for l, _ in items)
    
    lines = []
    if title:
        lines.append(f"\n  {title}")
        lines.append(f"  {'─' * (max_label + width + 15)}")
    
    for label, value in items:
        bar_len = int(abs(value) / max_val * width) if max_val > 0 else 0
        bar = symbol * bar_len
        lines.append(f"  {str(label):>{max_label}s} │{bar} {value:,.0f}")
    
    return "\n".join(lines)


def table(headers, rows, title=""):
    """Generate formatted ASCII table."""
    widths = [len(h) for h in headers]
    for row in rows:
        for i, val in enumerate(row):
            widths[i] = max(widths[i], len(str(val)))
    
    lines = []
    if title:
        lines.append(f"\n  {title}")
    
    # Top border
    lines.append("  ┌" + "┬".join("─" * (w + 2) for w in widths) + "┐")
    # Header
    lines.append("  │" + "│".join(f" {h:^{widths[i]}} " for i, h in enumerate(headers)) + "│")
    # Separator
    lines.append("  ├" + "┼".join("─" * (w + 2) for w in widths) + "┤")
    # Data
    for row in rows:
        cells = []
        for i, val in enumerate(row):
            if isinstance(val, (int, float)):
                cells.append(f" {str(val):>{widths[i]}} ")
            else:
                cells.append(f" {str(val):<{widths[i]}} ")
        lines.append("  │" + "│".join(cells) + "│")
    # Bottom
    lines.append("  └" + "┴".join("─" * (w + 2) for w in widths) + "┘")
    
    return "\n".join(lines)


def histogram(values, bins=10, width=40, title=""):
    """Generate text histogram."""
    if not values:
        return ""
    
    mn, mx = min(values), max(values)
    bin_width = (mx - mn) / bins
    counts = [0] * bins
    
    for v in values:
        idx = min(int((v - mn) / bin_width), bins - 1)
        counts[idx] += 1
    
    max_count = max(counts)
    lines = []
    if title:
        lines.append(f"\n  {title}")
    
    for i, count in enumerate(counts):
        low = mn + i * bin_width
        high = low + bin_width
        bar = "█" * int(count / max_count * width)
        lines.append(f"  {low:8.0f}-{high:<8.0f} │{bar} ({count})")
    
    return "\n".join(lines)


# ══════════════════════════════════════════════
#  REPORT GENERATION
# ══════════════════════════════════════════════

def generate_report(records):
    """Generate the full analysis report."""
    report = []
    
    def section(title):
        report.append(f"\n{'═' * 60}")
        report.append(f"  {title}")
        report.append(f"{'═' * 60}")
    
    # ── Header ──
    report.append("=" * 60)
    report.append("  📊 SALES DATA ANALYSIS REPORT")
    report.append(f"  Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    report.append("=" * 60)
    
    # ── 1. Data Overview ──
    section("1. DATA OVERVIEW")
    raw_count = len(records)
    cleaned, issues = clean_data(records)
    
    report.append(f"\n  Total raw records: {raw_count}")
    report.append(f"  Clean records:     {len(cleaned)}")
    report.append(f"  Issues found:      {len(issues)}")
    
    if issues:
        report.append("\n  Data Quality Issues:")
        for issue in issues[:10]:
            report.append(f"    • {issue}")
        if len(issues) > 10:
            report.append(f"    ... and {len(issues) - 10} more")
    
    # ── 2. Revenue Statistics ──
    section("2. REVENUE STATISTICS")
    revenues = [r["revenue"] for r in cleaned]
    stats = descriptive_stats(revenues, "Revenue")
    
    report.append(table(
        ["Metric", "Value"],
        [
            ["Total Revenue", f"${stats['total']:,.2f}"],
            ["Mean", f"${stats['mean']:,.2f}"],
            ["Median", f"${stats['median']:,.2f}"],
            ["Std Dev", f"${stats['std_dev']:,.2f}"],
            ["Min", f"${stats['min']:,.2f}"],
            ["Max", f"${stats['max']:,.2f}"],
            ["Q1 (25th)", f"${stats['q1']:,.2f}"],
            ["Q3 (75th)", f"${stats['q3']:,.2f}"],
        ],
        "Revenue Summary"
    ))
    
    # Revenue distribution
    report.append(histogram(revenues, bins=8, title="📊 Revenue Distribution"))
    
    # ── 3. By Product ──
    section("3. ANALYSIS BY PRODUCT")
    by_product = group_by(cleaned, "product")
    product_totals = {}
    product_rows = []
    
    for prod, recs in sorted(by_product.items()):
        revs = [r["revenue"] for r in recs]
        total = sum(revs)
        product_totals[prod] = total
        product_rows.append([
            prod,
            len(recs),
            f"${total:,.0f}",
            f"${calc_mean(revs):,.0f}",
            sum(r["quantity"] for r in recs),
        ])
    
    report.append(table(
        ["Product", "Sales", "Total Rev", "Avg Rev", "Qty Sold"],
        sorted(product_rows, key=lambda r: r[1], reverse=True),
        "Product Performance"
    ))
    
    report.append(bar_chart(
        sorted(product_totals.items(), key=lambda x: -x[1]),
        "📊 Revenue by Product"
    ))
    
    # ── 4. By Region ──
    section("4. ANALYSIS BY REGION")
    by_region = group_by(cleaned, "region")
    region_totals = {}
    region_rows = []
    
    for region, recs in sorted(by_region.items()):
        revs = [r["revenue"] for r in recs]
        total = sum(revs)
        region_totals[region] = total
        region_rows.append([
            region,
            len(recs),
            f"${total:,.0f}",
            f"${calc_mean(revs):,.0f}",
        ])
    
    report.append(table(
        ["Region", "Sales", "Total Rev", "Avg Rev"],
        sorted(region_rows, key=lambda r: r[1], reverse=True),
        "Regional Performance"
    ))
    
    report.append(bar_chart(
        sorted(region_totals.items(), key=lambda x: -x[1]),
        "📊 Revenue by Region"
    ))
    
    # ── 5. By Sales Rep ──
    section("5. TOP SALES REPS")
    by_rep = group_by(cleaned, "rep")
    rep_rows = []
    
    for rep, recs in by_rep.items():
        revs = [r["revenue"] for r in recs]
        rep_rows.append([rep, len(recs), f"${sum(revs):,.0f}", f"${calc_mean(revs):,.0f}"])
    
    rep_rows.sort(key=lambda r: int(r[2].replace("$", "").replace(",", "")), reverse=True)
    
    report.append(table(
        ["Rep", "Sales", "Total Rev", "Avg Rev"],
        rep_rows,
        "Sales Rep Performance"
    ))
    
    # ── 6. Monthly Trend ──
    section("6. MONTHLY REVENUE TREND")
    monthly = {}
    for rec in cleaned:
        month = rec["date"][:7]  # YYYY-MM
        monthly[month] = monthly.get(month, 0) + rec["revenue"]
    
    sorted_months = sorted(monthly.items())
    report.append(bar_chart(sorted_months, "📊 Monthly Revenue"))
    
    # ── 7. Key Insights ──
    section("7. KEY INSIGHTS")
    
    best_product = max(product_totals.items(), key=lambda x: x[1])
    best_region = max(region_totals.items(), key=lambda x: x[1])
    best_month = max(sorted_months, key=lambda x: x[1])
    
    report.append(f"""
  📌 Summary Findings:
  
  • Total Revenue: ${sum(revenues):,.2f} across {len(cleaned)} transactions
  • Top Product:   {best_product[0]} (${best_product[1]:,.0f})
  • Top Region:    {best_region[0]} (${best_region[1]:,.0f})
  • Best Month:    {best_month[0]} (${best_month[1]:,.0f})
  • Avg Transaction: ${calc_mean(revenues):,.2f}
  • Data Quality:  {len(issues)} issues cleaned automatically
""")
    
    report.append("═" * 60)
    report.append("  END OF REPORT")
    report.append("═" * 60)
    
    return "\n".join(report)


# ══════════════════════════════════════════════
#  MAIN
# ══════════════════════════════════════════════

def main():
    # Parse args
    output_file = None
    if "--output" in sys.argv:
        idx = sys.argv.index("--output")
        if idx + 1 < len(sys.argv):
            output_file = sys.argv[idx + 1]
    
    print("📊 Generating sales data...")
    data = generate_sales_data(200)
    
    print("🔧 Analyzing data...")
    report = generate_report(data)
    
    if output_file:
        with open(output_file, "w") as f:
            f.write(report)
        print(f"✅ Report saved to: {output_file}")
    else:
        print(report)
    
    print("\n✅ Analysis complete!")


if __name__ == "__main__":
    main()

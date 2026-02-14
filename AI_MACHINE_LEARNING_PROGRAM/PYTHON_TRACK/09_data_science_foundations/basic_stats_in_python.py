"""
===========================================================
  📘 LESSON 9.1: BASIC STATISTICS IN PYTHON
===========================================================
Week 9 · Day 1 · ~60 min · Intermediate
===========================================================

Learning Objectives:
  1. Compute descriptive statistics from scratch
  2. Use the statistics module for common measures
  3. Understand distributions: normal, uniform, skewed
  4. Calculate correlation and covariance
  5. Generate random data for analysis
  6. Interpret statistical results
"""

import math
import random
from collections import Counter

# ─── 1. MEASURES OF CENTRAL TENDENCY ───────────

print("=== Example 1: Mean, Median, Mode ===")

data = [23, 45, 12, 67, 34, 56, 78, 23, 45, 89, 23]

# Mean
mean_val = sum(data) / len(data)
print(f"Data: {data}")
print(f"Mean: {mean_val:.2f}")

# Median
sorted_data = sorted(data)
n = len(sorted_data)
if n % 2 == 0:
    median_val = (sorted_data[n // 2 - 1] + sorted_data[n // 2]) / 2
else:
    median_val = sorted_data[n // 2]
print(f"Median: {median_val}")

# Mode
counts = Counter(data)
max_count = max(counts.values())
modes = [val for val, cnt in counts.items() if cnt == max_count]
print(f"Mode: {modes} (appears {max_count} times)")


# ─── 2. MEASURES OF SPREAD ─────────────────────

print("\n=== Example 2: Variance, Std Dev, Range ===")

def variance(data, population=True):
    avg = sum(data) / len(data)
    n = len(data) if population else (len(data) - 1)
    return sum((x - avg) ** 2 for x in data) / n

def std_dev(data, population=True):
    return math.sqrt(variance(data, population))

print(f"Range: {max(data) - min(data)}")
print(f"Variance (pop): {variance(data):.2f}")
print(f"Std Dev (pop): {std_dev(data):.2f}")
print(f"Variance (sample): {variance(data, False):.2f}")
print(f"Std Dev (sample): {std_dev(data, False):.2f}")

# Interquartile Range (IQR)
def percentile(data, p):
    """Calculate the p-th percentile."""
    sorted_d = sorted(data)
    k = (len(sorted_d) - 1) * (p / 100)
    f = math.floor(k)
    c = math.ceil(k)
    if f == c:
        return sorted_d[int(k)]
    return sorted_d[f] * (c - k) + sorted_d[c] * (k - f)

q1 = percentile(data, 25)
q3 = percentile(data, 75)
iqr = q3 - q1
print(f"Q1: {q1}, Q3: {q3}, IQR: {iqr}")


# ─── 3. THE statistics MODULE ──────────────────

print("\n=== Example 3: Built-in statistics module ===")

import statistics

scores = [85, 90, 78, 92, 88, 76, 95, 89, 91, 84]

print(f"Mean:      {statistics.mean(scores):.2f}")
print(f"Median:    {statistics.median(scores):.2f}")
print(f"Mode:      {statistics.mode([1, 2, 2, 3, 3, 3])}")
print(f"Stdev:     {statistics.stdev(scores):.2f}")  # sample
print(f"Pstdev:    {statistics.pstdev(scores):.2f}")  # population
print(f"Variance:  {statistics.variance(scores):.2f}")
print(f"Harmonic:  {statistics.harmonic_mean(scores):.2f}")

# Quantiles (Python 3.8+)
quartiles = statistics.quantiles(scores, n=4)
print(f"Quartiles: {quartiles}")


# ─── 4. CORRELATION & COVARIANCE ───────────────

print("\n=== Example 4: Correlation ===")

def covariance(x, y):
    """Calculate covariance between two datasets."""
    n = len(x)
    mean_x = sum(x) / n
    mean_y = sum(y) / n
    return sum((x[i] - mean_x) * (y[i] - mean_y) for i in range(n)) / n

def correlation(x, y):
    """Pearson correlation coefficient (-1 to +1)."""
    cov = covariance(x, y)
    std_x = std_dev(x)
    std_y = std_dev(y)
    if std_x == 0 or std_y == 0:
        return 0
    return cov / (std_x * std_y)

# Study hours vs test scores
hours = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
scores = [52, 58, 65, 68, 73, 78, 82, 88, 91, 95]

r = correlation(hours, scores)
print(f"Hours: {hours}")
print(f"Scores: {scores}")
print(f"Correlation: {r:.4f}")
print(f"Interpretation: {'Strong positive' if r > 0.7 else 'Moderate' if r > 0.4 else 'Weak'}")


# ─── 5. RANDOM DATA GENERATION ─────────────────

print("\n=== Example 5: Generating test data ===")

random.seed(42)

# Uniform distribution
uniform = [random.uniform(0, 100) for _ in range(1000)]
print(f"Uniform: mean={statistics.mean(uniform):.1f}, "
      f"stdev={statistics.stdev(uniform):.1f}")

# Normal (Gaussian) distribution
normal = [random.gauss(mu=50, sigma=15) for _ in range(1000)]
print(f"Normal:  mean={statistics.mean(normal):.1f}, "
      f"stdev={statistics.stdev(normal):.1f}")

# Histogram (text-based)
def text_histogram(data, bins=10, width=40):
    """Create a simple text histogram."""
    min_val = min(data)
    max_val = max(data)
    bin_width = (max_val - min_val) / bins
    
    counts = [0] * bins
    for val in data:
        idx = min(int((val - min_val) / bin_width), bins - 1)
        counts[idx] += 1
    
    max_count = max(counts)
    for i, count in enumerate(counts):
        low = min_val + i * bin_width
        bar = "█" * int(count / max_count * width)
        print(f"  {low:6.1f} |{bar} ({count})")

print("\nNormal distribution histogram:")
text_histogram(normal)


# ─── 6. DESCRIPTIVE STATS SUMMARY ──────────────

print("\n=== Example 6: Complete statistical summary ===")

def describe(data, name="Data"):
    """Generate a descriptive statistics summary."""
    n = len(data)
    sorted_d = sorted(data)
    
    summary = {
        "name": name,
        "count": n,
        "mean": statistics.mean(data),
        "median": statistics.median(data),
        "std_dev": statistics.stdev(data) if n > 1 else 0,
        "min": min(data),
        "max": max(data),
        "range": max(data) - min(data),
        "q1": percentile(data, 25),
        "q3": percentile(data, 75),
    }
    summary["iqr"] = summary["q3"] - summary["q1"]
    summary["skewness"] = (3 * (summary["mean"] - summary["median"])) / summary["std_dev"] if summary["std_dev"] > 0 else 0
    
    print(f"\n📊 {name} Summary (n={n})")
    print("-" * 35)
    for key, val in summary.items():
        if key == "name":
            continue
        if isinstance(val, float):
            print(f"  {key:12s}: {val:>10.4f}")
        else:
            print(f"  {key:12s}: {val:>10}")
    
    return summary

describe(scores, "Test Scores")
describe(normal[:100], "Normal Sample")


# ─── KEY TAKEAWAYS ──────────────────────────────
"""
📌 KEY TAKEAWAYS:
 • Mean = sum/n, Median = middle value, Mode = most frequent
 • Variance measures spread; std_dev = √variance
 • Use statistics module for robust calculations
 • Pearson correlation: -1 (inverse) to +1 (perfect positive)
 • IQR = Q3 - Q1 (robust measure of spread)
 • text_histogram() visualizes distributions in the terminal
 • describe() gives a quick summary of any dataset

Next: exercise_basic_stats_in_python.py
"""

"""
===========================================================
  📘 LESSON 9.4: WORKING WITH DATES & TIMES
===========================================================
Week 9 · Day 4 · ~60 min · Intermediate
===========================================================

Learning Objectives:
  1. Create and format dates/times with datetime
  2. Parse date strings in various formats
  3. Perform date arithmetic (timedelta)
  4. Handle timezones
  5. Build time-series-style aggregations
  6. Date-based filtering and grouping
"""

from datetime import datetime, date, time, timedelta
import calendar


# ─── 1. CREATING DATES & TIMES ─────────────────

print("=== Example 1: Date/time creation ===")

# Current date and time
now = datetime.now()
today = date.today()
print(f"Now: {now}")
print(f"Today: {today}")

# Specific dates
birthday = date(1995, 6, 15)
meeting = datetime(2024, 12, 25, 14, 30, 0)
print(f"Birthday: {birthday}")
print(f"Meeting: {meeting}")

# Components
print(f"\nYear: {now.year}, Month: {now.month}, Day: {now.day}")
print(f"Hour: {now.hour}, Minute: {now.minute}, Second: {now.second}")
print(f"Weekday: {now.strftime('%A')} ({now.weekday()})")  # 0=Mon


# ─── 2. FORMATTING & PARSING ──────────────────

print("\n=== Example 2: Format & parse dates ===")

# Formatting (datetime → string)
formats = {
    "%Y-%m-%d": "ISO format",
    "%d/%m/%Y": "European",
    "%m/%d/%Y": "US format",
    "%B %d, %Y": "Long format",
    "%Y-%m-%d %H:%M:%S": "Full datetime",
    "%a %b %d %Y": "Short weekday",
}

for fmt, label in formats.items():
    print(f"  {label:18s}: {now.strftime(fmt)}")

# Parsing (string → datetime)
date_strings = [
    ("2024-06-15", "%Y-%m-%d"),
    ("15/06/2024", "%d/%m/%Y"),
    ("June 15, 2024", "%B %d, %Y"),
    ("2024-06-15 14:30:00", "%Y-%m-%d %H:%M:%S"),
]

print("\nParsing:")
for s, fmt in date_strings:
    parsed = datetime.strptime(s, fmt)
    print(f"  '{s}' → {parsed}")


# ─── 3. DATE ARITHMETIC ───────────────────────

print("\n=== Example 3: Date arithmetic ===")

# Timedelta
tomorrow = today + timedelta(days=1)
next_week = today + timedelta(weeks=1)
two_hours_later = now + timedelta(hours=2, minutes=30)

print(f"Tomorrow: {tomorrow}")
print(f"Next week: {next_week}")
print(f"2.5 hours later: {two_hours_later.strftime('%H:%M')}")

# Difference between dates
new_year = date(2025, 1, 1)
days_until = (new_year - today).days
print(f"\nDays until 2025: {days_until}")

# Age calculator
def calculate_age(birthdate):
    today = date.today()
    age = today.year - birthdate.year
    if (today.month, today.day) < (birthdate.month, birthdate.day):
        age -= 1
    return age

print(f"Age from 1995-06-15: {calculate_age(date(1995, 6, 15))}")


# ─── 4. DATE RANGES & BUSINESS DAYS ───────────

print("\n=== Example 4: Date ranges ===")

def date_range(start, end, step=timedelta(days=1)):
    """Generate dates from start to end (exclusive)."""
    current = start
    while current < end:
        yield current
        current += step

# Generate a week
start = date(2024, 1, 1)
end = date(2024, 1, 8)
print("Week dates:")
for d in date_range(start, end):
    day_name = calendar.day_name[d.weekday()]
    weekend = "🏖" if d.weekday() >= 5 else "💼"
    print(f"  {d} ({day_name}) {weekend}")

# Business days between two dates
def business_days_between(start, end):
    """Count business days (Mon-Fri) between two dates."""
    count = 0
    current = start
    while current < end:
        if current.weekday() < 5:  # Mon=0 to Fri=4
            count += 1
        current += timedelta(days=1)
    return count

bdays = business_days_between(date(2024, 1, 1), date(2024, 1, 31))
print(f"\nBusiness days in Jan 2024: {bdays}")


# ─── 5. TIME-SERIES AGGREGATION ────────────────

print("\n=== Example 5: Time-series grouping ===")

import random
random.seed(42)

# Generate sample time-series data: daily sales
sales_data = []
base_date = date(2024, 1, 1)
for i in range(90):  # 3 months
    d = base_date + timedelta(days=i)
    amount = random.randint(100, 500) + (50 if d.weekday() < 5 else 0)
    sales_data.append({"date": d, "amount": amount})

# Group by month
def group_by_month(data):
    """Group records by year-month."""
    groups = {}
    for rec in data:
        key = rec["date"].strftime("%Y-%m")
        groups.setdefault(key, []).append(rec)
    return groups

monthly = group_by_month(sales_data)
print("Monthly sales summary:")
for month, records in sorted(monthly.items()):
    amounts = [r["amount"] for r in records]
    total = sum(amounts)
    avg = total / len(amounts)
    print(f"  {month}: Total=${total:,}, Avg=${avg:.0f}, Days={len(amounts)}")

# Group by weekday
def group_by_weekday(data):
    groups = {}
    for rec in data:
        day_name = calendar.day_name[rec["date"].weekday()]
        groups.setdefault(day_name, []).append(rec["amount"])
    return groups

weekday_sales = group_by_weekday(sales_data)
print("\nAverage sales by weekday:")
for day in calendar.day_name:
    if day in weekday_sales:
        avg = sum(weekday_sales[day]) / len(weekday_sales[day])
        bar = "█" * int(avg / 20)
        print(f"  {day:9s}: ${avg:.0f} {bar}")


# ─── 6. CALENDAR UTILITIES ────────────────────

print("\n=== Example 6: Calendar utilities ===")

# Month calendar
print(calendar.month(2024, 1))

# Days in month
def days_in_month(year, month):
    return calendar.monthrange(year, month)[1]

print(f"Days in Feb 2024: {days_in_month(2024, 2)}")  # leap year
print(f"Days in Feb 2023: {days_in_month(2023, 2)}")

# Next occurrence of a weekday
def next_weekday(d, weekday):
    """Find the next date that falls on given weekday (0=Mon)."""
    days_ahead = weekday - d.weekday()
    if days_ahead <= 0:
        days_ahead += 7
    return d + timedelta(days=days_ahead)

next_friday = next_weekday(today, 4)  # 4 = Friday
print(f"Next Friday: {next_friday}")

# Quarter calculation
def get_quarter(d):
    return (d.month - 1) // 3 + 1

for m in range(1, 13):
    d = date(2024, m, 1)
    print(f"  {d.strftime('%B'):10s} → Q{get_quarter(d)}")


# ─── KEY TAKEAWAYS ──────────────────────────────
"""
📌 KEY TAKEAWAYS:
 • datetime.now(), date.today() for current time
 • strftime() formats dates, strptime() parses strings
 • timedelta for date arithmetic (+/- days, hours, etc.)
 • (date2 - date1).days gives difference in days
 • Generator-based date_range() for iteration
 • Group time-series by month/week/weekday for aggregation
 • calendar module: month names, days_in_month, isleap

Next: exercise_working_with_dates_and_times.py
"""

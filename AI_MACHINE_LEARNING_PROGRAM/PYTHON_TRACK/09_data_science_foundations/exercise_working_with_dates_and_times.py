"""
===========================================================
  📝 EXERCISE 9.4: WORKING WITH DATES AND TIMES
===========================================================
Complete 5 tasks to practice datetime operations.
"""

from datetime import datetime, timedelta, date

# ─── TASK 1: Date parser ─────────────────────
"""
Write a function `parse_date(date_str)` that can parse dates
in ANY of these formats and return a datetime object:
  - "2024-01-15"       (ISO)
  - "01/15/2024"       (US)
  - "15-Jan-2024"      (European short)
  - "January 15, 2024" (Long format)

Return None if the format is unrecognized.
"""

# YOUR CODE HERE


# --- Test ---
try:
    assert parse_date("2024-01-15") == datetime(2024, 1, 15)
    assert parse_date("01/15/2024") == datetime(2024, 1, 15)
    assert parse_date("15-Jan-2024") == datetime(2024, 1, 15)
    assert parse_date("January 15, 2024") == datetime(2024, 1, 15)
    assert parse_date("not a date") is None
    print("✅ Task 1 passed!")
except Exception as e:
    print(f"❌ Task 1 failed: {e}")


# ─── TASK 2: Business days calculator ────────
"""
Write a function `business_days_between(start, end)` that:
  - Takes two date objects
  - Returns count of business days (Mon-Fri) between them (exclusive of end)
  - If start > end, return negative count
"""
# Expected:
#   business_days_between(date(2024, 1, 1), date(2024, 1, 8)) → 5
#   (Jan 1=Mon through Jan 5=Fri = 5 business days, Jan 6-7 = weekend)

# YOUR CODE HERE


# --- Test ---
try:
    assert business_days_between(date(2024, 1, 1), date(2024, 1, 8)) == 5
    assert business_days_between(date(2024, 1, 1), date(2024, 1, 1)) == 0
    # Mon to Sat = 5 business days
    assert business_days_between(date(2024, 1, 1), date(2024, 1, 6)) == 5
    # Backward
    assert business_days_between(date(2024, 1, 8), date(2024, 1, 1)) == -5
    print("✅ Task 2 passed!")
except Exception as e:
    print(f"❌ Task 2 failed: {e}")


# ─── TASK 3: Time duration formatter ─────────
"""
Write a function `format_duration(seconds)` that converts
seconds into a human-readable string.

Rules:
  - Use largest units first: years, days, hours, minutes, seconds
  - Skip zero-value units
  - 1 year = 365 days
  - Return "now" for 0 seconds
"""
# Expected:
#   format_duration(3661)  → "1 hour, 1 minute, 1 second"
#   format_duration(86400) → "1 day"
#   format_duration(0)     → "now"

# YOUR CODE HERE


# --- Test ---
try:
    assert format_duration(0) == "now"
    assert format_duration(1) == "1 second"
    assert format_duration(60) == "1 minute"
    assert format_duration(3661) == "1 hour, 1 minute, 1 second"
    assert format_duration(86400) == "1 day"
    assert format_duration(86400 + 3600) == "1 day, 1 hour"
    assert format_duration(2 * 365 * 86400) == "2 years"
    print("✅ Task 3 passed!")
except Exception as e:
    print(f"❌ Task 3 failed: {e}")


# ─── TASK 4: Date range generator ────────────
"""
Write a function `date_range(start, end, step_days=1, include_weekends=True)`
that yields date objects from start to end (inclusive).

If include_weekends=False, skip Saturday and Sunday.
"""

# YOUR CODE HERE


# --- Test ---
try:
    dates = list(date_range(date(2024, 1, 1), date(2024, 1, 7)))
    assert len(dates) == 7
    assert dates[0] == date(2024, 1, 1)
    assert dates[-1] == date(2024, 1, 7)
    
    # Without weekends (Jan 1=Mon, Jan 6=Sat, Jan 7=Sun)
    biz_dates = list(date_range(date(2024, 1, 1), date(2024, 1, 7), include_weekends=False))
    assert len(biz_dates) == 5
    
    # Step = 2
    step_dates = list(date_range(date(2024, 1, 1), date(2024, 1, 10), step_days=2))
    assert len(step_dates) == 5  # 1, 3, 5, 7, 9
    
    print("✅ Task 4 passed!")
except Exception as e:
    print(f"❌ Task 4 failed: {e}")


# ─── TASK 5: Age calculator ──────────────────
"""
Write a function `calculate_age(birth_date, reference_date=None)` that:
  - Takes birth_date as a date object
  - reference_date defaults to today if None
  - Returns a dict: {"years": int, "months": int, "days": int}
  - This should be the exact calendar age
    (not just dividing total days)
"""

# YOUR CODE HERE


# --- Test ---
try:
    age = calculate_age(date(2000, 6, 15), date(2024, 1, 20))
    assert age["years"] == 23
    assert age["months"] == 7
    assert age["days"] == 5
    
    # Same day
    age2 = calculate_age(date(2000, 1, 1), date(2000, 1, 1))
    assert age2["years"] == 0 and age2["months"] == 0 and age2["days"] == 0
    
    # Exact year
    age3 = calculate_age(date(2000, 1, 1), date(2024, 1, 1))
    assert age3["years"] == 24 and age3["months"] == 0 and age3["days"] == 0
    
    print("✅ Task 5 passed!")
except Exception as e:
    print(f"❌ Task 5 failed: {e}")


print("\n🎯 All tasks attempted! Review results above.")

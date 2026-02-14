"""
===========================================================
✏️  EXERCISE 5.2: __INIT__ & INSTANCE METHODS (DUNDER)
===========================================================
Week 5 | Practice | 5 Tasks
Ref: oop_init_and_instance_methods.py
===========================================================
"""

# ─────────────────────────────────────────────
# TASK 1 — Money Class with Arithmetic Dunders
# ─────────────────────────────────────────────
# Create a Money class with:
#   - __init__(amount, currency="USD")
#   - __repr__: Money(100.00, 'USD')
#   - __str__: $100.00  (use $ for USD, € for EUR, £ for GBP)
#   - __add__: adds amounts (must be same currency or raise ValueError)
#   - __sub__: subtracts (same currency check)
#   - __mul__(scalar): Money(10) * 3 → Money(30)
#   - __eq__: compares amount and currency
#   - __lt__: compares amount (same currency)
#
# Expected Output:
#   $100.00
#   $100.00 + $50.00 = $150.00
#   $100.00 * 3 = $300.00
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    m1 = Money(100)
    m2 = Money(50)
    assert str(m1 + m2) == "$150.00"
    assert str(m1 * 3) == "$300.00"
    assert str(m1 - m2) == "$50.00"
    assert m1 > m2
    assert Money(50) == Money(50)
    try:
        Money(100, "USD") + Money(50, "EUR")
        assert False
    except ValueError:
        pass
    print("✅ Task 1 passed!")
except Exception as e:
    print(f"❌ Task 1 failed: {e}")


# ─────────────────────────────────────────────
# TASK 2 — Matrix2x2 Class
# ─────────────────────────────────────────────
# Create a Matrix2x2 class:
#   - __init__(a, b, c, d) for matrix [[a, b], [c, d]]
#   - __repr__: Matrix2x2(1, 2, 3, 4)
#   - __str__: pretty-print the 2x2 matrix
#   - __add__: element-wise addition
#   - __mul__: matrix multiplication (2×2 × 2×2)
#   - determinant(): returns a*d - b*c
#   - __eq__: compares all 4 elements
#
# Expected Output:
#   |1  2|
#   |3  4|
#   Determinant: -2
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    m1 = Matrix2x2(1, 2, 3, 4)
    m2 = Matrix2x2(5, 6, 7, 8)
    m3 = m1 + m2
    assert m3 == Matrix2x2(6, 8, 10, 12)
    assert m1.determinant() == -2
    product = m1 * m2
    assert product == Matrix2x2(19, 22, 43, 50)
    print("✅ Task 2 passed!")
except Exception as e:
    print(f"❌ Task 2 failed: {e}")


# ─────────────────────────────────────────────
# TASK 3 — Duration Class
# ─────────────────────────────────────────────
# Create a Duration class (total seconds internally):
#   - __init__(hours=0, minutes=0, seconds=0)
#   - __str__: "2h 30m 15s"
#   - __repr__: Duration(hours=2, minutes=30, seconds=15)
#   - __add__: adds two durations
#   - __sub__: subtracts (result >= 0 seconds)
#   - __eq__, __lt__ for comparisons
#   - total_seconds property
#
# Expected Output:
#   1h 30m 0s + 0h 45m 30s = 2h 15m 30s
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    d1 = Duration(hours=1, minutes=30)
    d2 = Duration(minutes=45, seconds=30)
    d3 = d1 + d2
    assert str(d3) == "2h 15m 30s"
    assert d1 > d2
    d4 = Duration(seconds=3661)
    assert str(d4) == "1h 1m 1s"
    print("✅ Task 3 passed!")
except Exception as e:
    print(f"❌ Task 3 failed: {e}")


# ─────────────────────────────────────────────
# TASK 4 — Fraction Class
# ─────────────────────────────────────────────
# Create a Fraction class:
#   - __init__(numerator, denominator): auto-simplify (use GCD)
#   - __str__: "3/4"   (or just "5" if denominator is 1)
#   - __add__, __sub__, __mul__: fraction arithmetic
#   - __eq__: 1/2 == 2/4
#   - __float__: returns float value
#   - Handle negative: keep negative sign in numerator only
#   - Raise ValueError if denominator is 0
#
# Expected Output:
#   1/2 + 1/3 = 5/6
#   3/4 * 2/3 = 1/2
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    f1 = Fraction(1, 2)
    f2 = Fraction(1, 3)
    assert str(f1 + f2) == "5/6"
    assert str(Fraction(3, 4) * Fraction(2, 3)) == "1/2"
    assert Fraction(2, 4) == Fraction(1, 2)
    assert str(Fraction(6, 3)) == "2"
    assert abs(float(Fraction(1, 3)) - 0.3333) < 0.01
    try:
        Fraction(1, 0)
        assert False
    except ValueError:
        pass
    print("✅ Task 4 passed!")
except Exception as e:
    print(f"❌ Task 4 failed: {e}")


# ─────────────────────────────────────────────
# TASK 5 — LinkedList with Container Dunders
# ─────────────────────────────────────────────
# Create Node and LinkedList classes:
#   Node: __init__(value, next=None)
#   LinkedList:
#     - append(value): add to end
#     - __len__: number of nodes
#     - __contains__(value): 'in' operator
#     - __iter__: iterate through values
#     - __repr__: "LinkedList([1, 2, 3])"
#     - __getitem__(index): access by index
#
# Expected Output:
#   LinkedList([10, 20, 30])
#   Length: 3
#   20 in list: True
#   Index 1: 20
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    ll = LinkedList()
    ll.append(10)
    ll.append(20)
    ll.append(30)
    assert len(ll) == 3
    assert 20 in ll
    assert 99 not in ll
    assert ll[0] == 10
    assert ll[2] == 30
    assert list(ll) == [10, 20, 30]
    print("✅ Task 5 passed!")
except Exception as e:
    print(f"❌ Task 5 failed: {e}")

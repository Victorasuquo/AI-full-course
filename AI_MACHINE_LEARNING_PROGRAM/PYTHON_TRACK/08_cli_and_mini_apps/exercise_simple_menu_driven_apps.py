"""
===========================================================
✏️  EXERCISE 8.2: SIMPLE MENU-DRIVEN APPS
===========================================================
Week 8 | Practice | 5 Tasks
Ref: simple_menu_driven_apps.py
===========================================================
"""

# ─────────────────────────────────────────────
# TASK 1 — Menu Builder
# ─────────────────────────────────────────────
# Write a Menu class that:
#   - add_option(key, label, handler)
#   - remove_option(key)
#   - render() → returns the menu as a formatted string
#   - dispatch(key) → calls the handler, returns its result
#   - Raises KeyError for invalid dispatch keys
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    menu = Menu("📋 Main Menu")
    results = []
    
    menu.add_option("1", "Say Hello", lambda: results.append("hello"))
    menu.add_option("2", "Say Bye", lambda: results.append("bye"))
    menu.add_option("q", "Quit", lambda: results.append("quit"))
    
    rendered = menu.render()
    assert "Main Menu" in rendered
    assert "Say Hello" in rendered
    assert "Quit" in rendered
    
    menu.dispatch("1")
    menu.dispatch("q")
    assert results == ["hello", "quit"]
    
    try:
        menu.dispatch("x")
        assert False, "Should raise"
    except KeyError:
        pass
    
    menu.remove_option("2")
    assert "Say Bye" not in menu.render()
    
    print("✅ Task 1 passed!")
except Exception as e:
    print(f"❌ Task 1 failed: {e}")


# ─────────────────────────────────────────────
# TASK 2 — Table Formatter
# ─────────────────────────────────────────────
# Write format_table(headers, rows, align=None) → str
# 
# align: list of "<" (left), ">" (right), "^" (center)
# Default: all left-aligned
# Should auto-size columns and add borders.
#
# format_table(["Name", "Age"], [["Alice", 30], ["Bob", 25]])
# →
# +-------+-----+
# | Name  | Age |
# +-------+-----+
# | Alice | 30  |
# | Bob   | 25  |
# +-------+-----+
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    result = format_table(
        ["Name", "Age", "City"],
        [["Alice", 30, "NYC"], ["Bob", 25, "LA"], ["Charlie", 35, "SF"]]
    )
    assert "Alice" in result
    assert "+" in result  # border
    assert "|" in result
    lines = result.strip().split("\n")
    assert len(lines) >= 5  # border + header + border + 3 rows + border
    
    # Test alignment
    result2 = format_table(["X"], [["test"]], align=[">"])
    assert "test" in result2
    
    print("✅ Task 2 passed!")
except Exception as e:
    print(f"❌ Task 2 failed: {e}")


# ─────────────────────────────────────────────
# TASK 3 — Input Validator Chain
# ─────────────────────────────────────────────
# Write InputValidator that chains validation rules:
#
#   v = InputValidator("age")
#       .required()
#       .is_int()
#       .min_value(0)
#       .max_value(150)
#
#   result = v.validate("25")  → (True, 25)
#   result = v.validate("")    → (False, "age is required")
#   result = v.validate("abc") → (False, "age must be an integer")
#   result = v.validate("-5")  → (False, "age must be >= 0")
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    v = InputValidator("age").required().is_int().min_value(0).max_value(150)
    
    ok, val = v.validate("25")
    assert ok == True
    assert val == 25
    
    ok, msg = v.validate("")
    assert ok == False
    assert "required" in msg.lower()
    
    ok, msg = v.validate("abc")
    assert ok == False
    assert "integer" in msg.lower()
    
    ok, msg = v.validate("-5")
    assert ok == False
    assert ">=" in msg or "min" in msg.lower()
    
    ok, msg = v.validate("200")
    assert ok == False
    
    print("✅ Task 3 passed!")
except Exception as e:
    print(f"❌ Task 3 failed: {e}")


# ─────────────────────────────────────────────
# TASK 4 — Progress Tracker
# ─────────────────────────────────────────────
# Write ProgressTracker that tracks progress of steps:
#   tracker = ProgressTracker(["Download", "Extract", "Install", "Configure"])
#   tracker.start("Download")
#   tracker.complete("Download")
#   tracker.start("Extract")
#   tracker.fail("Extract", "Corrupt archive")
#   tracker.status() → returns dict of step → status
#   tracker.render() → ASCII progress display
#   tracker.percentage() → float (0-100)
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    tracker = ProgressTracker(["Download", "Extract", "Install", "Configure"])
    
    tracker.start("Download")
    tracker.complete("Download")
    tracker.start("Extract")
    tracker.complete("Extract")
    
    assert tracker.percentage() == 50.0
    
    status = tracker.status()
    assert status["Download"] == "completed"
    assert status["Extract"] == "completed"
    assert status["Install"] == "pending"
    
    rendered = tracker.render()
    assert "Download" in rendered
    assert "✅" in rendered or "done" in rendered.lower()
    
    tracker.start("Install")
    tracker.fail("Install", "Permission denied")
    assert tracker.status()["Install"] == "failed"
    
    print("✅ Task 4 passed!")
except Exception as e:
    print(f"❌ Task 4 failed: {e}")


# ─────────────────────────────────────────────
# TASK 5 — Mini App Framework
# ─────────────────────────────────────────────
# Write a MiniApp class that provides a framework for
# building menu-driven apps:
#
#   app = MiniApp("My App")
#   app.command("greet", "Greet someone")(greet_handler)
#   app.command("quit", "Exit")(quit_handler)
#   app.on_start(startup_handler)
#   app.on_exit(cleanup_handler)
#
# The app.run_once(user_input) method processes one input.
# Returns False when the app should exit.
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    app = MiniApp("Test App")
    log = []
    
    @app.command("hello", "Say hello")
    def hello_cmd():
        log.append("hello")
        return "Hello!"
    
    @app.command("add", "Add numbers")
    def add_cmd():
        log.append("add")
        return 42
    
    @app.command("quit", "Exit the app")
    def quit_cmd():
        log.append("quit")
        return app.EXIT
    
    app.on_start(lambda: log.append("started"))
    app.on_exit(lambda: log.append("cleaned"))
    
    # Simulate running
    app.initialize()
    assert "started" in log
    
    result = app.run_once("hello")
    assert result != False or result is not app.EXIT
    assert "hello" in log
    
    result = app.run_once("quit")
    assert "quit" in log
    
    app.cleanup()
    assert "cleaned" in log
    
    # Check command listing
    cmds = app.list_commands()
    assert any("hello" in c for c in cmds)
    
    print("✅ Task 5 passed!")
except Exception as e:
    print(f"❌ Task 5 failed: {e}")

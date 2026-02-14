"""
===========================================================
  📝 EXERCISE 10.5: INTEGRATION AND FINAL REFACTOR
===========================================================
Complete 5 tasks that combine skills from the entire course.
"""

# ─── TASK 1: Service container ────────────────
"""
Write a class `Container` for dependency injection:
  - register(name, factory_fn, singleton=True)
    → factory_fn takes (container) as argument
  - resolve(name) → returns instance (cached if singleton)
  - has(name) → bool
  - reset() → clear all cached instances (not registrations)

Factory functions receive the container so they can resolve
their own dependencies.
"""

# YOUR CODE HERE


# --- Test ---
try:
    c = Container()
    c.register("config", lambda c: {"debug": True, "db": ":memory:"})
    c.register("logger", lambda c: f"Logger(debug={c.resolve('config')['debug']})")
    c.register("counter", lambda c: {"count": 0}, singleton=False)
    
    assert c.has("config") is True
    assert c.has("missing") is False
    
    cfg1 = c.resolve("config")
    cfg2 = c.resolve("config")
    assert cfg1 is cfg2  # Same instance (singleton)
    
    logger = c.resolve("logger")
    assert "debug=True" in logger
    
    cnt1 = c.resolve("counter")
    cnt2 = c.resolve("counter")
    assert cnt1 is not cnt2  # Different instances (not singleton)
    
    c.reset()
    cfg3 = c.resolve("config")
    assert cfg3 is not cfg1  # New instance after reset
    
    print("✅ Task 1 passed!")
except Exception as e:
    print(f"❌ Task 1 failed: {e}")


# ─── TASK 2: Event-driven system ─────────────
"""
Write a class `EventSystem`:
  - on(event, handler, priority=0) → register handler
    Higher priority = called first
  - emit(event, *args, **kwargs) → call handlers in priority order
    Returns list of handler results
  - off(event, handler=None) → remove handler(s)
  - once(event, handler, priority=0) → auto-remove after first call
  - listeners(event) → return count of handlers for event
"""

# YOUR CODE HERE


# --- Test ---
try:
    es = EventSystem()
    order = []
    
    def high_priority(data):
        order.append("high")
        return "high"
    
    def low_priority(data):
        order.append("low")
        return "low"
    
    es.on("test", low_priority, priority=1)
    es.on("test", high_priority, priority=10)
    
    results = es.emit("test", "hello")
    assert order == ["high", "low"]
    assert results == ["high", "low"]
    assert es.listeners("test") == 2
    
    es.off("test", low_priority)
    assert es.listeners("test") == 1
    
    # Test once
    once_count = [0]
    def once_handler(data):
        once_count[0] += 1
        return "once"
    
    es.once("single", once_handler)
    es.emit("single", None)
    es.emit("single", None)
    assert once_count[0] == 1
    
    print("✅ Task 2 passed!")
except Exception as e:
    print(f"❌ Task 2 failed: {e}")


# ─── TASK 3: Data pipeline ───────────────────
"""
Write a class `Pipeline`:
  - __init__(self)
  - add_step(name, fn) → register a transformation step
  - process(data) → run data through all steps in order
    Returns {"result": final, "steps": [{"name": str, "input": any, "output": any}]}
  - process_batch(items) → process list of items, return list of results
  - remove_step(name) → remove a step by name
  - stats() → {"total_processed": int, "steps": int, "errors": int}

If a step raises an exception, catch it and record it.
Return {"result": None, "error": str, "failed_step": name}
"""

# YOUR CODE HERE


# --- Test ---
try:
    p = Pipeline()
    p.add_step("double", lambda x: x * 2)
    p.add_step("add_one", lambda x: x + 1)
    p.add_step("to_str", lambda x: str(x))
    
    result = p.process(5)
    assert result["result"] == "11"  # (5*2)+1=11 → "11"
    assert len(result["steps"]) == 3
    assert result["steps"][0]["name"] == "double"
    assert result["steps"][0]["input"] == 5
    assert result["steps"][0]["output"] == 10
    
    batch = p.process_batch([1, 2, 3])
    assert len(batch) == 3
    assert batch[0]["result"] == "3"  # (1*2)+1=3 → "3"
    
    # Error handling
    p.add_step("boom", lambda x: 1/0)
    err_result = p.process(5)
    assert err_result["result"] is None
    assert err_result["error"] is not None
    
    stats = p.stats()
    assert stats["steps"] == 4
    assert stats["errors"] >= 1
    
    p.remove_step("boom")
    assert p.stats()["steps"] == 3
    
    print("✅ Task 3 passed!")
except Exception as e:
    print(f"❌ Task 3 failed: {e}")


# ─── TASK 4: Configuration manager ───────────
"""
Write a class `ConfigManager`:
  - __init__(self, defaults=None) → set default config
  - load_dict(d) → merge a dict into config (deep merge)
  - get(key_path, default=None) → dot-notation access ("db.host")
  - set(key_path, value) → dot-notation set
  - has(key_path) → bool
  - to_dict() → return full config as dict
  - validate(schema) → check config against schema
    schema: {"key_path": {"type": type, "required": bool}}
    Returns list of error strings (empty = valid)
"""

# YOUR CODE HERE


# --- Test ---
try:
    cm = ConfigManager({"app": {"name": "Test", "debug": False}, "port": 8080})
    
    assert cm.get("app.name") == "Test"
    assert cm.get("app.debug") is False
    assert cm.get("port") == 8080
    assert cm.get("missing", "default") == "default"
    
    cm.set("app.debug", True)
    assert cm.get("app.debug") is True
    
    cm.set("db.host", "localhost")
    assert cm.get("db.host") == "localhost"
    assert cm.has("db.host") is True
    assert cm.has("db.port") is False
    
    cm.load_dict({"app": {"version": "1.0"}, "db": {"port": 5432}})
    assert cm.get("app.version") == "1.0"
    assert cm.get("app.name") == "Test"  # Not overwritten
    assert cm.get("db.port") == 5432
    
    schema = {
        "app.name": {"type": str, "required": True},
        "app.missing": {"type": str, "required": True},
        "port": {"type": int, "required": True},
    }
    errors = cm.validate(schema)
    assert len(errors) == 1  # app.missing is required but absent
    
    print("✅ Task 4 passed!")
except Exception as e:
    print(f"❌ Task 4 failed: {e}")


# ─── TASK 5: Mini application framework ──────
"""
Write a class `MiniApp` that ties together container,
events, pipeline, and config:

  - __init__(self, name, config=None)
  - register_service(name, factory) → register in container
  - service(name) → resolve from container
  - on(event, handler) → register event handler
  - emit(event, *args) → emit event
  - pipeline(name) → get or create a named Pipeline
  - config → ConfigManager instance
  - start() → emit "app.start" event
  - stop() → emit "app.stop" event

This is a capstone exercise — use your solutions from Tasks 1-4!
"""

# YOUR CODE HERE


# --- Test ---
try:
    app = MiniApp("TestApp", {"debug": True})
    
    started = [False]
    stopped = [False]
    app.on("app.start", lambda: setattr(started, '__setitem__', None) or started.__setitem__(0, True))
    
    # Simpler test
    log = []
    app.on("app.start", lambda: log.append("started"))
    app.on("app.stop", lambda: log.append("stopped"))
    
    app.start()
    assert "started" in log
    
    app.stop()
    assert "stopped" in log
    
    assert app.config.get("debug") is True
    
    # Pipeline
    pipe = app.pipeline("transform")
    pipe.add_step("upper", lambda s: s.upper())
    result = pipe.process("hello")
    assert result["result"] == "HELLO"
    
    # Services
    app.register_service("greeter", lambda c: lambda name: f"Hello, {name}!")
    greet = app.service("greeter")
    assert greet("World") == "Hello, World!"
    
    print("✅ Task 5 passed!")
except Exception as e:
    print(f"❌ Task 5 failed: {e}")


print("\n🎯 All tasks attempted! Review results above.")
print("🎓 Congratulations on completing the Python Track!")

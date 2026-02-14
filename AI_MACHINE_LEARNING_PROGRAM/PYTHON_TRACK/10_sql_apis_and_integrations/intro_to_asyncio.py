"""
===========================================================
  📘 LESSON 10.4: INTRO TO ASYNCIO
===========================================================
Week 10 · Day 4 · ~60 min · Intermediate
===========================================================

Learning Objectives:
  1. Understand synchronous vs asynchronous programming
  2. Learn the event loop concept
  3. Use async/await syntax
  4. Work with asyncio.gather for concurrent tasks
  5. Simulate async I/O operations
  6. Build async patterns without external dependencies

NOTE: asyncio is part of the Python standard library.
"""

import asyncio
import time
import random

# ─── 1. SYNC VS ASYNC ─────────────────────────

print("=== Example 1: Synchronous vs Asynchronous ===")

def sync_download(url, delay):
    """Simulates a synchronous download."""
    print(f"  ⬇ Starting download: {url}")
    time.sleep(delay)  # Blocks the entire program
    print(f"  ✅ Finished download: {url}")
    return f"Data from {url}"

# Sync version — sequential, slow
print("  Synchronous (blocking):")
start = time.time()
# Would take 3 seconds total if we ran these:
# sync_download("page1.html", 1)
# sync_download("page2.html", 1)
# sync_download("page3.html", 1)
print(f"  Sequential 3×1s would take: ~3.0s")

print(f"\n  Asynchronous (concurrent):")
print(f"  Concurrent 3×1s takes: ~1.0s (all run at once!)")


# ─── 2. ASYNC / AWAIT BASICS ──────────────────

print("\n=== Example 2: async/await syntax ===")

async def greet(name, delay):
    """An async function (coroutine)."""
    print(f"  Hello, {name}! (waiting {delay}s...)")
    await asyncio.sleep(delay)  # Non-blocking sleep
    print(f"  Goodbye, {name}!")
    return f"Greeted {name}"

# Run a single coroutine
result = asyncio.run(greet("World", 0.1))
print(f"  Result: {result}")


# ─── 3. CONCURRENT TASKS WITH GATHER ──────────

print("\n=== Example 3: asyncio.gather ===")

async def fetch_data(source, delay):
    """Simulate fetching data from a source."""
    print(f"  📡 Fetching from {source}...")
    await asyncio.sleep(delay)
    data = f"Data from {source} ({delay}s)"
    print(f"  ✅ Got: {data}")
    return data

async def fetch_all():
    """Fetch from multiple sources concurrently."""
    start = time.time()
    
    # All tasks run concurrently!
    results = await asyncio.gather(
        fetch_data("API-1", 0.3),
        fetch_data("API-2", 0.2),
        fetch_data("API-3", 0.1),
    )
    
    elapsed = time.time() - start
    print(f"\n  All done in {elapsed:.2f}s (not {0.3+0.2+0.1:.1f}s!)")
    return results

results = asyncio.run(fetch_all())
print(f"  Results: {results}")


# ─── 4. ASYNC TASK CREATION ───────────────────

print("\n=== Example 4: Creating tasks ===")

async def process_item(item_id, duration):
    """Process a single item."""
    await asyncio.sleep(duration)
    return {"id": item_id, "status": "done", "duration": duration}

async def process_batch():
    """Process multiple items as tasks."""
    # Create tasks (they start immediately)
    tasks = []
    for i in range(5):
        task = asyncio.create_task(
            process_item(i, random.uniform(0.05, 0.2))
        )
        tasks.append(task)
    
    # Wait for all tasks
    results = await asyncio.gather(*tasks)
    
    for r in results:
        print(f"  Item {r['id']}: {r['status']} ({r['duration']:.2f}s)")
    
    return results

asyncio.run(process_batch())


# ─── 5. ASYNC ITERATION ───────────────────────

print("\n=== Example 5: Async generators and iteration ===")

async def async_range(start, stop, delay=0.05):
    """Async generator — yields values with delays."""
    for i in range(start, stop):
        await asyncio.sleep(delay)
        yield i

async def consume_async():
    """Consume an async generator."""
    values = []
    async for value in async_range(0, 5):
        values.append(value)
        print(f"  Got: {value}")
    print(f"  Collected: {values}")

asyncio.run(consume_async())


# ─── 6. ERROR HANDLING IN ASYNC ────────────────

print("\n=== Example 6: Async error handling ===")

async def risky_operation(name, should_fail=False):
    """Operation that might fail."""
    await asyncio.sleep(0.05)
    if should_fail:
        raise ValueError(f"{name} failed!")
    return f"{name}: success"

async def handle_errors():
    """Handle errors in concurrent tasks."""
    
    # Method 1: try/except in individual tasks
    async def safe_task(name, should_fail):
        try:
            result = await risky_operation(name, should_fail)
            return {"ok": True, "result": result}
        except Exception as e:
            return {"ok": False, "error": str(e)}
    
    results = await asyncio.gather(
        safe_task("Task-A", False),
        safe_task("Task-B", True),
        safe_task("Task-C", False),
    )
    
    for r in results:
        status = "✅" if r["ok"] else "❌"
        detail = r.get("result", r.get("error"))
        print(f"  {status} {detail}")
    
    # Method 2: return_exceptions=True
    print("\n  Using return_exceptions=True:")
    results2 = await asyncio.gather(
        risky_operation("Op-1", False),
        risky_operation("Op-2", True),
        risky_operation("Op-3", False),
        return_exceptions=True,
    )
    
    for r in results2:
        if isinstance(r, Exception):
            print(f"  ❌ Exception: {r}")
        else:
            print(f"  ✅ {r}")

asyncio.run(handle_errors())


# ─── 7. ASYNC CONTEXT MANAGER ─────────────────

print("\n=== Example 7: Async context manager ===")

class AsyncResource:
    """Simulates an async resource (like a database connection)."""
    
    def __init__(self, name):
        self.name = name
        self.connected = False
    
    async def __aenter__(self):
        print(f"  📂 Opening {self.name}...")
        await asyncio.sleep(0.05)
        self.connected = True
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        print(f"  📁 Closing {self.name}...")
        await asyncio.sleep(0.05)
        self.connected = False
        return False  # Don't suppress exceptions
    
    async def query(self, sql):
        if not self.connected:
            raise RuntimeError("Not connected!")
        await asyncio.sleep(0.05)
        return f"Results for: {sql}"

async def use_resource():
    async with AsyncResource("Database") as db:
        result = await db.query("SELECT * FROM users")
        print(f"  Query result: {result}")
        print(f"  Connected: {db.connected}")
    print(f"  Connected after exit: {db.connected}")

asyncio.run(use_resource())


# ─── 8. PRACTICAL PATTERN: RATE-LIMITED FETCHER ─

print("\n=== Example 8: Rate-limited concurrent fetcher ===")

class AsyncFetcher:
    """Fetches multiple URLs with concurrency limit."""
    
    def __init__(self, max_concurrent=3):
        self.semaphore = asyncio.Semaphore(max_concurrent)
        self.results = []
    
    async def fetch_one(self, url, delay=0.1):
        """Fetch a single URL (rate-limited)."""
        async with self.semaphore:
            print(f"  ⬇ Fetching: {url}")
            await asyncio.sleep(delay)
            result = f"Content of {url}"
            print(f"  ✅ Done: {url}")
            return result
    
    async def fetch_all(self, urls):
        """Fetch all URLs concurrently (with limit)."""
        tasks = [self.fetch_one(url) for url in urls]
        self.results = await asyncio.gather(*tasks)
        return self.results

async def demo_fetcher():
    fetcher = AsyncFetcher(max_concurrent=2)
    urls = [f"https://api.example.com/page/{i}" for i in range(5)]
    
    start = time.time()
    results = await fetcher.fetch_all(urls)
    elapsed = time.time() - start
    
    print(f"\n  Fetched {len(results)} pages in {elapsed:.2f}s")
    print(f"  (2 concurrent × 0.1s each ≈ {0.1 * 5 / 2:.2f}s)")

asyncio.run(demo_fetcher())


# ─── KEY TAKEAWAYS ──────────────────────────────
"""
📌 KEY TAKEAWAYS:
 • async/await enables concurrent I/O without threads
 • asyncio.run() is the entry point for async code
 • await asyncio.sleep() for non-blocking delays
 • asyncio.gather() runs multiple coroutines concurrently
 • asyncio.create_task() starts a task immediately
 • async for and async with for async iteration/context
 • Semaphore limits concurrency (rate limiting)
 • Use return_exceptions=True to handle errors in gather
 • Great for I/O-bound work (APIs, files, databases)

Next: exercise_intro_to_asyncio.py
"""

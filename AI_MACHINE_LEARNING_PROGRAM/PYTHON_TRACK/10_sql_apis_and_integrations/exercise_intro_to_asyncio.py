"""
===========================================================
  📝 EXERCISE 10.4: INTRO TO ASYNCIO
===========================================================
Complete 5 tasks to practice async programming.
"""

import asyncio
import time
import random

# ─── TASK 1: Basic async operations ──────────
"""
Write these async functions:

a) `countdown(name, n)` — prints "{name}: {n}" then "{name}: {n-1}" etc
   down to 0, with 0.05s delay between each. Returns total count.

b) `parallel_countdowns(names, n)` — runs countdown for each name
   concurrently. Returns list of results.
"""

# YOUR CODE HERE


# --- Test ---
try:
    async def test_task1():
        result = await countdown("Test", 3)
        assert result == 4  # 3, 2, 1, 0 = 4 numbers
        
        results = await parallel_countdowns(["A", "B", "C"], 2)
        assert len(results) == 3
        assert all(r == 3 for r in results)  # 2, 1, 0 = 3 each
    
    asyncio.run(test_task1())
    print("✅ Task 1 passed!")
except Exception as e:
    print(f"❌ Task 1 failed: {e}")


# ─── TASK 2: Async task scheduler ────────────
"""
Write a class `AsyncScheduler`:
  - add_task(coro_fn, *args) → register a coroutine to run
  - run_all() → async method, runs all tasks concurrently, returns results
  - run_sequential() → async method, runs tasks one at a time, returns results
  - clear() → remove all pending tasks

Each result should be {"task": index, "result": value, "error": str|None}
"""

# YOUR CODE HERE


# --- Test ---
try:
    async def test_task2():
        async def fast_task(n):
            await asyncio.sleep(0.01)
            return n * 2
        
        async def failing_task():
            await asyncio.sleep(0.01)
            raise ValueError("oops")
        
        s = AsyncScheduler()
        s.add_task(fast_task, 5)
        s.add_task(fast_task, 10)
        s.add_task(failing_task)
        
        results = await s.run_all()
        assert len(results) == 3
        assert results[0]["result"] == 10
        assert results[1]["result"] == 20
        assert results[2]["error"] is not None
        
        s.clear()
        s.add_task(fast_task, 1)
        seq = await s.run_sequential()
        assert len(seq) == 1
    
    asyncio.run(test_task2())
    print("✅ Task 2 passed!")
except Exception as e:
    print(f"❌ Task 2 failed: {e}")


# ─── TASK 3: Rate limiter ────────────────────
"""
Write an async class `RateLimiter`:
  - __init__(self, max_per_second)
  - async acquire() → waits if rate limit would be exceeded
  - async execute(coro) → acquire then run the coroutine
  - count → property, total number of executions

The rate limiter should ensure no more than `max_per_second`
coroutines execute per second.
"""

# YOUR CODE HERE


# --- Test ---
try:
    async def test_task3():
        limiter = RateLimiter(max_per_second=10)
        
        async def quick_task(n):
            return n
        
        start = time.time()
        results = await asyncio.gather(
            *[limiter.execute(quick_task(i)) for i in range(5)]
        )
        elapsed = time.time() - start
        
        assert len(results) == 5
        assert set(results) == {0, 1, 2, 3, 4}
        assert limiter.count == 5
    
    asyncio.run(test_task3())
    print("✅ Task 3 passed!")
except Exception as e:
    print(f"❌ Task 3 failed: {e}")


# ─── TASK 4: Async pipeline ──────────────────
"""
Write a class `AsyncPipeline`:
  - __init__(self)
  - add_stage(name, async_fn) → register a processing stage
  - async process(data) → pass data through all stages sequentially
    Returns {"result": final_data, "stages": [{"name": str, "duration_ms": float}]}
  - async process_batch(items) → process multiple items concurrently
    Returns list of results
"""

# YOUR CODE HERE


# --- Test ---
try:
    async def test_task4():
        async def double(x):
            await asyncio.sleep(0.01)
            return x * 2
        
        async def add_ten(x):
            await asyncio.sleep(0.01)
            return x + 10
        
        async def to_string(x):
            await asyncio.sleep(0.01)
            return str(x)
        
        pipe = AsyncPipeline()
        pipe.add_stage("double", double)
        pipe.add_stage("add_ten", add_ten)
        pipe.add_stage("to_string", to_string)
        
        result = await pipe.process(5)
        assert result["result"] == "20"  # (5*2)+10 = 20 → "20"
        assert len(result["stages"]) == 3
        assert result["stages"][0]["name"] == "double"
        
        batch = await pipe.process_batch([1, 2, 3])
        assert len(batch) == 3
        assert batch[0]["result"] == "12"  # (1*2)+10=12 → "12"
    
    asyncio.run(test_task4())
    print("✅ Task 4 passed!")
except Exception as e:
    print(f"❌ Task 4 failed: {e}")


# ─── TASK 5: Async event emitter ─────────────
"""
Write a class `AsyncEventEmitter`:
  - on(event, async_handler) → register handler for event
  - off(event, handler=None) → remove handler(s)
  - async emit(event, *args) → call all handlers concurrently
    Returns list of results from handlers
  - once(event, async_handler) → handler fires only once then auto-removes
"""

# YOUR CODE HERE


# --- Test ---
try:
    async def test_task5():
        emitter = AsyncEventEmitter()
        results = []
        
        async def handler_a(data):
            await asyncio.sleep(0.01)
            results.append(f"A:{data}")
            return "A"
        
        async def handler_b(data):
            await asyncio.sleep(0.01)
            results.append(f"B:{data}")
            return "B"
        
        emitter.on("test", handler_a)
        emitter.on("test", handler_b)
        
        r = await emitter.emit("test", "hello")
        assert len(r) == 2
        assert "A" in r and "B" in r
        assert len(results) == 2
        
        emitter.off("test", handler_b)
        r2 = await emitter.emit("test", "world")
        assert len(r2) == 1
        
        # Test once
        once_results = []
        async def once_handler(data):
            once_results.append(data)
            return "once"
        
        emitter.once("single", once_handler)
        await emitter.emit("single", "first")
        await emitter.emit("single", "second")
        assert len(once_results) == 1  # Only fired once
    
    asyncio.run(test_task5())
    print("✅ Task 5 passed!")
except Exception as e:
    print(f"❌ Task 5 failed: {e}")


print("\n🎯 All tasks attempted! Review results above.")

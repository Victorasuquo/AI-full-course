"""
===========================================================
  📝 EXERCISE 10.2: WORKING WITH HTTP APIs
===========================================================
Complete 5 tasks to practice API clients and JSON handling.
All tasks use mock/simulated APIs — no network required.
"""

import json

# ─── TASK 1: Mock REST API ───────────────────
"""
Write a class `MockRESTAPI` that simulates a REST API:
  - __init__(self) → empty data store
  - get(resource, id=None) → returns {"status": 200, "data": ...}
                              or {"status": 404, "error": "Not found"}
  - post(resource, data) → creates with auto-increment id
                            returns {"status": 201, "data": {id, **data}}
  - put(resource, id, data) → updates existing
                               returns {"status": 200, "data": ...}
                               or {"status": 404}
  - delete(resource, id) → returns {"status": 200} or {"status": 404}
  - Resources are separate collections (e.g., "users", "posts")
"""

# YOUR CODE HERE


# --- Test ---
try:
    api = MockRESTAPI()
    
    r1 = api.post("users", {"name": "Alice", "email": "alice@test.com"})
    assert r1["status"] == 201
    assert r1["data"]["id"] == 1
    assert r1["data"]["name"] == "Alice"
    
    r2 = api.post("users", {"name": "Bob"})
    assert r2["data"]["id"] == 2
    
    r3 = api.get("users")
    assert r3["status"] == 200
    assert len(r3["data"]) == 2
    
    r4 = api.get("users", 1)
    assert r4["data"]["name"] == "Alice"
    
    r5 = api.put("users", 1, {"name": "Alice Updated"})
    assert r5["status"] == 200
    assert api.get("users", 1)["data"]["name"] == "Alice Updated"
    
    r6 = api.delete("users", 2)
    assert r6["status"] == 200
    assert api.get("users", 2)["status"] == 404
    
    print("✅ Task 1 passed!")
except Exception as e:
    print(f"❌ Task 1 failed: {e}")


# ─── TASK 2: URL builder ─────────────────────
"""
Write a class `URLBuilder` with a fluent API:
  - base(url) → set base URL
  - path(*segments) → append path segments
  - param(key, value) → add query parameter
  - build() → return the final URL string
  
  Handle edge cases: trailing slashes, special characters in params.
"""
# Expected:
#   URLBuilder().base("https://api.com").path("users", "123").param("fields", "name,email").build()
#   → "https://api.com/users/123?fields=name%2Cemail"

# YOUR CODE HERE


# --- Test ---
try:
    url = URLBuilder().base("https://api.com").path("users", "123").build()
    assert url == "https://api.com/users/123"
    
    url2 = (URLBuilder()
        .base("https://api.com/")
        .path("search")
        .param("q", "hello world")
        .param("page", 1)
        .build())
    assert "search" in url2
    assert "q=" in url2
    assert "page=1" in url2
    
    url3 = URLBuilder().base("https://api.com").build()
    assert url3 == "https://api.com"
    
    print("✅ Task 2 passed!")
except Exception as e:
    print(f"❌ Task 2 failed: {e}")


# ─── TASK 3: Response parser ─────────────────
"""
Write a class `APIResponse` that wraps a raw API response:
  - __init__(self, status, body_str, headers=None)
  - ok → property, True if 200 <= status < 300
  - json() → parse body as JSON, return dict/list
  - text → property, returns body as string
  - header(name) → get header value (case-insensitive)
  - is_error → property, True if status >= 400
  - error_message → if JSON body has "error" or "message" key, return it
"""

# YOUR CODE HERE


# --- Test ---
try:
    r1 = APIResponse(200, '{"users": [{"id": 1}]}', {"Content-Type": "application/json"})
    assert r1.ok is True
    assert r1.is_error is False
    assert r1.json()["users"][0]["id"] == 1
    assert r1.header("content-type") == "application/json"
    
    r2 = APIResponse(404, '{"error": "Not found"}')
    assert r2.ok is False
    assert r2.is_error is True
    assert r2.error_message == "Not found"
    
    r3 = APIResponse(201, "Created")
    assert r3.ok is True
    assert r3.text == "Created"
    
    print("✅ Task 3 passed!")
except Exception as e:
    print(f"❌ Task 3 failed: {e}")


# ─── TASK 4: Pagination handler ──────────────
"""
Write a class `PaginatedAPI` that simulates paginated API responses.
  - __init__(self, items, page_size=3)
  - get_page(page_num) → returns:
    {
      "data": [...items on this page...],
      "page": page_num,
      "page_size": page_size,
      "total_pages": N,
      "total_items": N,
      "has_next": bool,
      "has_prev": bool
    }
  - get_all_pages() → returns list of ALL items (fetches every page)
"""

# YOUR CODE HERE


# --- Test ---
try:
    items = [f"item_{i}" for i in range(10)]
    paginated = PaginatedAPI(items, page_size=3)
    
    page1 = paginated.get_page(1)
    assert page1["data"] == ["item_0", "item_1", "item_2"]
    assert page1["page"] == 1
    assert page1["total_pages"] == 4  # 10 items / 3 per page = 4 pages
    assert page1["has_next"] is True
    assert page1["has_prev"] is False
    
    page4 = paginated.get_page(4)
    assert page4["data"] == ["item_9"]  # Last page has 1 item
    assert page4["has_next"] is False
    assert page4["has_prev"] is True
    
    all_items = paginated.get_all_pages()
    assert len(all_items) == 10
    assert all_items == items
    
    print("✅ Task 4 passed!")
except Exception as e:
    print(f"❌ Task 4 failed: {e}")


# ─── TASK 5: API client with middleware ───────
"""
Write a class `APIClientWithMiddleware`:
  - __init__(self, api) → takes a MockRESTAPI instance
  - use(middleware_fn) → register middleware function
  - request(method, resource, id=None, data=None) → process request through middleware chain

Middleware signature: middleware_fn(request_dict, next_fn) → response_dict
  request_dict = {"method": str, "resource": str, "id": int|None, "data": dict|None}

Built-in middleware to implement:
  - logging_middleware: prints method + resource, adds "logged": True to response
  - timing_middleware: adds "duration_ms" to response (use time.time)
"""
import time

# YOUR CODE HERE


# --- Test ---
try:
    api = MockRESTAPI()
    client = APIClientWithMiddleware(api)
    
    logs = []
    def log_middleware(req, next_fn):
        logs.append(f"{req['method']} {req['resource']}")
        response = next_fn(req)
        response["logged"] = True
        return response
    
    def timing_middleware(req, next_fn):
        start = time.time()
        response = next_fn(req)
        response["duration_ms"] = round((time.time() - start) * 1000, 2)
        return response
    
    client.use(log_middleware)
    client.use(timing_middleware)
    
    r1 = client.request("POST", "users", data={"name": "Alice"})
    assert r1["status"] == 201
    assert r1["logged"] is True
    assert "duration_ms" in r1
    assert len(logs) == 1
    
    r2 = client.request("GET", "users")
    assert r2["status"] == 200
    assert len(logs) == 2
    
    print("✅ Task 5 passed!")
except Exception as e:
    print(f"❌ Task 5 failed: {e}")


print("\n🎯 All tasks attempted! Review results above.")

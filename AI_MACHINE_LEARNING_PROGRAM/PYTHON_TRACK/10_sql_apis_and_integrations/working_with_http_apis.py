"""
===========================================================
  📘 LESSON 10.2: WORKING WITH HTTP APIs
===========================================================
Week 10 · Day 2 · ~60 min · Intermediate
===========================================================

Learning Objectives:
  1. Understand HTTP methods (GET, POST, PUT, DELETE)
  2. Use urllib.request for API calls (stdlib)
  3. Parse JSON responses
  4. Handle API errors and timeouts
  5. Build a reusable API client class
  6. Work with authentication headers
"""

import json
import urllib.request
import urllib.parse
import urllib.error
from datetime import datetime

# ─── 1. HTTP FUNDAMENTALS ─────────────────────

print("=== Example 1: HTTP concepts ===")

http_methods = {
    "GET":    "Retrieve data (read-only, safe)",
    "POST":   "Create new resource",
    "PUT":    "Update existing resource (full replacement)",
    "PATCH":  "Partial update of a resource",
    "DELETE": "Remove a resource",
}

for method, desc in http_methods.items():
    print(f"  {method:7s} → {desc}")

status_codes = {
    200: "OK — Request succeeded",
    201: "Created — Resource created",
    400: "Bad Request — Invalid input",
    401: "Unauthorized — Authentication required",
    403: "Forbidden — No permission",
    404: "Not Found — Resource doesn't exist",
    429: "Too Many Requests — Rate limited",
    500: "Internal Server Error",
}

print("\n  Common Status Codes:")
for code, desc in status_codes.items():
    print(f"    {code}: {desc}")


# ─── 2. BASIC GET REQUEST ─────────────────────

print("\n=== Example 2: GET request with urllib ===")

def http_get(url, headers=None, timeout=10):
    """Perform an HTTP GET request."""
    req = urllib.request.Request(url)
    if headers:
        for key, value in headers.items():
            req.add_header(key, value)
    
    try:
        with urllib.request.urlopen(req, timeout=timeout) as response:
            data = response.read().decode("utf-8")
            return {
                "status": response.status,
                "headers": dict(response.headers),
                "body": data,
            }
    except urllib.error.HTTPError as e:
        return {"status": e.code, "error": str(e), "body": e.read().decode()}
    except urllib.error.URLError as e:
        return {"status": 0, "error": str(e.reason)}
    except Exception as e:
        return {"status": 0, "error": str(e)}

# Demo with a simulated response
print("  GET request function created")
print("  Usage: result = http_get('https://api.example.com/data')")
print("  Returns: {'status': 200, 'headers': {...}, 'body': '...'}")


# ─── 3. WORKING WITH JSON ─────────────────────

print("\n=== Example 3: JSON parsing ===")

# Simulated API response
api_response = json.dumps({
    "users": [
        {"id": 1, "name": "Alice", "email": "alice@example.com"},
        {"id": 2, "name": "Bob", "email": "bob@example.com"},
    ],
    "total": 2,
    "page": 1,
})

data = json.loads(api_response)
print(f"  Total users: {data['total']}")
for user in data["users"]:
    print(f"    {user['id']}: {user['name']} ({user['email']})")

# Pretty print
print(f"\n  Pretty JSON:")
print(json.dumps(data, indent=2))


# ─── 4. POST REQUEST ──────────────────────────

print("\n=== Example 4: POST request ===")

def http_post(url, data, headers=None, timeout=10):
    """Perform an HTTP POST request with JSON body."""
    json_data = json.dumps(data).encode("utf-8")
    
    req = urllib.request.Request(url, data=json_data, method="POST")
    req.add_header("Content-Type", "application/json")
    
    if headers:
        for key, value in headers.items():
            req.add_header(key, value)
    
    try:
        with urllib.request.urlopen(req, timeout=timeout) as response:
            return {
                "status": response.status,
                "body": json.loads(response.read().decode("utf-8")),
            }
    except urllib.error.HTTPError as e:
        return {"status": e.code, "error": e.read().decode()}
    except Exception as e:
        return {"status": 0, "error": str(e)}

print("  POST function created")
print('  Usage: http_post("https://api.example.com/users", {"name": "Alice"})')


# ─── 5. URL BUILDING AND QUERY PARAMS ─────────

print("\n=== Example 5: URL construction ===")

def build_url(base, path="", params=None):
    """Build a URL with path and query parameters."""
    url = base.rstrip("/")
    if path:
        url += "/" + path.lstrip("/")
    if params:
        query = urllib.parse.urlencode(params)
        url += "?" + query
    return url

# Examples
urls = [
    build_url("https://api.example.com", "users"),
    build_url("https://api.example.com", "users/1"),
    build_url("https://api.example.com", "search", {"q": "python", "page": 1}),
    build_url("https://api.example.com", "data", {"name": "hello world", "limit": 10}),
]

for url in urls:
    print(f"  {url}")


# ─── 6. ERROR HANDLING ────────────────────────

print("\n=== Example 6: Robust error handling ===")

class APIError(Exception):
    """Custom API error with status code."""
    def __init__(self, status, message, response=None):
        self.status = status
        self.message = message
        self.response = response
        super().__init__(f"HTTP {status}: {message}")


def safe_api_call(url, method="GET", data=None, retries=3, timeout=10):
    """Make an API call with retry logic."""
    last_error = None
    
    for attempt in range(1, retries + 1):
        try:
            if method == "GET":
                req = urllib.request.Request(url)
            else:
                json_data = json.dumps(data).encode("utf-8") if data else None
                req = urllib.request.Request(url, data=json_data, method=method)
                req.add_header("Content-Type", "application/json")
            
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                body = json.loads(resp.read().decode("utf-8"))
                return body
                
        except urllib.error.HTTPError as e:
            last_error = APIError(e.code, str(e))
            if e.code < 500:  # Don't retry client errors
                raise last_error
            print(f"    Attempt {attempt}/{retries}: Server error {e.code}")
            
        except urllib.error.URLError as e:
            last_error = APIError(0, str(e.reason))
            print(f"    Attempt {attempt}/{retries}: {e.reason}")
        
        except Exception as e:
            last_error = APIError(0, str(e))
            print(f"    Attempt {attempt}/{retries}: {e}")
    
    raise last_error

print("  safe_api_call() with retry logic created")


# ─── 7. API CLIENT CLASS ──────────────────────

print("\n=== Example 7: Reusable API client ===")

class APIClient:
    """Reusable REST API client."""
    
    def __init__(self, base_url, headers=None, timeout=10):
        self.base_url = base_url.rstrip("/")
        self.default_headers = headers or {}
        self.timeout = timeout
        self._request_log = []
    
    def _request(self, method, path, data=None, params=None):
        """Make an HTTP request."""
        url = f"{self.base_url}/{path.lstrip('/')}"
        if params:
            url += "?" + urllib.parse.urlencode(params)
        
        body = json.dumps(data).encode("utf-8") if data else None
        req = urllib.request.Request(url, data=body, method=method)
        
        req.add_header("Content-Type", "application/json")
        req.add_header("Accept", "application/json")
        for k, v in self.default_headers.items():
            req.add_header(k, v)
        
        self._request_log.append({
            "method": method,
            "url": url,
            "timestamp": datetime.now().isoformat(),
        })
        
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                return {
                    "ok": True,
                    "status": resp.status,
                    "data": json.loads(resp.read().decode("utf-8")),
                }
        except urllib.error.HTTPError as e:
            return {
                "ok": False,
                "status": e.code,
                "error": e.read().decode("utf-8"),
            }
        except Exception as e:
            return {"ok": False, "status": 0, "error": str(e)}
    
    def get(self, path, params=None):
        return self._request("GET", path, params=params)
    
    def post(self, path, data):
        return self._request("POST", path, data=data)
    
    def put(self, path, data):
        return self._request("PUT", path, data=data)
    
    def delete(self, path):
        return self._request("DELETE", path)
    
    @property
    def request_count(self):
        return len(self._request_log)

# Demo
client = APIClient(
    "https://jsonplaceholder.typicode.com",
    headers={"X-Custom-Header": "demo"}
)
print(f"  Client created for: {client.base_url}")
print(f"  Default headers: {client.default_headers}")
print(f"  Timeout: {client.timeout}s")


# ─── 8. MOCK API FOR TESTING ──────────────────

print("\n=== Example 8: Mock API for offline testing ===")

class MockAPI:
    """Simulates a REST API for testing without network."""
    
    def __init__(self):
        self._data = {}
        self._next_id = 1
    
    def get(self, resource, id=None):
        if id:
            item = self._data.get(resource, {}).get(id)
            if item:
                return {"status": 200, "data": item}
            return {"status": 404, "error": "Not found"}
        items = list(self._data.get(resource, {}).values())
        return {"status": 200, "data": items, "total": len(items)}
    
    def post(self, resource, data):
        if resource not in self._data:
            self._data[resource] = {}
        item = {"id": self._next_id, **data}
        self._data[resource][self._next_id] = item
        self._next_id += 1
        return {"status": 201, "data": item}
    
    def put(self, resource, id, data):
        if resource in self._data and id in self._data[resource]:
            self._data[resource][id].update(data)
            return {"status": 200, "data": self._data[resource][id]}
        return {"status": 404, "error": "Not found"}
    
    def delete(self, resource, id):
        if resource in self._data and id in self._data[resource]:
            del self._data[resource][id]
            return {"status": 200, "message": "Deleted"}
        return {"status": 404, "error": "Not found"}

# Use MockAPI
api = MockAPI()

# CRUD operations
print("  Creating users:")
r1 = api.post("users", {"name": "Alice", "email": "alice@test.com"})
r2 = api.post("users", {"name": "Bob", "email": "bob@test.com"})
print(f"    POST → {r1['data']}")
print(f"    POST → {r2['data']}")

print("\n  Listing all users:")
result = api.get("users")
for user in result["data"]:
    print(f"    {user}")

print("\n  Getting user 1:")
print(f"    GET → {api.get('users', 1)['data']}")

print("\n  Updating user 1:")
api.put("users", 1, {"name": "Alice Updated"})
print(f"    PUT → {api.get('users', 1)['data']}")

print("\n  Deleting user 2:")
print(f"    DELETE → {api.delete('users', 2)}")
print(f"    Remaining users: {api.get('users')['total']}")


# ─── KEY TAKEAWAYS ──────────────────────────────
"""
📌 KEY TAKEAWAYS:
 • HTTP: GET=read, POST=create, PUT=update, DELETE=remove
 • urllib.request is built-in; requests library is more ergonomic
 • Always parse JSON responses with json.loads()
 • Use parameterized URLs with urllib.parse.urlencode()
 • Handle errors: HTTPError (4xx/5xx), URLError (network), timeouts
 • Build reusable APIClient classes for clean code
 • MockAPI enables testing without network access

Next: exercise_working_with_http_apis.py
"""

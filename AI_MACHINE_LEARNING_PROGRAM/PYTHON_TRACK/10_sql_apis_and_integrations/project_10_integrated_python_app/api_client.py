"""
===========================================================
  🏗️ PROJECT 10: API Client Layer
===========================================================
Provides a mock API client for enriching contact data.
Works offline — simulates external API responses.
"""

import json
import random
import time
from datetime import datetime


class MockExternalAPI:
    """Simulates an external contact enrichment API.
    No network required — returns realistic fake data.
    """
    
    # Simulated company database
    _companies = {
        "example.com": {"company": "Example Corp", "industry": "Technology", "size": "100-500"},
        "test.com": {"company": "Test Inc", "industry": "Software", "size": "50-100"},
        "acme.com": {"company": "Acme Co", "industry": "Manufacturing", "size": "500-1000"},
    }
    
    _social_profiles = [
        "linkedin.com/in/", "twitter.com/", "github.com/"
    ]
    
    def __init__(self, latency_ms=50, error_rate=0.05):
        self.latency_ms = latency_ms
        self.error_rate = error_rate
        self.request_count = 0
        self._cache = {}
    
    def _simulate_latency(self):
        """Simulate network latency."""
        time.sleep(self.latency_ms / 1000)
    
    def _maybe_error(self):
        """Randomly simulate API errors."""
        if random.random() < self.error_rate:
            errors = [
                (429, "Rate limit exceeded"),
                (500, "Internal server error"),
                (503, "Service unavailable"),
            ]
            code, msg = random.choice(errors)
            return {"status": code, "error": msg}
        return None
    
    def enrich_email(self, email):
        """Look up additional info based on email domain."""
        self.request_count += 1
        self._simulate_latency()
        
        error = self._maybe_error()
        if error:
            return error
        
        if not email or "@" not in email:
            return {"status": 400, "error": "Invalid email"}
        
        domain = email.split("@")[1]
        company_info = self._companies.get(domain, {
            "company": f"{domain.split('.')[0].title()} LLC",
            "industry": "Unknown",
            "size": "1-50",
        })
        
        username = email.split("@")[0]
        return {
            "status": 200,
            "data": {
                "email": email,
                "company": company_info,
                "social": [
                    f"https://{platform}{username}" 
                    for platform in random.sample(self._social_profiles, k=random.randint(1, 3))
                ],
                "enriched_at": datetime.now().isoformat(),
            }
        }
    
    def verify_email(self, email):
        """Check if an email appears valid."""
        self.request_count += 1
        self._simulate_latency()
        
        if not email or "@" not in email:
            return {"status": 200, "data": {"email": email, "valid": False, "reason": "Invalid format"}}
        
        domain = email.split("@")[1]
        valid = "." in domain and len(domain) > 3
        
        return {
            "status": 200,
            "data": {
                "email": email,
                "valid": valid,
                "disposable": domain in ["tempmail.com", "throwaway.com"],
                "reason": "Valid" if valid else "Invalid domain",
            }
        }
    
    def search_contacts(self, query, limit=5):
        """Search for contacts (simulated)."""
        self.request_count += 1
        self._simulate_latency()
        
        # Generate fake results
        names = ["Alice Johnson", "Bob Smith", "Charlie Brown",
                 "Diana Prince", "Eve Wilson", "Frank Castle"]
        results = []
        for name in names:
            if query.lower() in name.lower():
                results.append({
                    "name": name,
                    "email": f"{name.split()[0].lower()}@example.com",
                    "score": round(random.uniform(0.5, 1.0), 2),
                })
        
        return {
            "status": 200,
            "data": {
                "query": query,
                "results": results[:limit],
                "total": len(results),
            }
        }


class APIClient:
    """High-level API client with caching and retry logic."""
    
    def __init__(self, api=None, cache_ttl=300, max_retries=3):
        self.api = api or MockExternalAPI()
        self.cache_ttl = cache_ttl
        self.max_retries = max_retries
        self._cache = {}
        self._stats = {"hits": 0, "misses": 0, "errors": 0, "retries": 0}
    
    def _cache_key(self, method, *args):
        return f"{method}:{':'.join(str(a) for a in args)}"
    
    def _get_cached(self, key):
        if key in self._cache:
            entry = self._cache[key]
            if time.time() - entry["time"] < self.cache_ttl:
                self._stats["hits"] += 1
                return entry["data"]
            del self._cache[key]
        self._stats["misses"] += 1
        return None
    
    def _set_cache(self, key, data):
        self._cache[key] = {"data": data, "time": time.time()}
    
    def _call_with_retry(self, fn, *args):
        """Call API function with retry logic."""
        for attempt in range(self.max_retries):
            result = fn(*args)
            if result.get("status", 0) < 400:
                return result
            if result.get("status") in (400, 404):
                return result  # Don't retry client errors
            self._stats["retries"] += 1
        
        self._stats["errors"] += 1
        return result
    
    def enrich(self, email):
        """Enrich a contact by email with caching."""
        key = self._cache_key("enrich", email)
        cached = self._get_cached(key)
        if cached:
            return cached
        
        result = self._call_with_retry(self.api.enrich_email, email)
        if result.get("status") == 200:
            self._set_cache(key, result)
        return result
    
    def verify(self, email):
        """Verify an email address."""
        return self._call_with_retry(self.api.verify_email, email)
    
    def search(self, query, limit=5):
        """Search for contacts."""
        key = self._cache_key("search", query, limit)
        cached = self._get_cached(key)
        if cached:
            return cached
        
        result = self._call_with_retry(self.api.search_contacts, query, limit)
        if result.get("status") == 200:
            self._set_cache(key, result)
        return result
    
    @property
    def stats(self):
        return {**self._stats, "api_requests": self.api.request_count}


if __name__ == "__main__":
    client = APIClient()
    
    # Enrich
    result = client.enrich("alice@example.com")
    print(f"Enrich: {json.dumps(result, indent=2)}")
    
    # Verify
    result = client.verify("bob@test.com")
    print(f"\nVerify: {json.dumps(result, indent=2)}")
    
    # Search
    result = client.search("Alice")
    print(f"\nSearch: {json.dumps(result, indent=2)}")
    
    # Cache hit
    result = client.enrich("alice@example.com")
    print(f"\nStats: {client.stats}")
    print("✅ API client working!")

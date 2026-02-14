"""
===========================================================
✏️  EXERCISE 7.5: PACKAGING & PROJECT STRUCTURE
===========================================================
Week 7 | Practice | 5 Tasks
Ref: packaging_and_project_structure.py
===========================================================
"""

# ─────────────────────────────────────────────
# TASK 1 — Module System Simulation
# ─────────────────────────────────────────────
# Create a ModuleRegistry class that simulates Python's
# import system. It should support:
#   register(name, module_dict)  - register a "module"
#   resolve(dotted_name)         - resolve "pkg.sub.func"
#   list_modules()               - return all registered names
#   unregister(name)             - remove a module
#
# module_dict is a dict like {"func1": <fn>, "var": 42, ...}
# resolve("math.sqrt") → looks up module "math", key "sqrt"
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    registry = ModuleRegistry()
    registry.register("math_utils", {
        "add": lambda a, b: a + b,
        "multiply": lambda a, b: a * b,
    })
    registry.register("string_utils", {
        "upper": str.upper,
        "lower": str.lower,
    })
    
    add_fn = registry.resolve("math_utils.add")
    assert add_fn(2, 3) == 5
    
    upper_fn = registry.resolve("string_utils.upper")
    assert upper_fn("hello") == "HELLO"
    
    assert "math_utils" in registry.list_modules()
    
    registry.unregister("math_utils")
    assert "math_utils" not in registry.list_modules()
    
    try:
        registry.resolve("math_utils.add")
        assert False, "Should raise"
    except KeyError:
        pass
    
    print("✅ Task 1 passed!")
except Exception as e:
    print(f"❌ Task 1 failed: {e}")


# ─────────────────────────────────────────────
# TASK 2 — Package __init__.py Generator
# ─────────────────────────────────────────────
# Write generate_init_py(module_names, package_name) that
# returns a string of a proper __init__.py:
#
# generate_init_py(["utils", "models", "views"], "myapp")
# →
# '''
# """myapp package."""
#
# from myapp.utils import *
# from myapp.models import *
# from myapp.views import *
#
# __all__ = ["utils", "models", "views"]
# __version__ = "0.1.0"
# '''
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    result = generate_init_py(["utils", "models", "views"], "myapp")
    assert "from myapp.utils import" in result
    assert "from myapp.models import" in result
    assert "__all__" in result
    assert "__version__" in result
    assert '"""myapp package."""' in result or "myapp" in result
    print("✅ Task 2 passed!")
except Exception as e:
    print(f"❌ Task 2 failed: {e}")


# ─────────────────────────────────────────────
# TASK 3 — pyproject.toml Builder
# ─────────────────────────────────────────────
# Write build_pyproject_toml(config) that takes a dict and
# returns valid TOML content for a pyproject.toml file.
#
# config = {
#     "name": "my-package",
#     "version": "1.0.0",
#     "description": "A cool package",
#     "author": "Alice",
#     "email": "alice@example.com",
#     "python_requires": ">=3.9",
#     "dependencies": ["requests>=2.28", "click"],
#     "dev_dependencies": ["pytest", "black"],
# }
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    config = {
        "name": "my-package",
        "version": "1.0.0",
        "description": "A cool package",
        "author": "Alice",
        "email": "alice@example.com",
        "python_requires": ">=3.9",
        "dependencies": ["requests>=2.28", "click"],
        "dev_dependencies": ["pytest", "black"],
    }
    toml = build_pyproject_toml(config)
    assert "[build-system]" in toml or "[project]" in toml
    assert "my-package" in toml
    assert "1.0.0" in toml
    assert "requests" in toml
    assert "pytest" in toml
    print("✅ Task 3 passed!")
except Exception as e:
    print(f"❌ Task 3 failed: {e}")


# ─────────────────────────────────────────────
# TASK 4 — Import Analyzer
# ─────────────────────────────────────────────
# Write analyze_imports(source_code) that parses Python source
# and returns:
#   {
#     "standard_lib": ["os", "sys"],
#     "third_party": ["requests", "numpy"],
#     "relative": [".utils", "..models"],
#     "from_imports": {"os": ["path"], "typing": ["List", "Dict"]},
#     "total": 6
#   }
# Use the ast module to parse — don't use regex.
# Classify: if it's in sys.stdlib_module_names → standard_lib
#           if it starts with . → relative
#           else → third_party
# ─────────────────────────────────────────────

import ast
import sys

# YOUR CODE HERE


# ── Test ──
try:
    code = """
import os
import sys
import requests
import numpy as np
from typing import List, Dict
from os.path import join
from .utils import helper
from ..models import User
"""
    result = analyze_imports(code)
    assert "os" in result["standard_lib"]
    assert "sys" in result["standard_lib"]
    assert "requests" in result["third_party"]
    assert "numpy" in result["third_party"]
    assert ".utils" in result["relative"] or "utils" in str(result["relative"])
    assert "typing" in result["from_imports"] or "List" in str(result)
    assert result["total"] >= 6
    print("✅ Task 4 passed!")
except Exception as e:
    print(f"❌ Task 4 failed: {e}")


# ─────────────────────────────────────────────
# TASK 5 — Namespace Package Simulator
# ─────────────────────────────────────────────
# Build a Namespace class that supports dot-access for
# nested attributes, like a package hierarchy:
#
#   ns = Namespace()
#   ns.set("app.db.connection", "postgres://...")
#   ns.set("app.db.pool_size", 5)
#   ns.set("app.api.version", "v2")
#   ns.get("app.db.connection") → "postgres://..."
#   ns.get("app.api.version") → "v2"
#   ns.get("app.missing", default=None) → None
#   ns.list_keys() → ["app.db.connection", "app.db.pool_size", "app.api.version"]
#   ns.to_dict() → {"app": {"db": {"connection": ..., "pool_size": 5}, "api": {"version": "v2"}}}
#   ns.delete("app.db.pool_size")
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    ns = Namespace()
    ns.set("app.db.connection", "postgres://localhost")
    ns.set("app.db.pool_size", 5)
    ns.set("app.api.version", "v2")
    ns.set("app.api.prefix", "/api")
    
    assert ns.get("app.db.connection") == "postgres://localhost"
    assert ns.get("app.db.pool_size") == 5
    assert ns.get("app.api.version") == "v2"
    assert ns.get("app.missing", default=None) is None
    
    keys = ns.list_keys()
    assert len(keys) == 4
    assert "app.db.connection" in keys
    
    d = ns.to_dict()
    assert d["app"]["db"]["connection"] == "postgres://localhost"
    assert d["app"]["api"]["version"] == "v2"
    
    ns.delete("app.db.pool_size")
    assert ns.get("app.db.pool_size", default=None) is None
    assert len(ns.list_keys()) == 3
    
    print("✅ Task 5 passed!")
except Exception as e:
    print(f"❌ Task 5 failed: {e}")

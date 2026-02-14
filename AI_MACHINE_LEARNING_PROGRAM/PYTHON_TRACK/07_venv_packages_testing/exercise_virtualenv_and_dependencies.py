"""
===========================================================
✏️  EXERCISE 7.1: VIRTUAL ENVIRONMENTS & DEPENDENCIES
===========================================================
Week 7 | Practice | 5 Tasks
Ref: virtualenv_and_dependencies.py
===========================================================

NOTE: Most tasks are conceptual/terminal-based.
      Write the answers or code as instructed.
"""

# ─────────────────────────────────────────────
# TASK 1 — Environment Inspector
# ─────────────────────────────────────────────
# Write a function inspect_environment() that returns a dict:
#   {
#     "python_version": "3.12.0",
#     "executable": "/path/to/python",
#     "in_virtualenv": True/False,
#     "platform": "darwin" / "linux" / "win32",
#     "prefix": sys.prefix,
#     "packages_count": 42,
#   }
# ─────────────────────────────────────────────

import sys

# YOUR CODE HERE


# ── Test ──
try:
    info = inspect_environment()
    assert "python_version" in info
    assert "in_virtualenv" in info
    assert "platform" in info
    assert isinstance(info["packages_count"], int)
    print(f"  Python {info['python_version']} on {info['platform']}")
    print(f"  In venv: {info['in_virtualenv']}")
    print(f"  Packages: {info['packages_count']}")
    print("✅ Task 1 passed!")
except Exception as e:
    print(f"❌ Task 1 failed: {e}")


# ─────────────────────────────────────────────
# TASK 2 — Requirements Parser
# ─────────────────────────────────────────────
# Write parse_requirements(text) that parses a requirements.txt
# string and returns a list of dicts:
#   [{"name": "requests", "version": "2.31.0", "operator": "=="},
#    {"name": "numpy", "version": "1.24.0", "operator": ">="},
#    {"name": "flask", "version": None, "operator": None}]
#
# Handle: ==, >=, <=, ~=, !=, and no version
# Skip comments (#) and blank lines
# ─────────────────────────────────────────────

import re

# YOUR CODE HERE


# ── Test ──
try:
    req_text = """
# Production dependencies
requests==2.31.0
numpy>=1.24.0
flask
pandas~=2.0.0

# Dev dependencies
pytest>=7.0.0
black
"""
    result = parse_requirements(req_text)
    assert len(result) == 6
    assert result[0]["name"] == "requests"
    assert result[0]["operator"] == "=="
    assert result[0]["version"] == "2.31.0"
    assert result[2]["name"] == "flask"
    assert result[2]["version"] is None
    print("✅ Task 2 passed!")
except Exception as e:
    print(f"❌ Task 2 failed: {e}")


# ─────────────────────────────────────────────
# TASK 3 — Dependency Checker
# ─────────────────────────────────────────────
# Write check_dependencies(requirements_list) that checks
# which packages are installed and which are missing.
# Returns: {"installed": [...], "missing": [...]}
# Each item: {"name": ..., "required": ">=1.0", "installed": "1.2.3" or None}
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    deps = [
        {"name": "os", "version": None, "operator": None},  # stdlib
        {"name": "sys", "version": None, "operator": None},
        {"name": "nonexistent_pkg_xyz", "version": "1.0", "operator": ">="},
    ]
    result = check_dependencies(deps)
    assert len(result["missing"]) >= 1
    print(f"  Installed: {len(result['installed'])}, Missing: {len(result['missing'])}")
    print("✅ Task 3 passed!")
except Exception as e:
    print(f"❌ Task 3 failed: {e}")


# ─────────────────────────────────────────────
# TASK 4 — .gitignore Generator
# ─────────────────────────────────────────────
# Write generate_gitignore(project_type="python") that returns
# a proper .gitignore string for the given project type.
# Support: "python", "node", "general"
# Python should include: .venv, __pycache__, .pyc, .env, etc.
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    py_ignore = generate_gitignore("python")
    assert ".venv" in py_ignore or ".venv/" in py_ignore
    assert "__pycache__" in py_ignore
    assert ".pyc" in py_ignore
    
    node_ignore = generate_gitignore("node")
    assert "node_modules" in node_ignore
    
    print("✅ Task 4 passed!")
except Exception as e:
    print(f"❌ Task 4 failed: {e}")


# ─────────────────────────────────────────────
# TASK 5 — Project Scaffolder
# ─────────────────────────────────────────────
# Write scaffold_project(name, packages=None) that returns
# a dict representing the project structure:
#   {
#     "directories": ["src/name", "tests", "docs"],
#     "files": {
#       "pyproject.toml": "..content..",
#       "README.md": "# Name\n...",
#       "src/name/__init__.py": "__version__ = '0.1.0'",
#       "tests/__init__.py": "",
#       "tests/test_main.py": "...",
#       ".gitignore": "...",
#       "requirements.txt": "...",
#     }
#   }
# ─────────────────────────────────────────────

# YOUR CODE HERE


# ── Test ──
try:
    project = scaffold_project("my_app", packages=["requests", "click"])
    assert "directories" in project
    assert "files" in project
    assert any("my_app" in d for d in project["directories"])
    assert "pyproject.toml" in project["files"] or "setup.py" in project["files"]
    assert "README.md" in project["files"]
    assert ".gitignore" in project["files"]
    
    # Check requirements include specified packages
    req = project["files"].get("requirements.txt", "")
    assert "requests" in req
    
    print("✅ Task 5 passed!")
except Exception as e:
    print(f"❌ Task 5 failed: {e}")

"""
===========================================================
📘 LESSON 7.1: VIRTUAL ENVIRONMENTS & DEPENDENCIES
===========================================================
Week 7 | Day 1 | Estimated Time: 35-45 minutes
Level: Intermediate
===========================================================

🎯 LEARNING OBJECTIVES:
    1. Understand why virtual environments are essential
    2. Create and manage venvs with venv and pip
    3. Use requirements.txt and pip freeze
    4. Understand dependency resolution
    5. Know about alternative tools (pipenv, poetry, conda)

📚 THEORY:
    WHY VIRTUAL ENVIRONMENTS?
    ─────────────────────────────────────────────
    • Isolate project dependencies
    • Avoid version conflicts between projects
    • Reproducible builds on other machines
    • Don't pollute the system Python

    WORKFLOW:
    ─────────────────────────────────────────────
    1. python -m venv .venv
    2. source .venv/bin/activate  (macOS/Linux)
    3. pip install <packages>
    4. pip freeze > requirements.txt
    5. deactivate
===========================================================
"""

# NOTE: This lesson is mostly about terminal commands.
# The code below demonstrates concepts you can run in Python.

import sys
import os

# =========================================================
# 📝 EXAMPLE 1: Understanding Your Python Environment
# =========================================================
print("=== Current Python Environment ===")

print(f"Python version: {sys.version}")
print(f"Python path: {sys.executable}")
print(f"Platform: {sys.platform}")

# Check if we're in a virtual environment
in_venv = (hasattr(sys, 'real_prefix') or
           (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix))
print(f"In virtual env: {in_venv}")
print(f"sys.prefix: {sys.prefix}")

# =========================================================
# 📝 EXAMPLE 2: Working with pip (Programmatic)
# =========================================================
print("\n=== Installed Packages ===")

try:
    import pkg_resources
    installed = sorted(
        [(d.project_name, d.version) for d in pkg_resources.working_set],
        key=lambda x: x[0].lower()
    )
    print(f"Total packages: {len(installed)}")
    for name, version in installed[:10]:
        print(f"  {name:30s} {version}")
    if len(installed) > 10:
        print(f"  ... and {len(installed) - 10} more")
except ImportError:
    print("  pkg_resources not available")

# =========================================================
# 📝 EXAMPLE 3: Requirements File Format
# =========================================================
print("\n=== requirements.txt Format ===")

requirements_example = """
# ── requirements.txt ──────────────────────
# Exact versions (recommended for production)
requests==2.31.0
flask==3.0.0

# Minimum version
numpy>=1.24.0

# Compatible release (1.24.x but not 1.25)
pandas~=1.24.0

# Version range
scipy>=1.10.0,<2.0.0

# No version (latest — NOT recommended)
beautifulsoup4

# From git
# git+https://github.com/user/repo.git@main

# ── dev-requirements.txt ─────────────────
# pytest>=7.0.0
# black>=23.0.0
# mypy>=1.0.0
"""

print(requirements_example)

# =========================================================
# 📝 EXAMPLE 4: Virtual Environment Commands Reference
# =========================================================
print("=== VENV Command Reference ===")

commands = {
    "Create venv": "python -m venv .venv",
    "Activate (macOS/Linux)": "source .venv/bin/activate",
    "Activate (Windows)": r".venv\Scripts\activate",
    "Install package": "pip install requests",
    "Install from file": "pip install -r requirements.txt",
    "Freeze dependencies": "pip freeze > requirements.txt",
    "List packages": "pip list",
    "Show package info": "pip show requests",
    "Upgrade package": "pip install --upgrade requests",
    "Uninstall": "pip uninstall requests",
    "Deactivate": "deactivate",
}

for desc, cmd in commands.items():
    print(f"  {desc:25s} → {cmd}")

# =========================================================
# 📝 EXAMPLE 5: Checking Import Availability
# =========================================================
print("\n=== Import Availability Check ===")

def check_imports(*modules):
    """Check which modules are available."""
    results = {}
    for mod in modules:
        try:
            __import__(mod)
            results[mod] = "✅ Available"
        except ImportError:
            results[mod] = "❌ Not installed"
    return results

checks = check_imports("os", "sys", "json", "requests", "numpy", "flask", "django")
for mod, status in checks.items():
    print(f"  {mod:15s} {status}")

# =========================================================
# 📝 EXAMPLE 6: Project Structure Best Practice
# =========================================================
print("\n=== Recommended Project Structure ===")

structure = """
my_project/
├── .venv/                 ← Virtual environment (don't commit!)
├── .gitignore             ← Include .venv/ here
├── README.md              ← Project documentation
├── requirements.txt       ← Production dependencies
├── requirements-dev.txt   ← Dev dependencies (pytest, etc.)
├── setup.py / pyproject.toml  ← Package configuration
├── src/
│   └── my_package/
│       ├── __init__.py
│       ├── core.py
│       └── utils.py
├── tests/
│   ├── __init__.py
│   ├── test_core.py
│   └── test_utils.py
└── docs/
    └── ...
"""
print(structure)

# .gitignore content for Python
gitignore = """
# ── .gitignore (Python) ─────────────────
.venv/
__pycache__/
*.pyc
*.pyo
.env
*.egg-info/
dist/
build/
.pytest_cache/
.mypy_cache/
"""
print(gitignore)


# =========================================================
# ✏️  EXERCISE: exercise_virtualenv_and_dependencies.py
# =========================================================

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. ALWAYS use virtual environments for projects
2. python -m venv .venv → activate → pip install → freeze
3. Pin exact versions in requirements.txt for production
4. Never commit .venv/ to git — add it to .gitignore
5. Use separate requirements.txt and requirements-dev.txt
6. Check sys.prefix to verify you're in a venv
7. Alternative tools: pipenv, poetry, conda
"""

"""
===========================================================
📘 LESSON 7.5: PACKAGING & PROJECT STRUCTURE
===========================================================
Week 7 | Day 2 | Estimated Time: 40-50 minutes
Level: Intermediate
===========================================================

🎯 LEARNING OBJECTIVES:
    1. Understand Python packages and modules
    2. Use __init__.py for package initialization
    3. Create proper project structure
    4. Use pyproject.toml / setup.py
    5. Understand imports: absolute vs relative
    6. Build and distribute a package

📚 THEORY:
    MODULE vs PACKAGE:
    ─────────────────────────────────────────────
    Module  → A single .py file
    Package → A directory with __init__.py
    Library → A collection of packages (pip installable)
===========================================================
"""

# =========================================================
# 📝 EXAMPLE 1: Module System
# =========================================================
print("=== Python Module System ===")

import sys
import importlib

# How Python finds modules
print("Module search paths:")
for i, path in enumerate(sys.path[:5]):
    print(f"  {i}. {path}")

# Module info
import os
print(f"\nos module file: {os.__file__}")
print(f"os module name: {os.__name__}")
print(f"os module package: {os.__package__}")

# =========================================================
# 📝 EXAMPLE 2: Package Structure
# =========================================================
print("\n=== Package Structure ===")

structure = """
# ── Minimal Package ──────────────────────
my_package/
├── __init__.py          ← Makes it a package
├── core.py              ← Main logic
└── utils.py             ← Utility functions

# ── Full Project Structure ───────────────
my_project/
├── pyproject.toml       ← Build configuration (modern)
├── setup.py             ← Build script (legacy/fallback)
├── setup.cfg            ← Build metadata (legacy)
├── README.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── src/
│   └── my_package/
│       ├── __init__.py  ← Package init (version, public API)
│       ├── core.py
│       ├── utils.py
│       └── models/
│           ├── __init__.py
│           └── user.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py      ← pytest fixtures
│   ├── test_core.py
│   └── test_utils.py
└── docs/
    ├── conf.py
    └── index.rst
"""
print(structure)

# =========================================================
# 📝 EXAMPLE 3: __init__.py Patterns
# =========================================================
print("=== __init__.py Patterns ===")

init_examples = '''
# ── Pattern 1: Empty (just marks as package) ──
# __init__.py
pass

# ── Pattern 2: Version & Public API ──
# __init__.py
"""My awesome package."""

__version__ = "1.0.0"
__author__ = "Your Name"

from .core import MyClass, main_function
from .utils import helper

# Users can now do:
# from my_package import MyClass
# instead of:
# from my_package.core import MyClass

# ── Pattern 3: Lazy imports ──
# __init__.py
def __getattr__(name):
    if name == "heavy_module":
        from . import heavy_module
        return heavy_module
    raise AttributeError(f"module has no attribute {name}")

# ── Pattern 4: __all__ for * imports ──
# __init__.py
__all__ = ["MyClass", "helper", "main_function"]
'''
print(init_examples)

# =========================================================
# 📝 EXAMPLE 4: Import Patterns
# =========================================================
print("=== Import Patterns ===")

import_examples = '''
# ── Absolute Imports (recommended) ────────
from my_package.core import MyClass
from my_package.utils import helper
import my_package.models.user as user_model

# ── Relative Imports (within a package) ───
# In my_package/core.py:
from .utils import helper          # same package
from .models.user import User      # subpackage
from ..other_package import thing   # parent package

# ── Import Best Practices ────────────────
# ✅ Good
import os
from pathlib import Path
from typing import List, Dict

# ❌ Bad
from os import *        # Pollutes namespace
import os, sys, json    # One import per line

# ✅ Group imports (PEP 8 order)
# 1. Standard library
import os
import sys

# 2. Third-party
import requests
import numpy as np

# 3. Local/project
from my_package import core
'''
print(import_examples)

# =========================================================
# 📝 EXAMPLE 5: pyproject.toml (Modern Config)
# =========================================================
print("=== pyproject.toml ===")

pyproject_example = '''
# ── pyproject.toml ─────────────────────────
[build-system]
requires = ["setuptools>=68.0", "wheel"]
build-backend = "setuptools.backends._legacy:_Backend"

[project]
name = "my-package"
version = "1.0.0"
description = "A short description"
readme = "README.md"
license = {text = "MIT"}
requires-python = ">=3.9"
authors = [
    {name = "Your Name", email = "you@example.com"},
]

dependencies = [
    "requests>=2.28.0",
    "click>=8.0.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=7.0.0",
    "black>=23.0.0",
    "mypy>=1.0.0",
]

[project.scripts]
my-cli = "my_package.cli:main"

[tool.pytest.ini_options]
testpaths = ["tests"]

[tool.black]
line-length = 88
'''
print(pyproject_example)

# =========================================================
# 📝 EXAMPLE 6: Build & Distribute Commands
# =========================================================
print("=== Build & Distribute ===")

build_cmds = """
# Install build tools
pip install build twine

# Build the package
python -m build
# Creates:
#   dist/my_package-1.0.0.tar.gz
#   dist/my_package-1.0.0-py3-none-any.whl

# Install locally for development
pip install -e .          # Editable install
pip install -e ".[dev]"   # With dev dependencies

# Upload to PyPI (public)
twine upload dist/*

# Upload to TestPyPI (testing)
twine upload --repository testpypi dist/*

# Install from PyPI
pip install my-package
"""
print(build_cmds)


# =========================================================
# ✏️  EXERCISE: exercise_packaging_and_project_structure.py
# =========================================================

# =========================================================
# 🔑 KEY TAKEAWAYS:
# =========================================================
"""
1. Packages = directory + __init__.py
2. Use src/ layout for clean separation
3. __init__.py defines the public API
4. Prefer absolute imports over relative
5. pyproject.toml is the modern configuration standard
6. pip install -e . for development installs
7. Group imports: stdlib → third-party → local
8. Use __all__ to control 'from package import *'
"""

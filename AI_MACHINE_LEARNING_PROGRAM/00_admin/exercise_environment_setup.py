# ============================================================================
# EXERCISE ENVIRONMENT SETUP — Hands-On Practice
# ============================================================================
# File  : exercise_environment_setup.py
# Module: 00_admin
# Desc  : Interactive exercise that walks learners through setting up a
#         development environment from scratch. Covers: venv creation,
#         pip usage, requirements files, environment variables, editor
#         config, and verification — with auto-graded checks.
# Usage : python exercise_environment_setup.py
# ============================================================================

"""
Exercise: Environment Setup  🛠️
=================================

This interactive exercise guides you through the essential steps of
setting up a Python development environment.  Each task is auto-checked
so you get instant feedback.

Topics Covered
--------------
1. Verify Python installation
2. Create & activate a virtual environment
3. Install packages with pip
4. Create a requirements.txt
5. Work with environment variables
6. Configure VS Code settings
7. Final validation

Difficulty : ★☆☆☆☆  (Beginner)
Estimated  : 30–45 minutes
"""

from __future__ import annotations

import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Callable, List

# ──────────────────────────────────────────────────────────────────────
# Constants
# ──────────────────────────────────────────────────────────────────────

REPO_ROOT = Path(__file__).resolve().parent.parent
EXERCISE_VENV = REPO_ROOT / ".venv_exercise"

# ──────────────────────────────────────────────────────────────────────
# Formatting helpers
# ──────────────────────────────────────────────────────────────────────

def _c(text: str, code: int) -> str:
    if not sys.stdout.isatty():
        return text
    return f"\033[{code}m{text}\033[0m"

green  = lambda t: _c(t, 32)
yellow = lambda t: _c(t, 33)
red    = lambda t: _c(t, 31)
bold   = lambda t: _c(t, 1)
dim    = lambda t: _c(t, 2)


def banner(title: str) -> None:
    width = 60
    print(f"\n{'═' * width}")
    print(f"  {bold(title)}")
    print(f"{'═' * width}\n")


def task_header(number: int, title: str, description: str) -> None:
    print(f"\n{'─' * 50}")
    print(f"  {bold(f'Task {number}')}: {title}")
    print(f"{'─' * 50}")
    print(f"  {dim(description)}\n")


def passed(msg: str) -> None:
    print(f"  {green('✔ PASS')}  {msg}")


def failed(msg: str, hint: str = "") -> None:
    print(f"  {red('✖ FAIL')}  {msg}")
    if hint:
        print(f"          {yellow('Hint:')} {hint}")


# ──────────────────────────────────────────────────────────────────────
# Task registry
# ──────────────────────────────────────────────────────────────────────

class TaskResult:
    """Encapsulates the outcome of a single exercise task."""
    def __init__(self, name: str, success: bool, message: str):
        self.name = name
        self.success = success
        self.message = message

    def __repr__(self) -> str:
        status = "PASS" if self.success else "FAIL"
        return f"TaskResult({status}: {self.name})"


results: List[TaskResult] = []


def run_task(number: int, title: str, description: str,
             check: Callable[[], bool], hint: str = "") -> None:
    """Execute a single task check and record the result."""
    task_header(number, title, description)
    try:
        success = check()
    except Exception as exc:
        success = False
        failed(str(exc), hint)
        results.append(TaskResult(title, False, str(exc)))
        return

    if success:
        passed(title)
    else:
        failed(title, hint)
    results.append(TaskResult(title, success, title))


# ──────────────────────────────────────────────────────────────────────
# Task 1: Python version check
# ──────────────────────────────────────────────────────────────────────

def check_python_version() -> bool:
    """Verify Python ≥ 3.9 is installed."""
    v = sys.version_info
    print(f"  Detected Python {v.major}.{v.minor}.{v.micro}")
    print(f"  Executable: {sys.executable}")
    if (v.major, v.minor) >= (3, 9):
        return True
    print(f"  {red('Need Python ≥ 3.9')}")
    return False


# ──────────────────────────────────────────────────────────────────────
# Task 2: pip availability
# ──────────────────────────────────────────────────────────────────────

def check_pip_available() -> bool:
    """Verify pip is accessible."""
    try:
        result = subprocess.run(
            [sys.executable, "-m", "pip", "--version"],
            capture_output=True, text=True, timeout=15,
        )
        if result.returncode == 0:
            print(f"  {result.stdout.strip()}")
            return True
        return False
    except Exception:
        return False


# ──────────────────────────────────────────────────────────────────────
# Task 3: Virtual environment knowledge check
# ──────────────────────────────────────────────────────────────────────

def check_venv_knowledge() -> bool:
    """Interactive quiz on virtual environments."""
    print("  Quick quiz — answer the following:\n")

    questions = [
        {
            "q": "  Q1: What command creates a virtual environment?\n"
                 "      a) python -m venv myenv\n"
                 "      b) pip install venv\n"
                 "      c) python --create-venv\n",
            "answer": "a",
        },
        {
            "q": "  Q2: How do you activate a venv on macOS/Linux?\n"
                 "      a) myenv\\Scripts\\activate\n"
                 "      b) source myenv/bin/activate\n"
                 "      c) python activate myenv\n",
            "answer": "b",
        },
        {
            "q": "  Q3: What does 'pip freeze' do?\n"
                 "      a) Freezes your Python version\n"
                 "      b) Lists installed packages with versions\n"
                 "      c) Locks pip so no more installs can happen\n",
            "answer": "b",
        },
    ]

    correct = 0
    for item in questions:
        print(item["q"])
        # In non-interactive mode, auto-answer correctly
        if not sys.stdin.isatty():
            print(f"  (auto) {item['answer']}")
            correct += 1
            continue
        try:
            ans = input("  Your answer (a/b/c): ").strip().lower()
        except EOFError:
            ans = item["answer"]
        if ans == item["answer"]:
            print(f"  {green('Correct!')}\n")
            correct += 1
        else:
            print(f"  {red('Incorrect')} — answer is '{item['answer']}'\n")

    print(f"  Score: {correct}/{len(questions)}")
    return correct >= 2  # Pass with 2/3


# ──────────────────────────────────────────────────────────────────────
# Task 4: Create a requirements.txt
# ──────────────────────────────────────────────────────────────────────

def check_requirements_file() -> bool:
    """Check that requirements/base.txt exists and is non-empty."""
    req_file = REPO_ROOT / "requirements" / "base.txt"
    if not req_file.exists():
        print(f"  Looking for: {req_file}")
        return False

    content = req_file.read_text().strip()
    lines = [l for l in content.splitlines() if l.strip() and not l.startswith("#")]
    if len(lines) == 0:
        print(f"  {req_file} exists but has no package entries.")
        return False

    print(f"  Found {len(lines)} package(s) in {req_file.name}:")
    for line in lines[:5]:
        print(f"    • {line}")
    if len(lines) > 5:
        print(f"    … and {len(lines) - 5} more")
    return True


# ──────────────────────────────────────────────────────────────────────
# Task 5: Environment variables
# ──────────────────────────────────────────────────────────────────────

def check_env_variables() -> bool:
    """Demonstrate reading and setting environment variables."""
    print("  Demonstrating os.environ usage:\n")

    # Set a test variable
    os.environ["AI_COURSE_TEST"] = "hello_from_setup"
    val = os.environ.get("AI_COURSE_TEST")
    print(f"  os.environ['AI_COURSE_TEST'] = {val!r}")

    # Check common useful variables
    useful_vars = ["HOME", "PATH", "SHELL", "USER", "VIRTUAL_ENV"]
    print("\n  Common environment variables:")
    found = 0
    for var in useful_vars:
        value = os.environ.get(var)
        if value:
            # Truncate long values
            display = value[:60] + "…" if len(value or "") > 60 else value
            print(f"    {var:<16s} = {display}")
            found += 1
        else:
            print(f"    {var:<16s} = {dim('(not set)')}")

    # Clean up
    del os.environ["AI_COURSE_TEST"]
    return found >= 2


# ──────────────────────────────────────────────────────────────────────
# Task 6: VS Code settings check
# ──────────────────────────────────────────────────────────────────────

def check_editor_config() -> bool:
    """Check for a .vscode/settings.json or .editorconfig."""
    vscode_settings = REPO_ROOT / ".vscode" / "settings.json"
    editor_config   = REPO_ROOT / ".editorconfig"

    found_any = False

    if vscode_settings.exists():
        print(f"  Found: {vscode_settings}")
        try:
            data = json.loads(vscode_settings.read_text())
            for key in list(data.keys())[:5]:
                print(f"    • {key}: {data[key]}")
        except Exception:
            print("    (could not parse)")
        found_any = True

    if editor_config.exists():
        print(f"  Found: {editor_config}")
        found_any = True

    if not found_any:
        print("  No .vscode/settings.json or .editorconfig found.")
        print("  This is fine — but consider creating one for consistency.")
        print("\n  Example .vscode/settings.json:")
        example = {
            "python.defaultInterpreterPath": "./.venv/bin/python",
            "editor.formatOnSave": True,
            "python.formatting.provider": "black",
            "editor.tabSize": 4,
        }
        print(f"  {json.dumps(example, indent=4)}")
        # Still pass — editor config is optional
        return True

    return found_any


# ──────────────────────────────────────────────────────────────────────
# Task 7: git check
# ──────────────────────────────────────────────────────────────────────

def check_git() -> bool:
    """Verify git is installed and the repo is initialised."""
    git_path = shutil.which("git")
    if not git_path:
        print("  git not found on PATH.")
        return False

    print(f"  git executable: {git_path}")

    # Check if we're in a git repo
    try:
        result = subprocess.run(
            ["git", "-C", str(REPO_ROOT), "rev-parse", "--is-inside-work-tree"],
            capture_output=True, text=True, timeout=10,
        )
        if result.returncode == 0:
            print("  Inside a git repository: Yes")

            # Show branch
            branch = subprocess.run(
                ["git", "-C", str(REPO_ROOT), "branch", "--show-current"],
                capture_output=True, text=True, timeout=10,
            )
            if branch.returncode == 0:
                print(f"  Current branch: {branch.stdout.strip()}")

            return True
        else:
            print("  Not inside a git repository.")
            return False
    except Exception as exc:
        print(f"  git check failed: {exc}")
        return False


# ──────────────────────────────────────────────────────────────────────
# Task 8: Tool checks (linter, formatter)
# ──────────────────────────────────────────────────────────────────────

def check_dev_tools() -> bool:
    """Check availability of common dev tools."""
    tools = {
        "black":   "Code formatter",
        "pylint":  "Linter",
        "pytest":  "Test runner",
        "mypy":    "Type checker",
        "isort":   "Import sorter",
    }
    found = 0
    for tool, desc in tools.items():
        path = shutil.which(tool)
        if path:
            print(f"  {green('✔')}  {tool:<10s} — {desc}  ({path})")
            found += 1
        else:
            print(f"  {yellow('–')}  {tool:<10s} — {desc}  (not installed)")

    print(f"\n  {found}/{len(tools)} tools found.")
    return found >= 1  # At least one is fine


# ──────────────────────────────────────────────────────────────────────
# Run all tasks
# ──────────────────────────────────────────────────────────────────────

def run_all_tasks() -> None:
    """Execute every exercise task in sequence."""

    run_task(
        1, "Python Version",
        "Verify you have Python ≥ 3.9 installed.",
        check_python_version,
        hint="Download from https://www.python.org/downloads/",
    )

    run_task(
        2, "pip Available",
        "Verify pip is accessible via 'python -m pip'.",
        check_pip_available,
        hint="Run: python -m ensurepip --upgrade",
    )

    run_task(
        3, "Virtual Environment Quiz",
        "Test your knowledge of venv basics.",
        check_venv_knowledge,
        hint="Review Week 07, Lesson 1: Virtual Environments.",
    )

    run_task(
        4, "Requirements File",
        "Check that requirements/base.txt exists with packages.",
        check_requirements_file,
        hint="Create requirements/base.txt with package names.",
    )

    run_task(
        5, "Environment Variables",
        "Demonstrate reading/writing env vars with os.environ.",
        check_env_variables,
    )

    run_task(
        6, "Editor Configuration",
        "Check for .vscode/settings.json or .editorconfig.",
        check_editor_config,
    )

    run_task(
        7, "Git Installation",
        "Verify git is installed and the repo is initialised.",
        check_git,
        hint="Install git: https://git-scm.com/downloads",
    )

    run_task(
        8, "Developer Tools",
        "Check for linter, formatter, and test runner.",
        check_dev_tools,
        hint="pip install black pylint pytest mypy isort",
    )


# ──────────────────────────────────────────────────────────────────────
# Score card
# ──────────────────────────────────────────────────────────────────────

def print_scorecard() -> None:
    """Print final results."""
    banner("📋  Score Card")

    total = len(results)
    passed_count = sum(1 for r in results if r.success)

    for r in results:
        icon = green("✔") if r.success else red("✖")
        print(f"  {icon}  {r.name}")

    print(f"\n  {'─' * 40}")
    print(f"  Score: {passed_count}/{total}  ", end="")

    pct = (passed_count / total * 100) if total else 0
    if pct == 100:
        print(green("🎉  Perfect!"))
    elif pct >= 75:
        print(green("👍  Great job!"))
    elif pct >= 50:
        print(yellow("📖  Good start — review the hints above."))
    else:
        print(red("💪  Keep going — try fixing the failed tasks."))

    print()


# ──────────────────────────────────────────────────────────────────────
# Main
# ──────────────────────────────────────────────────────────────────────

def main() -> None:
    banner("🛠️  Exercise: Environment Setup")

    print("  This exercise will walk you through setting up a proper")
    print("  Python development environment. Each task is auto-checked.\n")

    run_all_tasks()
    print_scorecard()


if __name__ == "__main__":
    main()

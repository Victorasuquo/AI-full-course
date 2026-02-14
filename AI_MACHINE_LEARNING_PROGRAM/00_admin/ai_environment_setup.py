# ============================================================================
# AI ENVIRONMENT SETUP — LLM & Transformer Track
# ============================================================================
# File  : ai_environment_setup.py
# Module: 00_admin
# Desc  : Automated setup script for the AI / LLM track (Week 16+).
#         Verifies Python version, creates a virtual-env, installs
#         dependencies, checks GPU availability, and validates the install.
# Usage : python ai_environment_setup.py [--check-only] [--gpu]
# ============================================================================

"""
AI Environment Setup
====================

This script bootstraps everything needed for the AI / LLM track:

• Python ≥ 3.10
• Virtual-environment creation & activation guidance
• Package installation from requirements/ai.txt
• Optional GPU / CUDA verification
• Smoke-test: load a small HuggingFace pipeline

Run with --check-only to verify an existing environment without installing.
Run with --gpu to include GPU-specific checks (CUDA / MPS).
"""

from __future__ import annotations

import argparse
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path
from typing import List, Tuple

# ──────────────────────────────────────────────────────────────────────
# Constants
# ──────────────────────────────────────────────────────────────────────

MIN_PYTHON = (3, 10)
REPO_ROOT = Path(__file__).resolve().parent.parent          # AI_MACHINE_LEARNING_PROGRAM/
REQUIREMENTS_FILE = REPO_ROOT / "requirements" / "ai.txt"
VENV_DIR = REPO_ROOT / ".venv_ai"

CORE_PACKAGES = [
    "torch",
    "transformers",
    "tokenizers",
    "datasets",
    "accelerate",
    "sentencepiece",
    "protobuf",
]

OPTIONAL_GPU_PACKAGES = [
    "bitsandbytes",       # quantisation
    "peft",               # parameter-efficient fine-tuning
]

# ──────────────────────────────────────────────────────────────────────
# Utility helpers
# ──────────────────────────────────────────────────────────────────────

def _colour(text: str, code: int) -> str:
    """Wrap *text* in an ANSI colour escape (no-op if not a TTY)."""
    if not sys.stdout.isatty():
        return text
    return f"\033[{code}m{text}\033[0m"

green  = lambda t: _colour(t, 32)
yellow = lambda t: _colour(t, 33)
red    = lambda t: _colour(t, 31)
bold   = lambda t: _colour(t, 1)


def section(title: str) -> None:
    """Print a section header."""
    print(f"\n{'─' * 60}")
    print(f"  {bold(title)}")
    print(f"{'─' * 60}")


def ok(msg: str) -> None:
    print(f"  {green('✔')}  {msg}")


def warn(msg: str) -> None:
    print(f"  {yellow('⚠')}  {msg}")


def fail(msg: str) -> None:
    print(f"  {red('✖')}  {msg}")


# ──────────────────────────────────────────────────────────────────────
# Check: Python version
# ──────────────────────────────────────────────────────────────────────

def check_python_version() -> bool:
    """Return True if the running Python meets the minimum version."""
    section("Python Version")
    v = sys.version_info
    if (v.major, v.minor) >= MIN_PYTHON:
        ok(f"Python {v.major}.{v.minor}.{v.micro}  (≥ {MIN_PYTHON[0]}.{MIN_PYTHON[1]} required)")
        return True
    fail(f"Python {v.major}.{v.minor}.{v.micro} — need ≥ {MIN_PYTHON[0]}.{MIN_PYTHON[1]}")
    return False


# ──────────────────────────────────────────────────────────────────────
# Check: Virtual environment
# ──────────────────────────────────────────────────────────────────────

def check_virtualenv() -> bool:
    """Check whether we are inside a virtual-environment."""
    section("Virtual Environment")
    in_venv = sys.prefix != sys.base_prefix
    if in_venv:
        ok(f"Active venv detected: {sys.prefix}")
    else:
        warn("No active virtual-environment detected.")
        print(f"       Recommended: python -m venv {VENV_DIR}")
        if platform.system() == "Windows":
            print(f"       Activate   : {VENV_DIR}\\Scripts\\activate")
        else:
            print(f"       Activate   : source {VENV_DIR}/bin/activate")
    return in_venv


# ──────────────────────────────────────────────────────────────────────
# Create virtual-env (interactive)
# ──────────────────────────────────────────────────────────────────────

def create_virtualenv() -> bool:
    """Create the AI venv if it does not exist."""
    section("Create Virtual Environment")
    if VENV_DIR.exists():
        ok(f"Venv directory already exists: {VENV_DIR}")
        return True

    print(f"  Creating venv at {VENV_DIR} …")
    try:
        subprocess.check_call([sys.executable, "-m", "venv", str(VENV_DIR)])
        ok("Virtual environment created.")
        print(f"\n  👉  Activate it, then re-run this script:")
        if platform.system() == "Windows":
            print(f"       {VENV_DIR}\\Scripts\\activate")
        else:
            print(f"       source {VENV_DIR}/bin/activate")
        return True
    except subprocess.CalledProcessError as exc:
        fail(f"venv creation failed: {exc}")
        return False


# ──────────────────────────────────────────────────────────────────────
# Install packages
# ──────────────────────────────────────────────────────────────────────

def install_requirements() -> bool:
    """pip-install from ai.txt (or fall back to CORE_PACKAGES list)."""
    section("Install AI Packages")

    pip = [sys.executable, "-m", "pip", "install", "--upgrade"]

    if REQUIREMENTS_FILE.exists():
        print(f"  Installing from {REQUIREMENTS_FILE} …")
        cmd = pip + ["-r", str(REQUIREMENTS_FILE)]
    else:
        warn(f"{REQUIREMENTS_FILE} not found — installing core list.")
        cmd = pip + CORE_PACKAGES

    try:
        subprocess.check_call(cmd)
        ok("Packages installed successfully.")
        return True
    except subprocess.CalledProcessError as exc:
        fail(f"Installation failed: {exc}")
        return False


# ──────────────────────────────────────────────────────────────────────
# Verify imports
# ──────────────────────────────────────────────────────────────────────

def verify_imports() -> List[Tuple[str, bool]]:
    """Try importing each core package; return list of (name, success)."""
    section("Verify Core Imports")
    results: List[Tuple[str, bool]] = []
    for pkg in CORE_PACKAGES:
        try:
            __import__(pkg)
            ok(pkg)
            results.append((pkg, True))
        except ImportError:
            fail(f"{pkg}  — not installed")
            results.append((pkg, False))
    return results


# ──────────────────────────────────────────────────────────────────────
# GPU / CUDA checks
# ──────────────────────────────────────────────────────────────────────

def check_gpu() -> None:
    """Report GPU availability via PyTorch."""
    section("GPU / Accelerator Check")
    try:
        import torch  # noqa: E402

        if torch.cuda.is_available():
            name = torch.cuda.get_device_name(0)
            mem  = torch.cuda.get_device_properties(0).total_mem / (1024 ** 3)
            ok(f"CUDA GPU detected: {name}  ({mem:.1f} GB)")
        elif hasattr(torch.backends, "mps") and torch.backends.mps.is_available():
            ok("Apple MPS (Metal Performance Shaders) backend available.")
        else:
            warn("No GPU detected — CPU-only mode.")
            print("       Models will still work, but training will be slower.")
    except ImportError:
        fail("PyTorch not installed — cannot check GPU.")


# ──────────────────────────────────────────────────────────────────────
# Smoke test: HuggingFace pipeline
# ──────────────────────────────────────────────────────────────────────

def smoke_test_transformers() -> bool:
    """Run a tiny HuggingFace sentiment pipeline as a sanity check."""
    section("Smoke Test — HuggingFace Pipeline")
    try:
        from transformers import pipeline  # noqa: E402

        print("  Loading distilbert-base-uncased-finetuned-sst-2-english …")
        classifier = pipeline(
            "sentiment-analysis",
            model="distilbert-base-uncased-finetuned-sst-2-english",
        )
        result = classifier("I love learning AI!")[0]
        ok(f"Result: {result['label']} ({result['score']:.4f})")
        return True
    except Exception as exc:
        fail(f"Smoke test failed: {exc}")
        return False


# ──────────────────────────────────────────────────────────────────────
# System information summary
# ──────────────────────────────────────────────────────────────────────

def system_info() -> None:
    """Print useful system details."""
    section("System Information")
    info = {
        "Platform":    platform.platform(),
        "Python":      sys.version.split()[0],
        "Executable":  sys.executable,
        "Architecture": platform.machine(),
        "pip":         shutil.which("pip") or "not found",
        "git":         shutil.which("git") or "not found",
    }
    for k, v in info.items():
        print(f"  {k:<14s}: {v}")


# ──────────────────────────────────────────────────────────────────────
# Recommended VS Code extensions for AI work
# ──────────────────────────────────────────────────────────────────────

def print_recommended_extensions() -> None:
    """List VS Code extensions useful for AI / LLM development."""
    section("Recommended VS Code Extensions")
    extensions = [
        ("ms-python.python",                "Python"),
        ("ms-toolsai.jupyter",              "Jupyter Notebooks"),
        ("ms-python.pylint",                "Pylint linting"),
        ("ms-python.black-formatter",       "Black formatter"),
        ("GitHub.copilot",                  "GitHub Copilot"),
        ("ms-toolsai.vscode-ai",            "Azure AI (optional)"),
    ]
    for ext_id, desc in extensions:
        print(f"  • {ext_id:<40s} — {desc}")


# ──────────────────────────────────────────────────────────────────────
# CLI entry-point
# ──────────────────────────────────────────────────────────────────────

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Set up the AI / LLM track environment.",
    )
    parser.add_argument(
        "--check-only",
        action="store_true",
        help="Verify existing setup without installing anything.",
    )
    parser.add_argument(
        "--gpu",
        action="store_true",
        help="Include GPU / CUDA checks.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    print(bold("\n  🤖  AI / LLM Track — Environment Setup\n"))

    system_info()
    py_ok = check_python_version()
    if not py_ok:
        print(red("\n  ❌  Python version too old. Please upgrade.\n"))
        sys.exit(1)

    check_virtualenv()

    if not args.check_only:
        create_virtualenv()
        install_requirements()

    results = verify_imports()
    all_ok = all(ok for _, ok in results)

    if args.gpu:
        check_gpu()

    if not args.check_only:
        # Only run smoke test if all imports succeeded
        if all_ok:
            smoke_test_transformers()
        else:
            warn("Skipping smoke test — some imports failed.")

    print_recommended_extensions()

    # ── Final verdict ─────────────────────────────────────────────────
    section("Summary")
    if all_ok:
        print(green("  ✅  AI environment is ready!\n"))
    else:
        failed = [name for name, success in results if not success]
        print(red(f"  ❌  Missing packages: {', '.join(failed)}"))
        print("       Run:  pip install " + " ".join(failed) + "\n")


if __name__ == "__main__":
    main()

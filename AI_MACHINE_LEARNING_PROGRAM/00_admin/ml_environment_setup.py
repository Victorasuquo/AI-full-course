# ============================================================================
# ML ENVIRONMENT SETUP — Machine Learning Track
# ============================================================================
# File  : ml_environment_setup.py
# Module: 00_admin
# Desc  : Automated setup script for the Machine Learning track (Weeks 11-12).
#         Verifies Python, creates a venv, installs scikit-learn & friends,
#         validates the install, and runs a quick smoke test.
# Usage : python ml_environment_setup.py [--check-only]
# ============================================================================

"""
Machine Learning Environment Setup
====================================

This script bootstraps everything needed for the ML track:

• Python ≥ 3.9
• Virtual-environment creation & activation guidance
• Package installation from requirements/ml.txt
• Import verification for all ML packages
• Smoke-test: fit a tiny scikit-learn model
"""

from __future__ import annotations

import argparse
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Tuple

# ──────────────────────────────────────────────────────────────────────
# Constants
# ──────────────────────────────────────────────────────────────────────

MIN_PYTHON = (3, 9)
REPO_ROOT = Path(__file__).resolve().parent.parent
REQUIREMENTS_FILE = REPO_ROOT / "requirements" / "ml.txt"
VENV_DIR = REPO_ROOT / ".venv_ml"

CORE_PACKAGES: Dict[str, str] = {
    "numpy":       "NumPy — numerical arrays",
    "pandas":      "Pandas — data manipulation",
    "matplotlib":  "Matplotlib — plotting",
    "seaborn":     "Seaborn — statistical visualisation",
    "sklearn":     "Scikit-Learn — ML algorithms",
    "scipy":       "SciPy — scientific computing",
    "joblib":      "Joblib — model persistence",
}

OPTIONAL_PACKAGES: Dict[str, str] = {
    "xgboost":     "XGBoost — gradient boosting",
    "lightgbm":    "LightGBM — gradient boosting",
    "shap":        "SHAP — model explainability",
    "mlflow":      "MLflow — experiment tracking",
}

# ──────────────────────────────────────────────────────────────────────
# Utility helpers
# ──────────────────────────────────────────────────────────────────────

def _colour(text: str, code: int) -> str:
    if not sys.stdout.isatty():
        return text
    return f"\033[{code}m{text}\033[0m"

green  = lambda t: _colour(t, 32)
yellow = lambda t: _colour(t, 33)
red    = lambda t: _colour(t, 31)
bold   = lambda t: _colour(t, 1)


def section(title: str) -> None:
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
# Create virtual-env
# ──────────────────────────────────────────────────────────────────────

def create_virtualenv() -> bool:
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
    section("Install ML Packages")

    pip = [sys.executable, "-m", "pip", "install", "--upgrade"]

    # Always upgrade pip first
    try:
        subprocess.check_call(pip + ["pip", "setuptools", "wheel"])
    except subprocess.CalledProcessError:
        warn("Could not upgrade pip/setuptools — continuing anyway.")

    if REQUIREMENTS_FILE.exists():
        print(f"  Installing from {REQUIREMENTS_FILE} …")
        cmd = pip + ["-r", str(REQUIREMENTS_FILE)]
    else:
        warn(f"{REQUIREMENTS_FILE} not found — installing core list.")
        # Map import names back to pip names
        pip_names = [
            "numpy", "pandas", "matplotlib", "seaborn",
            "scikit-learn", "scipy", "joblib",
        ]
        cmd = pip + pip_names

    try:
        subprocess.check_call(cmd)
        ok("Core packages installed successfully.")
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
    for pkg, description in CORE_PACKAGES.items():
        try:
            __import__(pkg)
            ok(f"{pkg:<14s} — {description}")
            results.append((pkg, True))
        except ImportError:
            fail(f"{pkg:<14s} — {description}  (NOT INSTALLED)")
            results.append((pkg, False))
    return results


def verify_optional_imports() -> None:
    """Check optional packages (informational only)."""
    section("Optional Packages")
    for pkg, description in OPTIONAL_PACKAGES.items():
        try:
            __import__(pkg)
            ok(f"{pkg:<14s} — {description}")
        except ImportError:
            warn(f"{pkg:<14s} — {description}  (not installed, optional)")


# ──────────────────────────────────────────────────────────────────────
# Smoke test: scikit-learn
# ──────────────────────────────────────────────────────────────────────

def smoke_test_sklearn() -> bool:
    """Train a tiny model to confirm scikit-learn works end-to-end."""
    section("Smoke Test — Scikit-Learn")
    try:
        from sklearn.datasets import load_iris
        from sklearn.model_selection import train_test_split
        from sklearn.ensemble import RandomForestClassifier
        from sklearn.metrics import accuracy_score

        print("  Loading Iris dataset …")
        X, y = load_iris(return_X_y=True)
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.3, random_state=42,
        )

        clf = RandomForestClassifier(n_estimators=10, random_state=42)
        clf.fit(X_train, y_train)
        preds = clf.predict(X_test)
        acc = accuracy_score(y_test, preds)

        ok(f"RandomForest on Iris — accuracy: {acc:.2%}")
        return True
    except Exception as exc:
        fail(f"Smoke test failed: {exc}")
        return False


# ──────────────────────────────────────────────────────────────────────
# Smoke test: Pandas + Matplotlib
# ──────────────────────────────────────────────────────────────────────

def smoke_test_pandas_matplotlib() -> bool:
    """Quick check that Pandas and Matplotlib are functional."""
    section("Smoke Test — Pandas & Matplotlib")
    try:
        import pandas as pd
        import matplotlib
        matplotlib.use("Agg")          # non-interactive backend
        import matplotlib.pyplot as plt

        df = pd.DataFrame({
            "x": range(10),
            "y": [i ** 2 for i in range(10)],
        })
        ok(f"Pandas DataFrame created: {df.shape}")

        fig, ax = plt.subplots()
        ax.plot(df["x"], df["y"])
        plt.close(fig)
        ok("Matplotlib plot rendered (Agg backend).")
        return True
    except Exception as exc:
        fail(f"Smoke test failed: {exc}")
        return False


# ──────────────────────────────────────────────────────────────────────
# Dataset check
# ──────────────────────────────────────────────────────────────────────

def check_datasets() -> None:
    """Verify bundled CSV datasets exist."""
    section("Bundled Datasets")
    datasets_dir = REPO_ROOT / "datasets"
    expected = ["iris.csv", "sales_data.csv", "titanic.csv"]
    for name in expected:
        path = datasets_dir / name
        if path.exists():
            size_kb = path.stat().st_size / 1024
            ok(f"{name:<20s} ({size_kb:.1f} KB)")
        else:
            warn(f"{name:<20s} — not found at {path}")


# ──────────────────────────────────────────────────────────────────────
# System information summary
# ──────────────────────────────────────────────────────────────────────

def system_info() -> None:
    section("System Information")
    info = {
        "Platform":     platform.platform(),
        "Python":       sys.version.split()[0],
        "Executable":   sys.executable,
        "Architecture": platform.machine(),
        "pip":          shutil.which("pip") or "not found",
        "git":          shutil.which("git") or "not found",
    }
    for k, v in info.items():
        print(f"  {k:<14s}: {v}")


# ──────────────────────────────────────────────────────────────────────
# Recommended VS Code extensions
# ──────────────────────────────────────────────────────────────────────

def print_recommended_extensions() -> None:
    section("Recommended VS Code Extensions")
    extensions = [
        ("ms-python.python",                "Python"),
        ("ms-toolsai.jupyter",              "Jupyter Notebooks"),
        ("ms-python.pylint",                "Pylint linting"),
        ("ms-python.black-formatter",       "Black formatter"),
        ("RandomFractalsInc.vscode-data-table", "Data Table viewer"),
    ]
    for ext_id, desc in extensions:
        print(f"  • {ext_id:<45s} — {desc}")


# ──────────────────────────────────────────────────────────────────────
# CLI entry-point
# ──────────────────────────────────────────────────────────────────────

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Set up the Machine Learning track environment.",
    )
    parser.add_argument(
        "--check-only",
        action="store_true",
        help="Verify existing setup without installing anything.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    print(bold("\n  📈  Machine Learning Track — Environment Setup\n"))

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
    all_ok = all(success for _, success in results)

    verify_optional_imports()
    check_datasets()

    if not args.check_only and all_ok:
        smoke_test_sklearn()
        smoke_test_pandas_matplotlib()

    print_recommended_extensions()

    # ── Final verdict ─────────────────────────────────────────────────
    section("Summary")
    if all_ok:
        print(green("  ✅  ML environment is ready!\n"))
    else:
        failed = [name for name, success in results if not success]
        print(red(f"  ❌  Missing packages: {', '.join(failed)}"))
        print("       Run:  pip install " + " ".join(failed) + "\n")


if __name__ == "__main__":
    main()

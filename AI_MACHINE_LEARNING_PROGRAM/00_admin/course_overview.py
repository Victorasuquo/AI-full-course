# ============================================================================
# COURSE OVERVIEW — AI & Machine Learning Full Program
# ============================================================================
# File  : course_overview.py
# Module: 00_admin
# Desc  : Programmatic overview of the entire AI/ML curriculum.
#         Run this script to print the course map, week-by-week, or use
#         the helper functions to query tracks, weeks, and topics.
# ============================================================================

"""
AI & Machine Learning Full Program — Course Overview
=====================================================

This programme is structured into **four progressive tracks** plus
supporting modules (datasets, exercises, final-year projects).

Track Map
---------
1. Python Track              (Weeks 01–10)  — Python fundamentals to integration
2. Machine Learning Track    (Weeks 11–12)  — Scikit-learn, classification, clustering
3. AI / LLM Track            (Week  16)     — Transformers & HuggingFace
4. AI Agents Track           (Week  20)     — LangChain agents
5. Industry Tracks           (Weeks 23–24)  — FinTech ML, Disaster Response AI

Supporting Modules
------------------
• 00_admin        — This module. Setup guides, resources, README.
• datasets/       — Pre-loaded CSV datasets (iris, sales_data, titanic).
• exercises/      — Cross-track practice problems.
• solutions/      — Reference solutions.
• models/         — Saved / serialised model artefacts.
• requirements/   — pip requirement files per track.
• fyp_final_year_projects/ — Eight capstone project templates.
"""

from __future__ import annotations
from dataclasses import dataclass, field
from typing import Dict, List, Optional

# ──────────────────────────────────────────────────────────────────────
# Data Model
# ──────────────────────────────────────────────────────────────────────

@dataclass
class Week:
    """A single curriculum week."""
    number: int
    title: str
    topics: List[str] = field(default_factory=list)
    lessons: int = 5
    exercises: int = 5
    has_project: bool = True

    def summary(self) -> str:
        topic_str = ", ".join(self.topics) if self.topics else "TBD"
        return (
            f"  Week {self.number:02d}: {self.title}\n"
            f"           Topics   : {topic_str}\n"
            f"           Lessons  : {self.lessons}  |  "
            f"Exercises: {self.exercises}  |  "
            f"Project  : {'Yes' if self.has_project else 'No'}"
        )


@dataclass
class Track:
    """A curriculum track containing one or more weeks."""
    name: str
    directory: str
    weeks: List[Week] = field(default_factory=list)

    def summary(self) -> str:
        header = f"\n{'=' * 64}\n  {self.name}  ({self.directory}/)\n{'=' * 64}"
        body = "\n\n".join(w.summary() for w in self.weeks)
        return f"{header}\n\n{body}"


@dataclass
class Program:
    """The entire AI/ML curriculum."""
    title: str = "AI & Machine Learning Full Program"
    tracks: List[Track] = field(default_factory=list)
    support_modules: Dict[str, str] = field(default_factory=dict)

    def summary(self) -> str:
        banner = (
            "\n" + "╔" + "═" * 62 + "╗\n"
            f"║{'':^62}║\n"
            f"║{self.title:^62}║\n"
            f"║{'':^62}║\n"
            "╚" + "═" * 62 + "╝"
        )
        tracks_text = "\n".join(t.summary() for t in self.tracks)

        support_header = (
            f"\n{'=' * 64}\n  Supporting Modules\n{'=' * 64}\n"
        )
        support_body = "\n".join(
            f"  {k:<30s} — {v}" for k, v in self.support_modules.items()
        )

        return f"{banner}\n{tracks_text}\n{support_header}\n{support_body}\n"


# ──────────────────────────────────────────────────────────────────────
# Build the curriculum
# ──────────────────────────────────────────────────────────────────────

def build_curriculum() -> Program:
    """Construct and return the full curriculum Program object."""

    # ── Python Track (Weeks 1-10) ─────────────────────────────────────
    python_track = Track(
        name="Python Track",
        directory="PYTHON_TRACK",
        weeks=[
            Week(1, "Basics & Intro", [
                "print, variables, input", "type conversion", "operators",
                "string formatting", "comments & style",
            ]),
            Week(2, "Data Types & Collections", [
                "lists", "tuples & sets", "dictionaries",
                "string methods", "nested structures",
            ]),
            Week(3, "Control Flow & Functions", [
                "if/elif/else", "for & while loops", "functions & scope",
                "list comprehensions", "lambda & higher-order functions",
            ]),
            Week(4, "Core Python — Advanced", [
                "decorators", "generators & iterators", "context managers",
                "regular expressions", "collections module",
            ]),
            Week(5, "Object-Oriented Programming", [
                "classes & objects", "inheritance & polymorphism",
                "magic methods", "composition vs inheritance",
                "design patterns intro",
            ]),
            Week(6, "Files, Errors & Modules", [
                "reading & writing files", "CSV & JSON", "exception handling",
                "custom exceptions", "modules & packages",
            ]),
            Week(7, "Venv, Packages & Testing", [
                "virtual environments", "pip & requirements",
                "unittest basics", "pytest", "mocking & fixtures",
            ]),
            Week(8, "CLI & Mini Applications", [
                "argparse", "interactive CLI menus", "file organiser app",
                "quiz app", "mini calculator app",
            ]),
            Week(9, "Data Science Foundations", [
                "NumPy basics", "Pandas intro", "data cleaning",
                "exploratory data analysis", "Matplotlib visualisation",
            ]),
            Week(10, "SQL, APIs & Integration", [
                "SQLite basics", "HTTP APIs (requests)", "asyncio intro",
                "simple ORM layer", "integration & final refactor",
            ]),
        ],
    )

    # ── Machine Learning Track (Weeks 11-12) ──────────────────────────
    ml_track = Track(
        name="Machine Learning Track",
        directory="11_machine_learning_track",
        weeks=[
            Week(11, "Scikit-Learn Basics", [
                "sklearn API overview", "preprocessing & pipelines",
                "train/test split", "linear regression",
                "model evaluation metrics",
            ]),
            Week(12, "Classification & Clustering", [
                "logistic regression", "decision trees & random forests",
                "k-nearest neighbours", "K-Means clustering",
                "confusion matrix & ROC curves",
            ]),
        ],
    )

    # ── AI / LLM Track (Week 16) ─────────────────────────────────────
    ai_llm_track = Track(
        name="AI / LLM Track",
        directory="16_ai_llm_track",
        weeks=[
            Week(16, "Transformers & HuggingFace", [
                "tokenisation", "transformer architecture overview",
                "HuggingFace pipelines", "fine-tuning basics",
                "prompt engineering",
            ]),
        ],
    )

    # ── AI Agents Track (Week 20) ────────────────────────────────────
    agents_track = Track(
        name="AI Agents Track",
        directory="20_ai_agents_track",
        weeks=[
            Week(20, "LangChain Agents", [
                "LangChain fundamentals", "chains & prompts",
                "tool-using agents", "memory & retrieval",
                "agent orchestration",
            ]),
        ],
    )

    # ── Industry Tracks (Weeks 23-24) ────────────────────────────────
    industry_track = Track(
        name="Industry Tracks",
        directory="23_industry_tracks",
        weeks=[
            Week(23, "FinTech ML", [
                "fraud detection", "credit scoring",
                "time-series forecasting", "risk modelling",
                "regulatory considerations",
            ]),
            Week(24, "Disaster Response AI", [
                "satellite image classification", "NLP for crisis text",
                "resource allocation optimisation",
                "real-time data pipelines", "ethical AI in emergencies",
            ]),
        ],
    )

    # ── Supporting Modules ────────────────────────────────────────────
    support = {
        "00_admin/":               "Setup guides, resources, course overview",
        "datasets/":               "iris.csv, sales_data.csv, titanic.csv",
        "exercises/":              "Cross-track practice problems",
        "solutions/":              "Reference solutions",
        "models/":                 "Saved / serialised model artefacts",
        "requirements/":           "base.txt, ml.txt, ai.txt, agents.txt",
        "fyp_final_year_projects/": (
            "8 capstone projects — air quality monitor, cybersecurity "
            "pipeline, e-commerce agent, fintech KYC, flood prediction, "
            "healthcare scheduler, real estate predictor, tourism concierge"
        ),
    }

    return Program(
        tracks=[python_track, ml_track, ai_llm_track, agents_track, industry_track],
        support_modules=support,
    )


# ──────────────────────────────────────────────────────────────────────
# Helper / query utilities
# ──────────────────────────────────────────────────────────────────────

def get_track(program: Program, name: str) -> Optional[Track]:
    """Return a track by (case-insensitive) name, or None."""
    for t in program.tracks:
        if name.lower() in t.name.lower():
            return t
    return None


def get_week(program: Program, week_num: int) -> Optional[Week]:
    """Return a Week by its number across all tracks."""
    for t in program.tracks:
        for w in t.weeks:
            if w.number == week_num:
                return w
    return None


def total_lessons(program: Program) -> int:
    """Count total lessons across the entire programme."""
    return sum(w.lessons for t in program.tracks for w in t.weeks)


def total_exercises(program: Program) -> int:
    """Count total exercises across the entire programme."""
    return sum(w.exercises for t in program.tracks for w in t.weeks)


def total_weeks(program: Program) -> int:
    """Count total curriculum weeks."""
    return sum(len(t.weeks) for t in program.tracks)


# ──────────────────────────────────────────────────────────────────────
# Main — run to print full course map
# ──────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    curriculum = build_curriculum()
    print(curriculum.summary())

    print(f"\n  📊  Totals")
    print(f"  {'─' * 40}")
    print(f"  Tracks   : {len(curriculum.tracks)}")
    print(f"  Weeks    : {total_weeks(curriculum)}")
    print(f"  Lessons  : {total_lessons(curriculum)}")
    print(f"  Exercises: {total_exercises(curriculum)}")
    print(f"  Capstone Projects: 8 (fyp_final_year_projects/)")
    print()

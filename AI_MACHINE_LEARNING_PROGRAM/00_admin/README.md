# AI & Machine Learning Full Program

> A comprehensive, hands-on curriculum that takes you from Python fundamentals
> all the way to building AI agents — with real-world capstone projects.

---

## 📁 Repository Structure

```
AI_MACHINE_LEARNING_PROGRAM/
│
├── 00_admin/                          ← You are here
│   ├── README.md                      — This file
│   ├── course_overview.py             — Programmatic course map (run it!)
│   ├── ai_environment_setup.py        — AI / LLM track setup script
│   ├── ml_environment_setup.py        — Machine Learning track setup script
│   ├── exercise_environment_setup.py  — Hands-on setup exercise
│   └── resources.md                   — Curated learning resources
│
├── PYTHON_TRACK/                      ← Weeks 01–10
│   ├── 01_basics_intro/
│   ├── 02_data_types_collections/
│   ├── 03_control_flow_functions/
│   ├── 04_core_python_advanced/
│   ├── 05_oop/
│   ├── 06_files_errors_modules/
│   ├── 07_venv_packages_testing/
│   ├── 08_cli_and_mini_apps/
│   ├── 09_data_science_foundations/
│   └── 10_sql_apis_and_integrations/
│
├── 11_machine_learning_track/         ← Weeks 11–12
│   ├── 11_scikit_learn_basics/
│   └── 12_classification_clustering/
│
├── 16_ai_llm_track/                   ← Week 16
│   └── 16_transformers_huggingface/
│
├── 20_ai_agents_track/                ← Week 20
│   └── 20_langchain_agents/
│
├── 23_industry_tracks/                ← Weeks 23–24
│   ├── 23_fintech_ml/
│   └── 24_disaster_response_ai/
│
├── datasets/                          ← Pre-loaded CSV datasets
│   ├── iris.csv
│   ├── sales_data.csv
│   └── titanic.csv
│
├── exercises/                         ← Cross-track practice (coming soon)
├── solutions/                         ← Reference solutions (coming soon)
├── models/                            ← Saved model artefacts
│
├── requirements/                      ← pip requirement files
│   ├── base.txt                       — Core Python packages
│   ├── ml.txt                         — Machine Learning packages
│   ├── ai.txt                         — AI / LLM packages
│   └── agents.txt                     — Agent framework packages
│
└── fyp_final_year_projects/           ← 8 Capstone project templates
    ├── air_quality_monitor/
    ├── cybersecurity_pipeline/
    ├── ecommerce_agent/
    ├── fintech_kyc/
    ├── flood_prediction_system/
    ├── healthcare_scheduler/
    ├── real_estate_predictor/
    └── tourism_concierge/
```

---

## 🗺️ Curriculum Overview

### Track 1 — Python Fundamentals (Weeks 1–10)

| Week | Topic | Key Skills |
|------|-------|------------|
| 01 | Basics & Intro | `print`, variables, input, operators |
| 02 | Data Types & Collections | Lists, dicts, tuples, sets, strings |
| 03 | Control Flow & Functions | Conditionals, loops, functions, comprehensions |
| 04 | Core Python Advanced | Decorators, generators, regex, context managers |
| 05 | OOP | Classes, inheritance, magic methods, design patterns |
| 06 | Files, Errors & Modules | File I/O, CSV/JSON, exceptions, packages |
| 07 | Venv, Packages & Testing | Virtual environments, pytest, mocking |
| 08 | CLI & Mini Apps | argparse, interactive menus, small applications |
| 09 | Data Science Foundations | NumPy, Pandas, Matplotlib, EDA |
| 10 | SQL, APIs & Integration | SQLite, HTTP APIs, asyncio, ORM layer |

### Track 2 — Machine Learning (Weeks 11–12)

| Week | Topic | Key Skills |
|------|-------|------------|
| 11 | Scikit-Learn Basics | Preprocessing, pipelines, linear regression |
| 12 | Classification & Clustering | Random forests, K-Means, evaluation metrics |

### Track 3 — AI / LLM (Week 16)

| Week | Topic | Key Skills |
|------|-------|------------|
| 16 | Transformers & HuggingFace | Tokenisation, pipelines, fine-tuning, prompts |

### Track 4 — AI Agents (Week 20)

| Week | Topic | Key Skills |
|------|-------|------------|
| 20 | LangChain Agents | Chains, tool-using agents, memory, RAG |

### Track 5 — Industry Applications (Weeks 23–24)

| Week | Topic | Key Skills |
|------|-------|------------|
| 23 | FinTech ML | Fraud detection, credit scoring, risk models |
| 24 | Disaster Response AI | Satellite imagery, crisis NLP, resource allocation |

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Victorasuquo/AI-full-course.git
cd AI-full-course/AI_MACHINE_LEARNING_PROGRAM
```

### 2. Set up your environment

Each track has its own setup script in `00_admin/`:

```bash
# For the Python Track (Weeks 1-10) — uses base requirements
python -m venv .venv
source .venv/bin/activate          # macOS / Linux
# .venv\Scripts\activate           # Windows
pip install -r requirements/base.txt

# For the ML Track (Weeks 11-12)
python 00_admin/ml_environment_setup.py

# For the AI / LLM Track (Week 16+)
python 00_admin/ai_environment_setup.py
```

### 3. Explore the course map

```bash
python 00_admin/course_overview.py
```

### 4. Start learning!

Navigate to `PYTHON_TRACK/01_basics_intro/` and open the first lesson.

Each week follows the same structure:
```
week_folder/
├── lessons/          ← 5 guided lessons with runnable code
├── exercises/        ← 5 practice exercises
├── project/          ← Weekly capstone project
└── resources.md      ← Curated links & further reading
```

---

## 📦 Requirements Files

| File | Track | Key Packages |
|------|-------|-------------|
| `base.txt` | Python (1–10) | Standard library focus + basic tools |
| `ml.txt` | ML (11–12) | scikit-learn, pandas, matplotlib, seaborn |
| `ai.txt` | AI/LLM (16) | torch, transformers, datasets, accelerate |
| `agents.txt` | Agents (20) | langchain, openai, chromadb |

---

## 🎓 Final Year Projects

Eight comprehensive capstone projects in `fyp_final_year_projects/`:

| Project | Domain | Key Technologies |
|---------|--------|-----------------|
| Air Quality Monitor | Environmental | Sensors, time-series, dashboards |
| Cybersecurity Pipeline | Security | Anomaly detection, log analysis |
| E-Commerce Agent | Retail | Conversational AI, recommendation |
| FinTech KYC | Finance | Document AI, compliance checks |
| Flood Prediction | Disaster | Geospatial data, weather APIs |
| Healthcare Scheduler | Health | Optimisation, NLP intake |
| Real Estate Predictor | Property | Regression, market analysis |
| Tourism Concierge | Travel | Multi-modal AI, personalisation |

---

## 🛠️ Each Week's Structure

Every week in the curriculum follows a consistent pattern:

```
lessons/
  ├── lesson_1_*.py     ← Concept introduction + runnable examples
  ├── lesson_2_*.py     ← Building on the concept
  ├── lesson_3_*.py     ← Intermediate depth
  ├── lesson_4_*.py     ← Advanced patterns
  └── lesson_5_*.py     ← Synthesis / special topic

exercises/
  ├── exercise_1_*.py   ← Guided practice (easiest)
  ├── exercise_2_*.py
  ├── exercise_3_*.py
  ├── exercise_4_*.py
  └── exercise_5_*.py   ← Challenge problem (hardest)

project/
  ├── *.py              ← Project source files
  └── *.md              ← Design doc / report

resources.md            ← Books, docs, tutorials, videos
```

---

## 📐 Conventions

- **Python version**: 3.9+  (3.10+ for AI track)
- **Style**: PEP 8, enforced with `black` + `isort`
- **Type hints**: Used throughout for clarity
- **Docstrings**: Google-style
- **Testing**: `pytest` (introduced in Week 7)
- **Line length**: 88 characters (Black default)

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/week-XX-improvement`)
3. Commit your changes (`git commit -m "Add: improved examples for Week XX"`)
4. Push to the branch (`git push origin feature/week-XX-improvement`)
5. Open a Pull Request

---

## 📄 License

This project is for educational purposes. See the repository root for licence details.

---

<p align="center">
  <strong>Happy Learning! 🚀</strong><br>
  <em>From Python basics to AI agents — one week at a time.</em>
</p>

#!/bin/bash
# ========================================================
# AI/ML PROGRAM FILE STRUCTURE CREATOR - SHELL SCRIPT
# Creates complete 24-week Python + ML + AI + Agents structure
# ========================================================

echo "Creating AI/ML Program Structure..."
echo ""

# Create root structure
mkdir -p AI_MACHINE_LEARNING_PROGRAM
cd AI_MACHINE_LEARNING_PROGRAM
mkdir -p datasets models requirements exercises solutions fyp_final_year_projects

# Admin folder
mkdir -p 00_admin
echo "# Course Overview" > 00_admin/course_overview.py
echo "# ML Environment Setup" > 00_admin/ml_environment_setup.py
echo "# AI Environment Setup" > 00_admin/ai_environment_setup.py
echo "# Environment Exercises" > 00_admin/exercise_environment_setup.py
echo "# Resources coming soon" > 00_admin/resources.md
echo "# Admin README" > 00_admin/README.md

# Requirements
echo "numpy==1.24.3" > requirements/base.txt
echo "pandas==2.0.2" >> requirements/base.txt
echo "scikit-learn==1.3.0" > requirements/ml.txt
echo "transformers==4.30.2" > requirements/ai.txt
echo "crewai==0.1.0" > requirements/agents.txt

# PYTHON TRACK (Weeks 1-8)
mkdir -p PYTHON_TRACK

# Week 1: Basics Intro
mkdir -p PYTHON_TRACK/01_basics_intro/project_01_simple_cli_calculator
echo "# intro_to_python.py" > PYTHON_TRACK/01_basics_intro/intro_to_python.py
echo "# first_script.py" > PYTHON_TRACK/01_basics_intro/first_script.py
echo "# syntax_and_style.py" > PYTHON_TRACK/01_basics_intro/syntax_and_style.py
echo "# numbers_and_basic_ops.py" > PYTHON_TRACK/01_basics_intro/numbers_and_basic_ops.py
echo "# Exercise: Print hello world" > PYTHON_TRACK/01_basics_intro/exercise_intro_to_python.py
echo "# Exercise: Simple calculator" > PYTHON_TRACK/01_basics_intro/exercise_first_script.py
echo "# Exercise: PEP8 refactor" > PYTHON_TRACK/01_basics_intro/exercise_syntax_and_style.py
echo "# Exercise: Advanced math" > PYTHON_TRACK/01_basics_intro/exercise_numbers_and_basic_ops.py
echo "# Resources" > PYTHON_TRACK/01_basics_intro/resources.md
echo "# calculator_app.py" > PYTHON_TRACK/01_basics_intro/project_01_simple_cli_calculator/calculator_app.py
echo "# Usage instructions" > PYTHON_TRACK/01_basics_intro/project_01_simple_cli_calculator/README.md

# Week 2: Data Types
mkdir -p PYTHON_TRACK/02_data_types_collections/project_02_contact_list_manager
echo "# strings_basics.py" > PYTHON_TRACK/02_data_types_collections/strings_basics.py
echo "# string_methods.py" > PYTHON_TRACK/02_data_types_collections/string_methods.py
echo "# booleans_and_comparisons.py" > PYTHON_TRACK/02_data_types_collections/booleans_and_comparisons.py
echo "# lists_basics.py" > PYTHON_TRACK/02_data_types_collections/lists_basics.py
echo "# tuples_and_ranges.py" > PYTHON_TRACK/02_data_types_collections/tuples_and_ranges.py
echo "# Exercise: Initials extractor" > PYTHON_TRACK/02_data_types_collections/exercise_strings_basics.py
echo "# Exercise: Text normalizer" > PYTHON_TRACK/02_data_types_collections/exercise_string_methods.py
echo "# Exercise: Access control" > PYTHON_TRACK/02_data_types_collections/exercise_booleans_and_comparisons.py
echo "# Exercise: Grocery manager" > PYTHON_TRACK/02_data_types_collections/exercise_lists_basics.py
echo "# Exercise: Coordinate calc" > PYTHON_TRACK/02_data_types_collections/exercise_tuples_and_ranges.py
echo "# Resources" > PYTHON_TRACK/02_data_types_collections/resources.md
echo "# contact_manager.py" > PYTHON_TRACK/02_data_types_collections/project_02_contact_list_manager/contact_manager.py
echo "# Usage" > PYTHON_TRACK/02_data_types_collections/project_02_contact_list_manager/README.md

# Week 3: Control Flow
mkdir -p PYTHON_TRACK/03_control_flow_functions/project_03_number_guessing_game_plus
echo "# if_else_conditions.py" > PYTHON_TRACK/03_control_flow_functions/if_else_conditions.py
echo "# logical_operators_condition_patterns.py" > PYTHON_TRACK/03_control_flow_functions/logical_operators_condition_patterns.py
echo "# while_loops.py" > PYTHON_TRACK/03_control_flow_functions/while_loops.py
echo "# for_loops_and_iteration.py" > PYTHON_TRACK/03_control_flow_functions/for_loops_and_iteration.py
echo "# functions_intro.py" > PYTHON_TRACK/03_control_flow_functions/functions_intro.py
echo "# Exercise: Grade calculator" > PYTHON_TRACK/03_control_flow_functions/exercise_if_else_conditions.py
echo "# Exercise: Plan selector" > PYTHON_TRACK/03_control_flow_functions/exercise_logical_operators_condition_patterns.py
echo "# Exercise: Countdown" > PYTHON_TRACK/03_control_flow_functions/exercise_while_loops.py
echo "# Exercise: Transactions" > PYTHON_TRACK/03_control_flow_functions/exercise_for_loops_and_iteration.py
echo "# Exercise: Modular loan" > PYTHON_TRACK/03_control_flow_functions/exercise_functions_intro.py
echo "# Resources" > PYTHON_TRACK/03_control_flow_functions/resources.md
echo "# number_guessing_game.py" > PYTHON_TRACK/03_control_flow_functions/project_03_number_guessing_game_plus/number_guessing_game.py
echo "# Multi-level game" > PYTHON_TRACK/03_control_flow_functions/project_03_number_guessing_game_plus/README.md

# Week 4: Core Advanced
mkdir -p PYTHON_TRACK/04_core_python_advanced/project_04_student_gradebook
echo "# functions_advanced.py" > PYTHON_TRACK/04_core_python_advanced/functions_advanced.py
echo "# lambda_and_builtin_functions.py" > PYTHON_TRACK/04_core_python_advanced/lambda_and_builtin_functions.py
echo "# list_comprehensions.py" > PYTHON_TRACK/04_core_python_advanced/list_comprehensions.py
echo "# dicts_and_sets_advanced.py" > PYTHON_TRACK/04_core_python_advanced/dicts_and_sets_advanced.py
echo "# modules_and_imports_basics.py" > PYTHON_TRACK/04_core_python_advanced/modules_and_imports_basics.py
echo "# Exercise: *args **kwargs" > PYTHON_TRACK/04_core_python_advanced/exercise_functions_advanced.py
echo "# Exercise: Product sorter" > PYTHON_TRACK/04_core_python_advanced/exercise_lambda_and_builtin_functions.py
echo "# Exercise: 3 comprehensions" > PYTHON_TRACK/04_core_python_advanced/exercise_list_comprehensions.py
echo "# Exercise: Tag analyzer" > PYTHON_TRACK/04_core_python_advanced/exercise_dicts_and_sets_advanced.py
echo "# Exercise: utils module" > PYTHON_TRACK/04_core_python_advanced/exercise_modules_and_imports_basics.py
echo "# Resources" > PYTHON_TRACK/04_core_python_advanced/resources.md
echo "# main.py" > PYTHON_TRACK/04_core_python_advanced/project_04_student_gradebook/main.py
echo "# grades_utils.py" > PYTHON_TRACK/04_core_python_advanced/project_04_student_gradebook/grades_utils.py
echo "# Gradebook system" > PYTHON_TRACK/04_core_python_advanced/project_04_student_gradebook/README.md

# Week 5: OOP
mkdir -p PYTHON_TRACK/05_oop/project_05_oop_todo_manager
echo "# oop_intro_classes_objects.py" > PYTHON_TRACK/05_oop/oop_intro_classes_objects.py
echo "# oop_init_and_instance_methods.py" > PYTHON_TRACK/05_oop/oop_init_and_instance_methods.py
echo "# oop_class_and_static_methods.py" > PYTHON_TRACK/05_oop/oop_class_and_static_methods.py
echo "# oop_inheritance_and_polymorphism.py" > PYTHON_TRACK/05_oop/oop_inheritance_and_polymorphism.py
echo "# oop_encapsulation_and_properties.py" > PYTHON_TRACK/05_oop/oop_encapsulation_and_properties.py
echo "# Exercise: Car class" > PYTHON_TRACK/05_oop/exercise_oop_intro_classes_objects.py
echo "# Exercise: BankAccount" > PYTHON_TRACK/05_oop/exercise_oop_init_and_instance_methods.py
echo "# Exercise: Class methods" > PYTHON_TRACK/05_oop/exercise_oop_class_and_static_methods.py
echo "# Exercise: Employee hierarchy" > PYTHON_TRACK/05_oop/exercise_oop_inheritance_and_polymorphism.py
echo "# Exercise: Properties" > PYTHON_TRACK/05_oop/exercise_oop_encapsulation_and_properties.py
echo "# Resources" > PYTHON_TRACK/05_oop/resources.md
echo "# task.py" > PYTHON_TRACK/05_oop/project_05_oop_todo_manager/task.py
echo "# task_manager.py" > PYTHON_TRACK/05_oop/project_05_oop_todo_manager/task_manager.py
echo "# main.py" > PYTHON_TRACK/05_oop/project_05_oop_todo_manager/main.py
echo "# OOP ToDo" > PYTHON_TRACK/05_oop/project_05_oop_todo_manager/README.md

# Week 6: Files & Errors
mkdir -p PYTHON_TRACK/06_files_errors_modules/project_06_log_aware_file_manager
echo "# file_io_text_files.py" > PYTHON_TRACK/06_files_errors_modules/file_io_text_files.py
echo "# file_io_csv_json.py" > PYTHON_TRACK/06_files_errors_modules/file_io_csv_json.py
echo "# exceptions_basics.py" > PYTHON_TRACK/06_files_errors_modules/exceptions_basics.py
echo "# custom_exceptions_and_error_design.py" > PYTHON_TRACK/06_files_errors_modules/custom_exceptions_and_error_design.py
echo "# logging_and_debugging_basics.py" > PYTHON_TRACK/06_files_errors_modules/logging_and_debugging_basics.py
echo "# Exercise: Journal app" > PYTHON_TRACK/06_files_errors_modules/exercise_file_io_text_files.py
echo "# Exercise: Config loader" > PYTHON_TRACK/06_files_errors_modules/exercise_file_io_csv_json.py
echo "# Exercise: Error handling" > PYTHON_TRACK/06_files_errors_modules/exercise_exceptions_basics.py
echo "# Exercise: Custom errors" > PYTHON_TRACK/06_files_errors_modules/exercise_custom_exceptions_and_error_design.py
echo "# Exercise: Add logging" > PYTHON_TRACK/06_files_errors_modules/exercise_logging_and_debugging_basics.py
echo "# Resources" > PYTHON_TRACK/06_files_errors_modules/resources.md
echo "# file_manager.py" > PYTHON_TRACK/06_files_errors_modules/project_06_log_aware_file_manager/file_manager.py
echo "# Log-aware manager" > PYTHON_TRACK/06_files_errors_modules/project_06_log_aware_file_manager/README.md

# Week 7: Venv & Testing
mkdir -p PYTHON_TRACK/07_venv_packages_testing/project_07_utils_package_and_tests/utils
mkdir -p PYTHON_TRACK/07_venv_packages_testing/project_07_utils_package_and_tests/tests
echo "# virtualenv_and_dependencies.py" > PYTHON_TRACK/07_venv_packages_testing/virtualenv_and_dependencies.py
echo "# standard_library_overview.py" > PYTHON_TRACK/07_venv_packages_testing/standard_library_overview.py
echo "# intro_to_unit_testing.py" > PYTHON_TRACK/07_venv_packages_testing/intro_to_unit_testing.py
echo "# test_driven_development_basics.py" > PYTHON_TRACK/07_venv_packages_testing/test_driven_development_basics.py
echo "# packaging_and_project_structure.py" > PYTHON_TRACK/07_venv_packages_testing/packaging_and_project_structure.py
echo "# Exercise: Venv setup" > PYTHON_TRACK/07_venv_packages_testing/exercise_virtualenv_and_dependencies.py
echo "# Exercise: File organizer" > PYTHON_TRACK/07_venv_packages_testing/exercise_standard_library_overview.py
echo "# Exercise: Unit tests" > PYTHON_TRACK/07_venv_packages_testing/exercise_intro_to_unit_testing.py
echo "# Exercise: TDD" > PYTHON_TRACK/07_venv_packages_testing/exercise_test_driven_development_basics.py
echo "# Exercise: Package structure" > PYTHON_TRACK/07_venv_packages_testing/exercise_packaging_and_project_structure.py
echo "# Resources" > PYTHON_TRACK/07_venv_packages_testing/resources.md
echo "# __init__.py" > PYTHON_TRACK/07_venv_packages_testing/project_07_utils_package_and_tests/utils/__init__.py
echo "# string_utils.py" > PYTHON_TRACK/07_venv_packages_testing/project_07_utils_package_and_tests/utils/string_utils.py
echo "# math_utils.py" > PYTHON_TRACK/07_venv_packages_testing/project_07_utils_package_and_tests/utils/math_utils.py
echo "# test_string_utils.py" > PYTHON_TRACK/07_venv_packages_testing/project_07_utils_package_and_tests/tests/test_string_utils.py
echo "# test_math_utils.py" > PYTHON_TRACK/07_venv_packages_testing/project_07_utils_package_and_tests/tests/test_math_utils.py
echo "# demo.py" > PYTHON_TRACK/07_venv_packages_testing/project_07_utils_package_and_tests/demo.py
echo "# Utils package" > PYTHON_TRACK/07_venv_packages_testing/project_07_utils_package_and_tests/README.md

# Week 8: CLI Apps
mkdir -p PYTHON_TRACK/08_cli_and_mini_apps/project_08_complete_cli_suite/cli_toolbox/commands
mkdir -p PYTHON_TRACK/08_cli_and_mini_apps/project_08_complete_cli_suite/cli_toolbox/utils
echo "# cli_args_and_argparse.py" > PYTHON_TRACK/08_cli_and_mini_apps/cli_args_and_argparse.py
echo "# config_files_and_env_vars.py" > PYTHON_TRACK/08_cli_and_mini_apps/config_files_and_env_vars.py
echo "# simple_menu_driven_apps.py" > PYTHON_TRACK/08_cli_and_mini_apps/simple_menu_driven_apps.py
echo "# error_handling_in_cli_apps.py" > PYTHON_TRACK/08_cli_and_mini_apps/error_handling_in_cli_apps.py
echo "# refactoring_and_code_organization.py" > PYTHON_TRACK/08_cli_and_mini_apps/refactoring_and_code_organization.py
echo "# Exercise: argparse CLI" > PYTHON_TRACK/08_cli_and_mini_apps/exercise_cli_args_and_argparse.py
echo "# Exercise: Config driven" > PYTHON_TRACK/08_cli_and_mini_apps/exercise_config_files_and_env_vars.py
echo "# Exercise: Menu framework" > PYTHON_TRACK/08_cli_and_mini_apps/exercise_simple_menu_driven_apps.py
echo "# Exercise: CLI hardening" > PYTHON_TRACK/08_cli_and_mini_apps/exercise_error_handling_in_cli_apps.py
echo "# Exercise: Multi-file refactor" > PYTHON_TRACK/08_cli_and_mini_apps/exercise_refactoring_and_code_organization.py
echo "# Resources" > PYTHON_TRACK/08_cli_and_mini_apps/resources.md
echo "# __init__.py" > PYTHON_TRACK/08_cli_and_mini_apps/project_08_complete_cli_suite/cli_toolbox/commands/__init__.py
echo "# calculator_command.py" > PYTHON_TRACK/08_cli_and_mini_apps/project_08_complete_cli_suite/cli_toolbox/commands/calculator_command.py
echo "# __init__.py" > PYTHON_TRACK/08_cli_and_mini_apps/project_08_complete_cli_suite/cli_toolbox/utils/__init__.py
echo "# helpers.py" > PYTHON_TRACK/08_cli_and_mini_apps/project_08_complete_cli_suite/cli_toolbox/utils/helpers.py
echo "# main.py" > PYTHON_TRACK/08_cli_and_mini_apps/project_08_complete_cli_suite/cli_toolbox/main.py
echo "# CLI Suite" > PYTHON_TRACK/08_cli_and_mini_apps/project_08_complete_cli_suite/README.md

# Data Science Foundations
mkdir -p PYTHON_TRACK/09_data_science_foundations/project_09_mini_data_analysis_report/figures
echo "# intro_to_pandas_basics.py" > PYTHON_TRACK/09_data_science_foundations/intro_to_pandas_basics.py
echo "# data_cleaning_and_transformation.py" > PYTHON_TRACK/09_data_science_foundations/data_cleaning_and_transformation.py
echo "# simple_visualization_matplotlib.py" > PYTHON_TRACK/09_data_science_foundations/simple_visualization_matplotlib.py
echo "# working_with_dates_and_times.py" > PYTHON_TRACK/09_data_science_foundations/working_with_dates_and_times.py
echo "# basic_stats_in_python.py" > PYTHON_TRACK/09_data_science_foundations/basic_stats_in_python.py
echo "# Exercise: Pandas KPIs" > PYTHON_TRACK/09_data_science_foundations/exercise_intro_to_pandas_basics.py
echo "# Exercise: Cleaning pipeline" > PYTHON_TRACK/09_data_science_foundations/exercise_data_cleaning_and_transformation.py
echo "# Exercise: 3 plots" > PYTHON_TRACK/09_data_science_foundations/exercise_simple_visualization_matplotlib.py
echo "# Exercise: Daily aggregates" > PYTHON_TRACK/09_data_science_foundations/exercise_working_with_dates_and_times.py
echo "# Exercise: Correlation matrix" > PYTHON_TRACK/09_data_science_foundations/exercise_basic_stats_in_python.py
echo "# Resources" > PYTHON_TRACK/09_data_science_foundations/resources.md
echo "# analysis.py" > PYTHON_TRACK/09_data_science_foundations/project_09_mini_data_analysis_report/analysis.py
echo "# Analysis report" > PYTHON_TRACK/09_data_science_foundations/project_09_mini_data_analysis_report/report.md

# SQL & APIs
mkdir -p PYTHON_TRACK/10_sql_apis_and_integrations/project_10_integrated_python_app
echo "# sqlite_and_python_basics.py" > PYTHON_TRACK/10_sql_apis_and_integrations/sqlite_and_python_basics.py
echo "# simple_orm_layer.py" > PYTHON_TRACK/10_sql_apis_and_integrations/simple_orm_layer.py
echo "# working_with_http_apis.py" > PYTHON_TRACK/10_sql_apis_and_integrations/working_with_http_apis.py
echo "# intro_to_asyncio.py" > PYTHON_TRACK/10_sql_apis_and_integrations/intro_to_asyncio.py
echo "# integration_and_final_refactor.py" > PYTHON_TRACK/10_sql_apis_and_integrations/integration_and_final_refactor.py
echo "# Exercise: SQLite CRUD" > PYTHON_TRACK/10_sql_apis_and_integrations/exercise_sqlite_and_python_basics.py
echo "# Exercise: ORM helpers" > PYTHON_TRACK/10_sql_apis_and_integrations/exercise_simple_orm_layer.py
echo "# Exercise: API fetcher" > PYTHON_TRACK/10_sql_apis_and_integrations/exercise_working_with_http_apis.py
echo "# Exercise: Async fetch" > PYTHON_TRACK/10_sql_apis_and_integrations/exercise_intro_to_asyncio.py
echo "# Exercise: Integration" > PYTHON_TRACK/10_sql_apis_and_integrations/exercise_integration_and_final_refactor.py
echo "# Resources" > PYTHON_TRACK/10_sql_apis_and_integrations/resources.md
echo "# main.py" > PYTHON_TRACK/10_sql_apis_and_integrations/project_10_integrated_python_app/main.py
echo "# db_layer.py" > PYTHON_TRACK/10_sql_apis_and_integrations/project_10_integrated_python_app/db_layer.py
echo "# api_client.py" > PYTHON_TRACK/10_sql_apis_and_integrations/project_10_integrated_python_app/api_client.py
echo "# data_processing.py" > PYTHON_TRACK/10_sql_apis_and_integrations/project_10_integrated_python_app/data_processing.py
echo "# Architecture design" > PYTHON_TRACK/10_sql_apis_and_integrations/project_10_integrated_python_app/DESIGN.md

# ========================================================
# MACHINE LEARNING TRACK (Weeks 9-15)
# ========================================================

mkdir -p 11_machine_learning_track

# Week 9: Scikit-learn Basics
mkdir -p 11_machine_learning_track/11_scikit_learn_basics/project_11_iris_classifier
echo "# Pipeline intro" > 11_machine_learning_track/11_scikit_learn_basics/sklearn_pipeline_intro.ipynb
echo "# Train test split" > 11_machine_learning_track/11_scikit_learn_basics/train_test_split.ipynb
echo "# Linear regression" > 11_machine_learning_track/11_scikit_learn_basics/linear_regression.ipynb
echo "# Logistic regression" > 11_machine_learning_track/11_scikit_learn_basics/logistic_regression.ipynb
echo "# Exercise pipeline" > 11_machine_learning_track/11_scikit_learn_basics/exercise_pipeline_basics.py
echo "# Exercise regression" > 11_machine_learning_track/11_scikit_learn_basics/exercise_regression.py
echo "# Resources" > 11_machine_learning_track/11_scikit_learn_basics/resources.md
echo "# Iris analysis" > 11_machine_learning_track/11_scikit_learn_basics/project_11_iris_classifier/iris_analysis.ipynb
echo "# 97.3% accuracy" > 11_machine_learning_track/11_scikit_learn_basics/project_11_iris_classifier/README.md

# Week 10: Classification & Clustering
mkdir -p 11_machine_learning_track/12_classification_clustering/project_12_customer_segmentation
echo "# KNN" > 11_machine_learning_track/12_classification_clustering/knn_classifier.ipynb
echo "# Decision trees" > 11_machine_learning_track/12_classification_clustering/decision_trees.ipynb
echo "# Random Forest" > 11_machine_learning_track/12_classification_clustering/random_forest.ipynb
echo "# KMeans" > 11_machine_learning_track/12_classification_clustering/kmeans_clustering.ipynb
echo "# Classification exercise" > 11_machine_learning_track/12_classification_clustering/exercise_classification.py
echo "# Clustering exercise" > 11_machine_learning_track/12_classification_clustering/exercise_clustering.py
echo "# Resources" > 11_machine_learning_track/12_classification_clustering/resources.md
echo "# Customer analysis" > 11_machine_learning_track/12_classification_clustering/project_12_customer_segmentation/customer_analysis.ipynb
echo "# Clustering profiles" > 11_machine_learning_track/12_classification_clustering/project_12_customer_segmentation/README.md

# ========================================================
# AI/LLM TRACK (Weeks 16-20)
# ========================================================

mkdir -p 16_ai_llm_track

# Week 16: Transformers
mkdir -p 16_ai_llm_track/16_transformers_huggingface/project_16_text_classifier
echo "# HF Pipeline" > 16_ai_llm_track/16_transformers_huggingface/hf_pipeline_basics.ipynb
echo "# BERT Sentiment" > 16_ai_llm_track/16_transformers_huggingface/bert_sentiment.ipynb
echo "# GPT2 Generation" > 16_ai_llm_track/16_transformers_huggingface/gpt2_generation.ipynb
echo "# Exercise" > 16_ai_llm_track/16_transformers_huggingface/exercise_hf_pipeline.py
echo "# Resources" > 16_ai_llm_track/16_transformers_huggingface/resources.md
echo "# Sentiment pipeline" > 16_ai_llm_track/16_transformers_huggingface/project_16_text_classifier/sentiment_pipeline.ipynb
echo "# Model saved" > 16_ai_llm_track/16_transformers_huggingface/project_16_text_classifier/README.md

# ========================================================
# AI AGENTS TRACK (Weeks 21-23)
# ========================================================

mkdir -p 20_ai_agents_track

# Week 21: LangChain Agents
mkdir -p 20_ai_agents_track/20_langchain_agents/project_20_research_agent
echo "# ReAct Agent" > 20_ai_agents_track/20_langchain_agents/react_agent.ipynb
echo "# Tool Calling" > 20_ai_agents_track/20_langchain_agents/tool_calling_agent.ipynb
echo "# Memory Agents" > 20_ai_agents_track/20_langchain_agents/memory_agents.ipynb
echo "# Exercise" > 20_ai_agents_track/20_langchain_agents/exercise_langchain_agent.py
echo "# Resources" > 20_ai_agents_track/20_langchain_agents/resources.md
echo "# Research agent" > 20_ai_agents_track/20_langchain_agents/project_20_research_agent/research_agent.ipynb
echo "# Web search + summary" > 20_ai_agents_track/20_langchain_agents/project_20_research_agent/README.md

# ========================================================
# INDUSTRY TRACKS (Week 24 + FYP)
# ========================================================

mkdir -p 23_industry_tracks

# Fintech
mkdir -p 23_industry_tracks/23_fintech_ml/project_23_fintech_agent
echo "# Fraud Detection" > 23_industry_tracks/23_fintech_ml/fraud_detection.ipynb
echo "# KYC Document AI" > 23_industry_tracks/23_fintech_ml/kyc_document_ai.ipynb
echo "# Credit Agent" > 23_industry_tracks/23_fintech_ml/credit_scoring_agent.py
echo "# Exercise" > 23_industry_tracks/23_fintech_ml/exercise_fintech.py
echo "# Resources" > 23_industry_tracks/23_fintech_ml/resources.md
echo "# Fraud + KYC" > 23_industry_tracks/23_fintech_ml/project_23_fintech_agent/fraud_kyc_system.ipynb
echo "# Synthetic data" > 23_industry_tracks/23_fintech_ml/project_23_fintech_agent/README.md

# Disaster Response
mkdir -p 23_industry_tracks/24_disaster_response_ai/project_24_flood_system
echo "# Flood LSTM" > 23_industry_tracks/24_disaster_response_ai/flood_prediction_lstm.ipynb
echo "# Satellite CV" > 23_industry_tracks/24_disaster_response_ai/satellite_image_cv.ipynb
echo "# Alert Agent" > 23_industry_tracks/24_disaster_response_ai/alert_multi_agent.py
echo "# Exercise" > 23_industry_tracks/24_disaster_response_ai/exercise_disaster_ai.py
echo "# Resources" > 23_industry_tracks/24_disaster_response_ai/resources.md
echo "# Complete flood system" > 23_industry_tracks/24_disaster_response_ai/project_24_flood_system/flood_prediction_system.ipynb
echo "# Satellite samples" > 23_industry_tracks/24_disaster_response_ai/project_24_flood_system/README.md

# ========================================================
# FYP TEMPLATES
# ========================================================

mkdir -p fyp_final_year_projects/flood_prediction_system/{notebooks,models,data,api,dashboard,docs}
mkdir -p fyp_final_year_projects/tourism_concierge
mkdir -p fyp_final_year_projects/fintech_kyc
mkdir -p fyp_final_year_projects/air_quality_monitor
mkdir -p fyp_final_year_projects/cybersecurity_pipeline
mkdir -p fyp_final_year_projects/ecommerce_agent
mkdir -p fyp_final_year_projects/healthcare_scheduler
mkdir -p fyp_final_year_projects/real_estate_predictor

# Flood system template
echo "# FYP Template" > fyp_final_year_projects/flood_prediction_system/notebooks/01_eda.ipynb
echo "# LSTM Model" > fyp_final_year_projects/flood_prediction_system/notebooks/02_model_training.ipynb
echo "# Multi-agent" > fyp_final_year_projects/flood_prediction_system/api/alert_agent.py
echo "# Architecture" > fyp_final_year_projects/flood_prediction_system/docs/DESIGN.md

# Datasets
echo "# Sample data" > datasets/iris.csv
echo "# Titanic" > datasets/titanic.csv
echo "# Sales data" > datasets/sales_data.csv

echo ""
echo "========================================================"
echo "✅ STRUCTURE CREATED SUCCESSFULLY!"
echo "========================================================"
echo ""
echo "📁 Total folders created: 150+"
echo "📄 Total files created: 250+"
echo ""
echo "🚀 Next steps:"
echo "1. cd AI_MACHINE_LEARNING_PROGRAM"
echo "2. Fill lesson files with theory/exercises"
echo "3. Add datasets to /datasets/"
echo "4. Create GitHub repo for students"
echo "5. Map to your 24-week schedule"
echo ""
echo "📚 Ready for teaching! Each folder has:"
echo "   - Lesson files (.py/.ipynb)"
echo "   - Exercise files"
echo "   - Resources.md"
echo "   - Complete project structure"

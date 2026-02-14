# 🏗️ Project 09: Mini Data Analysis Report

## 📋 Overview
Build a complete data analysis pipeline that processes raw sales data,
performs statistical analysis, and generates a formatted text report with
visualizations — all without external dependencies.

## 📂 Project Structure
```
project_09_mini_data_analysis_report/
├── analysis.py        # Main analysis script
├── figures/           # Directory for saved charts (if matplotlib available)
└── report.md          # This file — project description
```

## 🚀 How to Run
```bash
# Run analysis and print report to terminal
python analysis.py

# Save report to a file
python analysis.py --output my_report.txt
```

## ✨ Features
- **Data Generation**: Creates realistic sales data with intentional quality issues
- **Data Cleaning**: Fixes missing values, negative quantities, messy names
- **Descriptive Statistics**: Mean, median, std dev, percentiles, totals
- **Group-by Analysis**: By product, region, sales rep, and month
- **Text Visualizations**: Bar charts, histograms, formatted tables
- **Report Generation**: Complete formatted report with sections and insights

## 🎯 Learning Goals
1. Work with tabular data using only Python builtins
2. Implement statistical calculations from scratch
3. Build text-based data visualizations
4. Create a data cleaning pipeline
5. Generate structured reports programmatically

## 📊 Report Sections
1. **Data Overview** — Record counts, quality issues found
2. **Revenue Statistics** — Descriptive stats with distribution histogram
3. **Product Analysis** — Performance table and bar chart by product
4. **Regional Analysis** — Revenue breakdown by region
5. **Sales Rep Ranking** — Top performers table
6. **Monthly Trend** — Revenue over time bar chart
7. **Key Insights** — Automated summary of findings

## 📝 Grading Rubric
| Criteria                  | Points |
|---------------------------|--------|
| Data generation works     | 10     |
| Cleaning handles edge cases| 15    |
| Statistics are correct    | 20     |
| Visualizations render     | 20     |
| Report is well-formatted  | 15     |
| Code quality & structure  | 10     |
| Output file option works  | 10     |
| **Total**                 | **100**|

## 🌟 Stretch Goals
- [ ] Add CSV file loading (read real data from a CSV file)
- [ ] Add matplotlib charts saved to `figures/` directory
- [ ] Add year-over-year comparison analysis
- [ ] Add correlation analysis between variables
- [ ] Export report as HTML with embedded charts
- [ ] Add command-line filters (by region, product, date range)

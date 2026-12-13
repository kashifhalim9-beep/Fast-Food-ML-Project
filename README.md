# Fast Food Dataset Analysis

A Python project that explores restaurant menu nutrition data, answers ten analysis questions, and generates CSV summaries, charts, and a text report.

## Academic Project

This project is for **BCA 57205 - Machine Learning**, 5th semester, by **Md. Kasif Halim**.

## Features

- Compares menu item counts and average nutrition by restaurant.
- Identifies high-calorie and high-sugar items.
- Compares menu categories and highlights low-calorie, high-protein choices.
- Ranks food items using a custom health risk score.
- Ranks restaurant menus using a weighted nutrition score.
- Generates individual visualizations and a consolidated dashboard.

## Quick Start

Run these commands from the project directory (`food-analysis`):

```powershell
py -m pip install -r requirements.txt
py main.py
py dashboard.py
```

`main.py` runs all analyses and creates the report, result tables, and charts. Run `dashboard.py` afterward to generate the consolidated dashboard.

## Project Structure

```text
food-analysis/
├── data/
│   └── fast_food.csv
├── src/
│   ├── data_cleaning.py
│   ├── restaurant_analysis.py
│   ├── calorie_analysis.py
│   ├── protein_fat_analysis.py
│   ├── sugar_analysis.py
│   ├── food_type_analysis.py
│   ├── healthy_choice_analysis.py
│   ├── health_risk_score.py
│   └── restaurant_ranking.py
├── outputs/          # Generated CSV result tables
├── visualizations/   # Generated PNG charts
├── reports/
│   └── analysis_report.txt
├── dashboard.py
├── main.py
└── requirements.txt
```

## Generated Results

- `reports/analysis_report.txt` — answers and methodology for all ten questions.
- `outputs/` — detailed CSV tables for each question.
- `visualizations/` — question-specific charts and `dashboard.png`.

## Scoring Notes

- **Health Risk Score:** higher scores indicate greater relative risk. Calories, total fat, saturated fat, trans fat, cholesterol, and sodium are min-max scaled and combined using weights of 20%, 20%, 20%, 15%, 15%, and 10%, respectively.
- **Restaurant Health Score:** higher scores indicate a healthier relative menu based on calories (20%), total fat (15%), sugar (15%), sodium (15%), fiber (10%), protein (10%), and combined vitamin A, vitamin C, and calcium values (15%). Lower calories, fat, sugar, and sodium are favored; higher fiber, protein, and vitamin/mineral values are favored.
- **Low-calorie, high-protein choices:** ranked by protein per calorie, with protein used as a tie-breaker.

These are custom, dataset-relative comparison scores, not medical or dietary advice.

## Data Handling

The original CSV is not modified. The analysis reads the project copy at `data/fast_food.csv`, removes duplicate rows, converts numeric fields, and fills missing numeric values with their column median before calculations.

from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from data_cleaning import load_and_clean_data
from restaurant_analysis import analyze as analyze_restaurants
from calorie_analysis import analyze as analyze_calories
from protein_fat_analysis import analyze as analyze_protein_fat
from sugar_analysis import analyze as analyze_sugar
from food_type_analysis import analyze as analyze_food_type
from healthy_choice_analysis import analyze as analyze_healthy_choices
from health_risk_score import analyze as analyze_health_risk
from restaurant_ranking import analyze as analyze_restaurant_ranking
import pandas as pd


def format_table(df: pd.DataFrame) -> str:
    return df.to_string(index=False)


def main() -> None:
    df = load_and_clean_data()
    results = {}
    results.update(analyze_restaurants(df))
    results.update(analyze_calories(df))
    results.update(analyze_protein_fat(df))
    results.update(analyze_sugar(df))
    results.update(analyze_food_type(df))
    results.update(analyze_healthy_choices(df))
    results.update(analyze_health_risk(df))
    results.update(analyze_restaurant_ranking(df))

    q1 = results["q1"]
    q2 = results["q2"]
    q3 = results["q3"]
    q4 = results["q4"]
    q5 = results["q5"]
    q6 = results["q6"]
    q7 = results["q7"]
    q8 = results["q8"]
    q9 = results["q9"]
    q10 = results["q10"]

    required_food_types = {"Salad", "Other"}
    available_food_types = set(q7["salad"].astype(str))
    if required_food_types.issubset(available_food_types):
        q7_report = format_table(q7)
    else:
        missing_food_types = sorted(required_food_types - available_food_types)
        q7_report = (
            f"Comparison unavailable: the dataset is missing "
            f"{', '.join(missing_food_types)} item type(s). "
            f"Available item type(s): {', '.join(sorted(available_food_types))}.\n"
            "Averages for the available type(s):\n"
            f"{format_table(q7)}"
        )

    report = [
        "FAST FOOD DATASET ANALYSIS REPORT",
        "=" * 38,
        f"Source: data/fast_food.csv",
        f"Rows analyzed: {len(df):,}",
        f"Restaurants: {df['restaurant'].nunique()}",
        "",
        "1. Restaurant with the highest number of food items",
        format_table(q1.head(1)),
        "",
        "2. Top 10 food items with the highest calories",
        format_table(q2),
        "",
        "3. Average calorie count for each restaurant",
        format_table(q3),
        "",
        "4. Restaurant with the highest average protein",
        format_table(q4.head(1)),
        "",
        "5. Restaurants with the highest and lowest average total fat",
        "Highest:\n" + format_table(q5.head(1)),
        "Lowest:\n" + format_table(q5.tail(1)),
        "",
        "6. Food items with the highest sugar amounts",
        format_table(q6),
        "",
        "7. Salad vs Other average calories, fat, carbohydrates, and protein",
        q7_report,
        "",
        "8. Best low-calorie / high-protein items",
        "Ranking criterion: protein divided by calories, then protein descending.",
        format_table(q8),
        "",
        "9. Top 10 least healthy items by Health Risk Score",
        "Score weights: calories 20%, total fat 20%, saturated fat 20%, trans fat 15%, cholesterol 15%, sodium 10%.",
        "Each input is min-max normalized to 0-100 before weighting.",
        format_table(q9),
        "",
        "10. Restaurant healthiest-menu ranking",
        "Item score: 20% calories, 15% fat, 15% sugar, 15% sodium, 10% fiber, 10% protein, 15% combined vitamins/minerals.",
        "Lower calories, fat, sugar, and sodium receive higher scores; fiber, protein, and vitamins receive higher scores.",
        format_table(q10),
        "",
        "DATA QUALITY NOTES",
        "-" * 18,
        "- Duplicate rows were removed.",
        "- Numeric values that could not be parsed were treated as missing.",
        "- Missing numeric values were replaced by the median of their column.",
        "- Missing vitamin/mineral values are included using the median-imputed values.",
    ]

    report_path = PROJECT_ROOT / "reports" / "analysis_report.txt"
    report_path.write_text("\n".join(report), encoding="utf-8")
    print("\n".join(report))
    print(f"\nAnalysis complete. Report saved to: {report_path}")


if __name__ == "__main__":
    main()

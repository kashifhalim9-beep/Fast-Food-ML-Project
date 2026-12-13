import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from data_cleaning import OUTPUT_DIR, VISUALIZATION_DIR


def analyze(df: pd.DataFrame) -> dict:
    ranked = df.copy()
    ranked["protein_calorie_ratio"] = ranked["protein"] / ranked["calories"].replace(0, pd.NA)
    ranked["protein_calorie_ratio"] = ranked["protein_calorie_ratio"].fillna(0)
    ranked = ranked.sort_values(
        ["protein_calorie_ratio", "protein", "calories"],
        ascending=[False, False, True],
    ).head(10)
    result = ranked[
        ["restaurant", "item", "calories", "protein",
         "total_fat", "total_carb", "protein_calorie_ratio"]
    ].copy()
    result.insert(0, "rank", range(1, len(result) + 1))
    result["protein_calorie_ratio"] = result["protein_calorie_ratio"].round(4)
    result.to_csv(OUTPUT_DIR / "q8_low_calorie_high_protein_items.csv", index=False)

    plt.figure(figsize=(12, 7))
    labels = result["restaurant"] + " - " + result["item"]
    sns.scatterplot(data=result, x="calories", y="protein",
                    size="protein_calorie_ratio", sizes=(70, 260),
                    hue="protein_calorie_ratio", palette="viridis")
    for label, x, y in zip(labels, result["calories"], result["protein"]):
        plt.annotate(label, (x, y), xytext=(4, 4), textcoords="offset points",
                     fontsize=8)
    plt.title("Best Low-Calorie / High-Protein Food Items")
    plt.xlabel("Calories")
    plt.ylabel("Protein")
    plt.tight_layout()
    plt.savefig(VISUALIZATION_DIR / "q8_low_calorie_high_protein.png", dpi=180)
    plt.close()
    return {"q8": result}

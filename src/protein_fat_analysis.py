import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from data_cleaning import OUTPUT_DIR, VISUALIZATION_DIR


def analyze(df: pd.DataFrame) -> dict:
    protein = (
        df.groupby("restaurant", as_index=False)["protein"]
        .mean()
        .rename(columns={"protein": "average_protein"})
        .sort_values("average_protein", ascending=False)
    )
    protein["average_protein"] = protein["average_protein"].round(2)
    protein.to_csv(OUTPUT_DIR / "q4_average_protein_by_restaurant.csv", index=False)

    plt.figure(figsize=(10, 6))
    sns.barplot(data=protein, x="average_protein", y="restaurant",
                hue="restaurant", palette="crest", legend=False)
    plt.title("Average Protein Content by Restaurant")
    plt.xlabel("Average Protein")
    plt.ylabel("Restaurant")
    plt.tight_layout()
    plt.savefig(VISUALIZATION_DIR / "q4_average_protein_by_restaurant.png", dpi=180)
    plt.close()

    fat = (
        df.groupby("restaurant", as_index=False)["total_fat"]
        .mean()
        .rename(columns={"total_fat": "average_total_fat"})
        .sort_values("average_total_fat", ascending=False)
    )
    fat["average_total_fat"] = fat["average_total_fat"].round(2)
    fat.to_csv(OUTPUT_DIR / "q5_average_total_fat_by_restaurant.csv", index=False)

    plt.figure(figsize=(10, 6))
    sns.barplot(data=fat, x="average_total_fat", y="restaurant",
                hue="restaurant", palette="flare", legend=False)
    plt.title("Average Total Fat by Restaurant")
    plt.xlabel("Average Total Fat")
    plt.ylabel("Restaurant")
    plt.tight_layout()
    plt.savefig(VISUALIZATION_DIR / "q5_average_total_fat_by_restaurant.png", dpi=180)
    plt.close()
    return {"q4": protein, "q5": fat}

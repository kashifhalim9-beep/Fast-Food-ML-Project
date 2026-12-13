from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from data_cleaning import OUTPUT_DIR, VISUALIZATION_DIR


def analyze(df: pd.DataFrame) -> dict:
    sns.set_theme(style="whitegrid")
    counts = df.groupby("restaurant", as_index=False).size()
    counts.columns = ["restaurant", "item_count"]
    counts = counts.sort_values(["item_count", "restaurant"], ascending=[False, True])
    counts.to_csv(OUTPUT_DIR / "q1_restaurant_item_counts.csv", index=False)

    plt.figure(figsize=(10, 6))
    sns.barplot(data=counts, x="item_count", y="restaurant", hue="restaurant",
                palette="viridis", legend=False)
    plt.title("Number of Food Items by Restaurant")
    plt.xlabel("Number of Items")
    plt.ylabel("Restaurant")
    plt.tight_layout()
    plt.savefig(VISUALIZATION_DIR / "q1_item_count_by_restaurant.png", dpi=180)
    plt.close()
    return {"q1": counts}

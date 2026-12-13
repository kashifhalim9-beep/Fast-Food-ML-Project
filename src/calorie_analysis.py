import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from data_cleaning import OUTPUT_DIR, VISUALIZATION_DIR


def analyze(df: pd.DataFrame) -> dict:
    top_items = (
        df[["restaurant", "item", "calories"]]
        .sort_values("calories", ascending=False)
        .head(10)
    )
    top_items.insert(0, "rank", range(1, len(top_items) + 1))
    top_items.to_csv(OUTPUT_DIR / "q2_top_10_calorie_items.csv", index=False)

    plt.figure(figsize=(12, 7))
    labels = top_items["restaurant"] + " - " + top_items["item"]
    sns.barplot(x=top_items["calories"], y=labels, hue=labels,
                palette="rocket", legend=False)
    plt.title("Top 10 Food Items by Calories")
    plt.xlabel("Calories")
    plt.ylabel("Restaurant - Item")
    plt.tight_layout()
    plt.savefig(VISUALIZATION_DIR / "q2_top_10_calorie_items.png", dpi=180)
    plt.close()

    averages = (
        df.groupby("restaurant", as_index=False)["calories"]
        .mean()
        .rename(columns={"calories": "average_calories"})
        .sort_values("average_calories", ascending=False)
    )
    averages["average_calories"] = averages["average_calories"].round(2)
    averages.to_csv(OUTPUT_DIR / "q3_average_calories_by_restaurant.csv", index=False)

    plt.figure(figsize=(10, 6))
    sns.barplot(data=averages, x="average_calories", y="restaurant",
                hue="restaurant", palette="mako", legend=False)
    plt.title("Average Calories by Restaurant")
    plt.xlabel("Average Calories")
    plt.ylabel("Restaurant")
    plt.tight_layout()
    plt.savefig(VISUALIZATION_DIR / "q3_average_calories_by_restaurant.png", dpi=180)
    plt.close()
    return {"q2": top_items, "q3": averages}

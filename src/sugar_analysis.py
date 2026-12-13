import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from data_cleaning import OUTPUT_DIR, VISUALIZATION_DIR


def analyze(df: pd.DataFrame) -> dict:
    top_sugar = (
        df[["restaurant", "item", "sugar", "calories"]]
        .sort_values(["sugar", "calories"], ascending=[False, False])
        .head(10)
        .copy()
    )
    top_sugar.insert(0, "rank", range(1, len(top_sugar) + 1))
    top_sugar.to_csv(OUTPUT_DIR / "q6_top_10_sugar_items.csv", index=False)

    plt.figure(figsize=(12, 7))
    labels = top_sugar["restaurant"] + " - " + top_sugar["item"]
    sns.barplot(x=top_sugar["sugar"], y=labels, hue=labels,
                palette="plasma", legend=False)
    plt.title("Top 10 Food Items by Sugar")
    plt.xlabel("Sugar")
    plt.ylabel("Restaurant - Item")
    plt.tight_layout()
    plt.savefig(VISUALIZATION_DIR / "q6_top_10_sugar_items.png", dpi=180)
    plt.close()
    return {"q6": top_sugar}

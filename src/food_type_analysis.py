import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from data_cleaning import OUTPUT_DIR, VISUALIZATION_DIR


def analyze(df: pd.DataFrame) -> dict:
    columns = ["calories", "total_fat", "total_carb", "protein"]
    averages = (
        df.groupby("salad", as_index=False)[columns]
        .mean()
        .round(2)
    )
    averages.to_csv(OUTPUT_DIR / "q7_food_type_averages.csv", index=False)

    melted = averages.melt(id_vars="salad", var_name="nutrient", value_name="average")
    plt.figure(figsize=(11, 7))
    sns.barplot(data=melted, x="nutrient", y="average", hue="salad", palette="Set2")
    plt.title("Average Nutrition: Salad vs Other Items")
    plt.xlabel("Nutrient")
    plt.ylabel("Average Value")
    plt.tight_layout()
    plt.savefig(VISUALIZATION_DIR / "q7_food_type_averages.png", dpi=180)
    plt.close()
    return {"q7": averages}

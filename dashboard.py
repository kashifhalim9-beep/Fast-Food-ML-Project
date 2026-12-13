from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "outputs"
VISUAL = ROOT / "visualizations"


def main() -> None:
    sns.set_theme(style="darkgrid")
    item_counts = pd.read_csv(OUTPUT / "q1_restaurant_item_counts.csv")
    calories = pd.read_csv(OUTPUT / "q3_average_calories_by_restaurant.csv")
    protein = pd.read_csv(OUTPUT / "q4_average_protein_by_restaurant.csv")
    fat = pd.read_csv(OUTPUT / "q5_average_total_fat_by_restaurant.csv")

    fig, axes = plt.subplots(2, 2, figsize=(16, 11))
    sns.barplot(ax=axes[0, 0], data=item_counts, x="item_count", y="restaurant",
                hue="restaurant", palette="viridis", legend=False)
    axes[0, 0].set_title("Item Counts")

    sns.barplot(ax=axes[0, 1], data=calories, x="average_calories", y="restaurant",
                hue="restaurant", palette="mako", legend=False)
    axes[0, 1].set_title("Average Calories")

    sns.barplot(ax=axes[1, 0], data=protein, x="average_protein", y="restaurant",
                hue="restaurant", palette="crest", legend=False)
    axes[1, 0].set_title("Average Protein")

    sns.barplot(ax=axes[1, 1], data=fat, x="average_total_fat", y="restaurant",
                hue="restaurant", palette="flare", legend=False)
    axes[1, 1].set_title("Average Total Fat")

    fig.suptitle("Fast Food Dataset Dashboard", fontsize=18)
    fig.tight_layout(rect=[0, 0, 1, 0.96])
    VISUAL.mkdir(parents=True, exist_ok=True)
    output_path = VISUAL / "dashboard.png"
    fig.savefig(output_path, dpi=180)
    plt.close(fig)
    print(f"Dashboard saved to: {output_path}")


if __name__ == "__main__":
    main()

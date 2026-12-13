import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from data_cleaning import OUTPUT_DIR, VISUALIZATION_DIR


def minmax_score(series: pd.Series) -> pd.Series:
    minimum = series.min()
    maximum = series.max()
    if maximum == minimum:
        return pd.Series(0.0, index=series.index)
    return (series - minimum) / (maximum - minimum)


def analyze(df: pd.DataFrame) -> dict:
    scored = df.copy()
    # Healthier benefits and risks are converted to a 0-100 score.
    scored["calorie_score"] = (1 - minmax_score(scored["calories"])) * 100
    scored["fat_score"] = (1 - minmax_score(scored["total_fat"])) * 100
    scored["sugar_score"] = (1 - minmax_score(scored["sugar"])) * 100
    scored["sodium_score"] = (1 - minmax_score(scored["sodium"])) * 100
    scored["fiber_score"] = minmax_score(scored["fiber"]) * 100
    scored["protein_score"] = minmax_score(scored["protein"]) * 100
    scored["vitamin_score"] = minmax_score(
        scored["vit_a"] + scored["vit_c"] + scored["calcium"]
    ) * 100

    scored["health_score"] = (
        scored["calorie_score"] * 0.20
        + scored["fat_score"] * 0.15
        + scored["sugar_score"] * 0.15
        + scored["sodium_score"] * 0.15
        + scored["fiber_score"] * 0.10
        + scored["protein_score"] * 0.10
        + scored["vitamin_score"] * 0.15
    )

    ranking = (
        scored.groupby("restaurant", as_index=False)["health_score"]
        .mean()
        .rename(columns={"health_score": "average_health_score"})
        .sort_values("average_health_score", ascending=False)
    )
    ranking["average_health_score"] = ranking["average_health_score"].round(2)
    ranking.insert(0, "rank", range(1, len(ranking) + 1))
    ranking.to_csv(OUTPUT_DIR / "q10_restaurant_health_rankings.csv", index=False)

    plt.figure(figsize=(10, 6))
    sns.barplot(data=ranking, x="average_health_score", y="restaurant",
                hue="restaurant", palette="Spectral", legend=False)
    plt.title("Restaurant Healthiest-Menu Ranking")
    plt.xlabel("Average Health Score (0-100)")
    plt.ylabel("Restaurant")
    plt.tight_layout()
    plt.savefig(VISUALIZATION_DIR / "q10_restaurant_health_ranking.png", dpi=180)
    plt.close()

    scored.to_csv(OUTPUT_DIR / "q10_all_items_health_scores.csv", index=False)
    return {"q10": ranking}

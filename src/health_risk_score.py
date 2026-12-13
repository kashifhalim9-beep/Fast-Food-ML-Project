import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from data_cleaning import OUTPUT_DIR, VISUALIZATION_DIR


RISK_COLUMNS = ["calories", "total_fat", "sat_fat", "trans_fat", "cholesterol", "sodium"]
WEIGHTS = {
    "calories": 0.20,
    "total_fat": 0.20,
    "sat_fat": 0.20,
    "trans_fat": 0.15,
    "cholesterol": 0.15,
    "sodium": 0.10,
}


def minmax_score(series: pd.Series) -> pd.Series:
    minimum = series.min()
    maximum = series.max()
    if maximum == minimum:
        return pd.Series(0.0, index=series.index)
    return (series - minimum) / (maximum - minimum)


def analyze(df: pd.DataFrame) -> dict:
    scored = df.copy()
    scored["health_risk_score"] = 0.0
    for column in RISK_COLUMNS:
        scored["health_risk_score"] += (
            minmax_score(scored[column]) * WEIGHTS[column] * 100
        )

    least_healthy = (
        scored.sort_values("health_risk_score", ascending=False)
        .loc[:, ["restaurant", "item", "health_risk_score"] + RISK_COLUMNS]
        .head(10)
        .copy()
    )
    least_healthy.insert(0, "rank", range(1, len(least_healthy) + 1))
    least_healthy["health_risk_score"] = least_healthy["health_risk_score"].round(2)
    least_healthy.to_csv(OUTPUT_DIR / "q9_top_10_health_risk_items.csv", index=False)

    plt.figure(figsize=(12, 7))
    labels = least_healthy["restaurant"] + " - " + least_healthy["item"]
    sns.barplot(data=least_healthy, x="health_risk_score", y=labels,
                hue=labels, palette="Reds_r", legend=False)
    plt.title("Top 10 Items by Health Risk Score")
    plt.xlabel("Health Risk Score (0-100)")
    plt.ylabel("Restaurant - Item")
    plt.tight_layout()
    plt.savefig(VISUALIZATION_DIR / "q9_health_risk_top_10.png", dpi=180)
    plt.close()
    return {"q9": least_healthy}

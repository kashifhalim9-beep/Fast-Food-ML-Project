from pathlib import Path
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_ROOT / "data" / "fast_food.csv"
OUTPUT_DIR = PROJECT_ROOT / "outputs"
VISUALIZATION_DIR = PROJECT_ROOT / "visualizations"
REPORT_DIR = PROJECT_ROOT / "reports"

NUMERIC_COLUMNS = [
    "calories", "cal_fat", "total_fat", "sat_fat", "trans_fat",
    "cholesterol", "sodium", "total_carb", "fiber", "sugar", "protein",
    "vit_a", "vit_c", "calcium",
]


def load_and_clean_data(path: Path = DATA_PATH) -> pd.DataFrame:
    df = pd.read_csv(path)
    df.columns = [column.strip().lower() for column in df.columns]
    df["restaurant"] = df["restaurant"].astype(str).str.strip()
    df["item"] = df["item"].astype(str).str.strip()
    df["salad"] = df["salad"].astype(str).str.strip().str.title()

    for column in NUMERIC_COLUMNS:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    df = df.drop_duplicates()
    df = df.dropna(subset=["restaurant", "item", "calories"])

    for column in NUMERIC_COLUMNS:
        df[column] = df[column].fillna(df[column].median())

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    VISUALIZATION_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    return df

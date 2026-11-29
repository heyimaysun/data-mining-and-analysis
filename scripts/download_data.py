"""Download the Iris and Cleveland Heart Disease datasets from the UCI repository.

Run from the repository root:
    python scripts/download_data.py
"""
from pathlib import Path
import urllib.request

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

IRIS_URL = (
    "https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data"
)
HEART_URL = (
    "https://archive.ics.uci.edu/ml/machine-learning-databases/heart-disease/"
    "processed.cleveland.data"
)

IRIS_COLUMNS = [
    "sepal length (cm)",
    "sepal width (cm)",
    "petal length (cm)",
    "petal width (cm)",
    "target",
]
HEART_COLUMNS = [
    "age", "sex", "cp", "trestbps", "chol", "fbs", "restecg",
    "thalach", "exang", "oldpeak", "slope", "ca", "thal", "num",
]

def download_text(url: str) -> str:
    request = urllib.request.Request(
        url, headers={"User-Agent": "Mozilla/5.0"}
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read().decode("utf-8")

def main() -> None:
    iris_text = download_text(IRIS_URL)
    iris_path = RAW_DIR / "iris.csv"
    iris_path.write_text(iris_text, encoding="utf-8")
    iris = pd.read_csv(iris_path, header=None, names=IRIS_COLUMNS)
    iris = iris.dropna(how="all")
    iris.to_csv(iris_path, index=False)

    heart_text = download_text(HEART_URL)
    heart_path = RAW_DIR / "heart_disease_cleveland.csv"
    heart_path.write_text(heart_text, encoding="utf-8")
    heart = pd.read_csv(
        heart_path, header=None, names=HEART_COLUMNS, na_values="?"
    )
    heart = heart.dropna(how="all")
    heart.to_csv(heart_path, index=False)

    print(f"Saved Iris dataset: {iris_path}")
    print(f"Saved Cleveland Heart Disease dataset: {heart_path}")
    print("Dataset downloads completed.")

if __name__ == "__main__":
    main()

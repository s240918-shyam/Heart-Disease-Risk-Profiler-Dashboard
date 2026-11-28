"""Member 1: exploratory data analysis (EDA) and visualizations."""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parent
CLEAN_FILE = ROOT / "outputs" / "cleaned_heart.csv"
RAW_FILE = ROOT / "dataset" / "heart.csv"
OUTPUT_DIR = ROOT / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

TARGET_CANDIDATES = ["target", "num", "HeartDisease", "heart_disease", "output"]

def find_target(columns):
    lower_map = {str(c).lower(): c for c in columns}
    for candidate in TARGET_CANDIDATES:
        if candidate.lower() in lower_map:
            return lower_map[candidate.lower()]
    return None

def main():
    source = CLEAN_FILE if CLEAN_FILE.exists() else RAW_FILE
    if not source.exists():
        raise FileNotFoundError(
            "Dataset not found. Add dataset/heart.csv, then run "
            "python preprocessing/data_cleaning.py first."
        )

    df = pd.read_csv(source, na_values=["?"])
    target = find_target(df.columns)

    summary = [
        "HEART DISEASE PROFILER — EXPLORATORY DATA ANALYSIS",
        "=" * 55,
        f"Dataset used: {source.name}",
        f"Rows: {len(df)}",
        f"Columns: {len(df.columns)}",
        "",
        "Descriptive statistics:",
        df.describe(include="all").transpose().to_string(),
    ]

    # 1. Missing-value chart
    missing = df.isnull().sum()
    missing = missing[missing > 0]
    if not missing.empty:
        plt.figure(figsize=(10, 5))
        missing.sort_values(ascending=False).plot(kind="bar")
        plt.title("Missing Values by Column")
        plt.xlabel("Column")
        plt.ylabel("Missing count")
        plt.tight_layout()
        plt.savefig(OUTPUT_DIR / "missing_values.png")
        plt.close()
        summary.append("\nMissing-value chart: outputs/missing_values.png")
    else:
        summary.append("\nNo missing values were found in the selected dataset.")

    # 2. Target distribution
    if target is not None:
        plt.figure(figsize=(7, 5))
        sns.countplot(data=df, x=target)
        plt.title(f"Distribution of {target}")
        plt.xlabel(target)
        plt.ylabel("Number of records")
        plt.tight_layout()
        plt.savefig(OUTPUT_DIR / "target_distribution.png")
        plt.close()
        summary.append(f"\nTarget column detected: {target}")
        summary.append("Target distribution chart: outputs/target_distribution.png")
    else:
        summary.append(
            "\nTarget column was not detected automatically. "
            "Check your CSV headers and add the correct target name to "
            "TARGET_CANDIDATES in data_analysis.py."
        )

    # 3. Numeric feature correlation heatmap
    numeric_df = df.select_dtypes(include="number")
    if numeric_df.shape[1] >= 2:
        plt.figure(figsize=(11, 8))
        sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm",
                    fmt=".2f", square=False)
        plt.title("Correlation Heatmap of Numeric Features")
        plt.tight_layout()
        plt.savefig(OUTPUT_DIR / "correlation_heatmap.png")
        plt.close()
        summary.append("\nCorrelation heatmap: outputs/correlation_heatmap.png")

    # 4. Histograms for numeric columns
    if not numeric_df.empty:
        numeric_df.hist(figsize=(14, 10), bins=20, edgecolor="black")
        plt.suptitle("Distributions of Numeric Features")
        plt.tight_layout()
        plt.savefig(OUTPUT_DIR / "feature_distributions.png")
        plt.close()
        summary.append("Feature histograms: outputs/feature_distributions.png")

    summary_path = OUTPUT_DIR / "eda_summary.txt"
    summary_path.write_text("\n".join(summary), encoding="utf-8")
    print("\n".join(summary))
    print(f"\nEDA outputs saved in: {OUTPUT_DIR}")

if __name__ == "__main__":
    main()

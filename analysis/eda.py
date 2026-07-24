"""
CodeAlpha Data Analytics Internship - Task 2: Exploratory Data Analysis (EDA)
Project: GitHub Trending Tech Analysis

Explores the scraped trending-repo dataset to answer meaningful questions:
- Which languages dominate GitHub trending right now?
- Which repos are gaining stars fastest?
- Is there a relationship between total stars and forks?
- Are there any data quality issues (missing languages, duplicates)?

Author: Vyankatesh Nilesh Kale
"""

import pandas as pd
import os

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "trending_repos.csv")
REPORT_PATH = os.path.join(os.path.dirname(__file__), "..", "outputs", "eda_summary.txt")


def load_data():
    df = pd.read_csv(DATA_PATH)
    return df


def run_eda(df):
    lines = []

    def log(text=""):
        print(text)
        lines.append(str(text))

    log("=" * 60)
    log("GITHUB TRENDING TECH ANALYSIS - EDA REPORT")
    log("=" * 60)

    # 1. Dataset overview
    log(f"\nTotal rows scraped: {len(df)}")
    log(f"Columns: {list(df.columns)}")
    log(f"\nMissing values per column:\n{df.isnull().sum()}")

    # 2. Data quality checks
    duplicate_repos = df.duplicated(subset=["repo_name", "time_range"]).sum()
    log(f"\nDuplicate (repo_name, time_range) rows: {duplicate_repos}")

    unknown_lang = (df["language"] == "Unknown").sum()
    log(f"Repos with no listed language: {unknown_lang} ({unknown_lang/len(df)*100:.1f}%)")

    # 3. Language popularity
    log("\n--- Most Frequent Languages Among Trending Repos ---")
    lang_counts = df["language"].value_counts()
    log(lang_counts.head(10))

    # 4. Stars/forks statistics
    log("\n--- Star & Fork Statistics (overall) ---")
    log(df[["total_stars", "total_forks", "stars_in_period"]].describe())

    # 5. Top repos by stars gained in period (momentum)
    log("\n--- Top 5 Fastest-Growing Repos (by stars_in_period) ---")
    top_growth = df.sort_values("stars_in_period", ascending=False).head(5)
    log(top_growth[["repo_name", "language", "time_range", "stars_in_period"]])

    # 6. Correlation between stars and forks
    corr = df["total_stars"].corr(df["total_forks"])
    log(f"\nCorrelation (total_stars vs total_forks): {corr:.3f}")

    # 7. Language dominance by time range
    log("\n--- Top Language Per Time Range ---")
    for tr in df["time_range"].unique():
        subset = df[df["time_range"] == tr]
        top_lang = subset["language"].value_counts().idxmax()
        log(f"{tr}: {top_lang} ({subset['language'].value_counts().max()} repos)")

    os.makedirs(os.path.dirname(REPORT_PATH), exist_ok=True)
    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"\nFull EDA report saved to {REPORT_PATH}")


if __name__ == "__main__":
    df = load_data()
    run_eda(df)

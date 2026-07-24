"""
CodeAlpha Data Analytics Internship - Task 3: Data Visualization
Project: GitHub Trending Tech Analysis

Turns the scraped + explored dataset into a set of clean, professional,
shareable charts:
  1. Language popularity (which languages dominate trending repos)
  2. Top 10 fastest-growing repos (stars gained in period)
  3. Total stars vs forks scatter (with language coloring)
  4. Language dominance across daily / weekly / monthly

All charts are saved as high-res PNGs in outputs/ - ready to drop straight
into a LinkedIn post or carousel.

Author: Vyankatesh Nilesh Kale
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "trending_repos.csv")
OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "outputs")

# ---- Visual style: clean, dark, professional (GitHub-inspired palette) ----
sns.set_theme(style="darkgrid")
plt.rcParams.update({
    "figure.facecolor": "#0d1117",
    "axes.facecolor": "#161b22",
    "axes.edgecolor": "#30363d",
    "axes.labelcolor": "#c9d1d9",
    "text.color": "#c9d1d9",
    "xtick.color": "#8b949e",
    "ytick.color": "#8b949e",
    "grid.color": "#21262d",
    "font.size": 11,
    "figure.dpi": 150,
})
ACCENT = "#58a6ff"   # GitHub blue
ACCENT2 = "#3fb950"  # GitHub green
PALETTE = ["#58a6ff", "#3fb950", "#f78166", "#d29922", "#bc8cff", "#39c5cf", "#f85149"]


def load_data():
    return pd.read_csv(DATA_PATH)


def chart_language_popularity(df):
    top_langs = df["language"].value_counts().head(8)

    fig, ax = plt.subplots(figsize=(9, 5.5))
    bars = ax.barh(top_langs.index[::-1], top_langs.values[::-1], color=ACCENT)
    ax.bar_label(bars, padding=4, color="#c9d1d9", fontsize=10)
    ax.set_title("Which Languages Dominate GitHub Trending Right Now?",
                 fontsize=14, fontweight="bold", pad=15, color="white")
    ax.set_xlabel("Number of Trending Repositories")
    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "1_language_popularity.png"), facecolor=fig.get_facecolor())
    plt.close(fig)


def chart_top_growth(df):
    top10 = df.sort_values("stars_in_period", ascending=False).drop_duplicates("repo_name").head(10)

    fig, ax = plt.subplots(figsize=(9, 6))
    bars = ax.barh(top10["repo_name"][::-1], top10["stars_in_period"][::-1], color=ACCENT2)
    ax.bar_label(bars, padding=4, color="#c9d1d9", fontsize=9)
    ax.set_title("Top 10 Fastest-Growing Repos (Stars Gained)",
                 fontsize=14, fontweight="bold", pad=15, color="white")
    ax.set_xlabel("Stars Gained in Period")
    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "2_top_growth.png"), facecolor=fig.get_facecolor())
    plt.close(fig)


def chart_stars_vs_forks(df):
    top_langs = df["language"].value_counts().head(6).index
    plot_df = df[df["language"].isin(top_langs)]

    fig, ax = plt.subplots(figsize=(9, 6))
    sns.scatterplot(
        data=plot_df, x="total_stars", y="total_forks", hue="language",
        palette=PALETTE, s=110, alpha=0.85, edgecolor="white", linewidth=0.4, ax=ax
    )
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_title("Stars vs Forks Across Trending Repos (log scale)",
                 fontsize=14, fontweight="bold", pad=15, color="white")
    ax.set_xlabel("Total Stars (log)")
    ax.set_ylabel("Total Forks (log)")
    legend = ax.legend(title="Language", loc="upper left", frameon=False)
    plt.setp(legend.get_texts(), color="#c9d1d9")
    plt.setp(legend.get_title(), color="#c9d1d9")
    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "3_stars_vs_forks.png"), facecolor=fig.get_facecolor())
    plt.close(fig)


def chart_language_by_timerange(df):
    pivot = (
        df.groupby(["time_range", "language"]).size()
        .reset_index(name="count")
    )
    top_langs = df["language"].value_counts().head(5).index
    pivot = pivot[pivot["language"].isin(top_langs)]
    pivot_wide = pivot.pivot(index="language", columns="time_range", values="count").fillna(0)
    pivot_wide = pivot_wide[["daily", "weekly", "monthly"]]

    fig, ax = plt.subplots(figsize=(9, 5.5))
    pivot_wide.plot(kind="bar", ax=ax, color=PALETTE[:3], width=0.7)
    ax.set_title("Top Languages: Daily vs Weekly vs Monthly Trending",
                 fontsize=14, fontweight="bold", pad=15, color="white")
    ax.set_ylabel("Number of Repos")
    ax.set_xlabel("")
    plt.xticks(rotation=0)
    legend = ax.legend(title="Time Range", frameon=False)
    plt.setp(legend.get_texts(), color="#c9d1d9")
    plt.setp(legend.get_title(), color="#c9d1d9")
    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "4_language_by_timerange.png"), facecolor=fig.get_facecolor())
    plt.close(fig)


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    df = load_data()

    chart_language_popularity(df)
    chart_top_growth(df)
    chart_stars_vs_forks(df)
    chart_language_by_timerange(df)

    print(f"4 charts saved to {OUT_DIR}/")
    print("  1_language_popularity.png")
    print("  2_top_growth.png")
    print("  3_stars_vs_forks.png")
    print("  4_language_by_timerange.png")


if __name__ == "__main__":
    main()

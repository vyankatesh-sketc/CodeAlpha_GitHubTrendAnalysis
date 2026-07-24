"""
CodeAlpha Data Analytics Internship - Task 1: Web Scraping
Project: GitHub Trending Tech Analysis

Scrapes GitHub's public Trending page (https://github.com/trending) across
multiple time ranges (daily / weekly / monthly) to build a dataset of the
hottest repositories on GitHub right now, including language, stars, forks,
and stars-gained-in-period.

No login/auth required - github.com/trending is a public page.

Author: Vyankatesh Nilesh Kale
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import os
import re

BASE_URL = "https://github.com/trending"
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}

# GitHub trending supports since=daily|weekly|monthly
TIME_RANGES = ["daily", "weekly", "monthly"]


def parse_int(text):
    """Convert '7,215' or '2,162 stars today' style strings into an int."""
    if not text:
        return 0
    digits = re.sub(r"[^\d]", "", text)
    return int(digits) if digits else 0


def scrape_trending(since="daily"):
    """Scrape one trending page (all languages) for a given time range."""
    params = {"since": since}
    response = requests.get(BASE_URL, headers=HEADERS, params=params, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    rows = soup.select("article.Box-row")

    records = []
    for row in rows:
        # Repo name (owner/repo)
        name_tag = row.select_one("h2.h3 a")
        repo_name = name_tag["href"].strip("/") if name_tag else None

        # Description
        desc_tag = row.select_one("p")
        description = desc_tag.get_text(strip=True) if desc_tag else ""

        # Primary language
        lang_tag = row.select_one('span[itemprop="programmingLanguage"]')
        language = lang_tag.get_text(strip=True) if lang_tag else "Unknown"

        # Stars & forks (two Link--muted anchors: stargazers, forks)
        muted_links = row.select("a.Link--muted")
        stars = parse_int(muted_links[0].get_text(strip=True)) if len(muted_links) > 0 else 0
        forks = parse_int(muted_links[1].get_text(strip=True)) if len(muted_links) > 1 else 0

        # Stars gained during this period (e.g. "2,162 stars today")
        period_tag = row.select_one("span.d-inline-block.float-sm-right")
        stars_in_period = parse_int(period_tag.get_text(strip=True)) if period_tag else 0

        records.append({
            "repo_name": repo_name,
            "description": description,
            "language": language,
            "total_stars": stars,
            "total_forks": forks,
            "stars_in_period": stars_in_period,
            "time_range": since,
        })

    return records


def main():
    all_records = []
    for time_range in TIME_RANGES:
        print(f"Scraping GitHub Trending ({time_range})...")
        records = scrape_trending(since=time_range)
        print(f"  -> Found {len(records)} repos")
        all_records.extend(records)
        time.sleep(2)  # be polite to GitHub's servers

    df = pd.DataFrame(all_records)

    out_dir = os.path.join(os.path.dirname(__file__), "..", "data")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "trending_repos.csv")
    df.to_csv(out_path, index=False)

    print(f"\nSaved {len(df)} total rows to {out_path}")
    print(df.head(10))


if __name__ == "__main__":
    main()

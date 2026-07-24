# GitHub Trending Tech Analysis
**CodeAlpha Data Analytics Internship — July 2026 Batch**

An end-to-end data analytics pipeline that scrapes, explores, and visualizes
what's actually trending on GitHub right now — covering 3 of the internship's
4 tasks in one connected project:

1. **Web Scraping** — pulls live data from `github.com/trending`
2. **Exploratory Data Analysis** — uncovers language trends, growth leaders, correlations
3. **Data Visualization** — turns findings into clean, shareable charts

## Project Structure
```
CodeAlpha_GitHubTrendAnalysis/
├── scraper/
│   └── scrape_trending.py      # Task 1: Web Scraping
├── analysis/
│   └── eda.py                  # Task 2: EDA
├── visualization/
│   └── dashboard.py            # Task 3: Data Visualization
├── data/
│   └── trending_repos.csv      # scraped dataset (generated)
├── outputs/
│   ├── eda_summary.txt         # generated EDA report
│   └── *.png                   # generated charts
└── README.md
```

## How to Run (in VS Code)

1. Open this folder in VS Code (`File → Open Folder`).
2. Open a terminal (`` Ctrl+` ``) and install dependencies:
   ```bash
   pip install requests beautifulsoup4 pandas matplotlib seaborn
   ```
3. Run the pipeline in order:
   ```bash
   python scraper/scrape_trending.py
   python analysis/eda.py
   python visualization/dashboard.py
   ```
4. Check `data/trending_repos.csv`, `outputs/eda_summary.txt`, and the 4 PNG
   charts in `outputs/`.

No API keys or login required — the scraper hits GitHub's public trending
page directly.

## Key Insights (from the last run)

- **TypeScript and Python** together account for over half of all trending
  repositories right now.
- The correlation between total stars and total forks is **0.97** — highly
  trending repos are almost always heavily forked too.
- **Rust** dominates *daily* trending, while **TypeScript** leads on the
  *monthly* view — a sign of what's hype vs. what has staying power.

## Suggested LinkedIn Post

> 🔍 I scraped, analyzed, and visualized what's trending on GitHub right now
> — as part of my Data Analytics internship @CodeAlpha.
>
> Built a full pipeline: web scraping → EDA → visualization, all in Python.
>
> A few things that stood out:
> → TypeScript & Python dominate GitHub trending overall
> → Stars and forks are almost perfectly correlated (0.97)
> → Rust spikes on daily trending, but TypeScript wins long-term (monthly)
>
> Swipe through the charts 👇
>
> #CodeAlpha #DataAnalytics #Python #GitHub #Internship #DataVisualization

Post the 4 chart PNGs as a carousel/swipe post — carousels get noticeably
more reach and saves than single images.

## Submission Checklist (CodeAlpha)
- [ ] Push this repo to GitHub as `CodeAlpha_GitHubTrendAnalysis`
- [ ] Record a short video walking through the code + charts
- [ ] Post video + charts on LinkedIn, tagging @CodeAlpha
- [ ] Submit GitHub repo link via the WhatsApp submission form
- [ ] Deadline: **August 20, 2026**

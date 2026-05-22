# 📊 Social Media Analytics Dashboard for Podcast Growth

A data-driven analytics project to evaluate social media performance and audience engagement for podcast content across multiple platforms.

## 🎯 Project Overview

This project analyzes social media performance metrics to help podcasters understand:
- Which **content formats** drive the most engagement
- Which **platforms** deliver the best results
- **Optimal posting times** for maximum reach
- **High-engagement themes** that resonate with the audience
- **Monthly growth trends** in reach, engagement, and followers

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Core analysis and automation |
| Pandas | Data manipulation & aggregation |
| Matplotlib | Chart creation |
| Seaborn | Statistical visualizations |
| Excel (openpyxl) | Export-ready data |

## 📁 Project Structure

```
1_social_media_analytics/
│
├── generate_data.py        # Synthetic dataset generator (500 posts)
├── analysis.py             # Main analysis script → charts + report
├── requirements.txt        # Python dependencies
├── social_media_data.csv   # Auto-generated dataset (after running)
├── summary_report.txt      # Auto-generated insights report
│
└── charts/                 # Output charts (auto-created)
    ├── 01_content_format_performance.png
    ├── 02_platform_comparison.png
    ├── 03_optimal_posting_times.png
    ├── 04_theme_engagement.png
    ├── 05_monthly_growth_trends.png
    └── 06_watch_time_distribution.png
```

## 🚀 How to Run

### Step 1 — Clone and navigate
```bash
git clone https://github.com/YOUR_USERNAME/social-media-analytics.git
cd social-media-analytics
```

### Step 2 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 3 — Run the full analysis
```bash
python analysis.py
```

> ✅ This will auto-generate the dataset, produce all 6 charts in `./charts/`, and write `summary_report.txt`.

### Optional — Generate data separately
```bash
python generate_data.py
```

## 📊 Metrics Analyzed

| Metric | Description |
|--------|------------|
| Reach | Total unique accounts who saw the post |
| Likes | Post likes/reactions |
| Shares | Reshares and reposts |
| Comments | Audience comments |
| Watch Time (min) | Video content watch duration |
| Engagement Rate | (Likes+Shares+Comments)/Reach × 100 |
| New Followers | Followers gained per post |

## 📈 Sample Insights Generated

- **Best Content Format**: Highest average engagement rate
- **Best Platform**: Top channel for audience interaction  
- **Optimal Posting Time**: Day + hour with peak engagement
- **Top Theme**: Content theme driving most interactions
- **Monthly Growth**: Trend analysis across all KPIs

## 🔗 Power BI Dashboard

Import `social_media_data.csv` into Power BI Desktop:
1. **Get Data** → CSV → select `social_media_data.csv`
2. Use **slicers** for Platform, Content Format, Theme, Month
3. Build KPI cards for Total Reach, Avg Engagement Rate, New Followers
4. Create heatmap for posting time optimization

## 📌 Key Findings

See `summary_report.txt` after running the analysis for:
- Actionable content strategy recommendations
- Platform investment priorities
- Posting schedule optimization

---
*Dataset is synthetically generated for portfolio demonstration purposes.*

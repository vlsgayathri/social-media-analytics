"""
Social Media Analytics Dashboard for Podcast Growth
=====================================================
Run: python analysis.py
Outputs: charts in /charts/ folder + summary_report.txt
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import seaborn as sns
import os
from generate_data import gen_data

# ── Setup ──────────────────────────────────────────────────────────────────────
os.makedirs('charts', exist_ok=True)
sns.set_theme(style='darkgrid', palette='muted')
PALETTE = sns.color_palette("Set2", 10)

# ── Load / Generate Data ───────────────────────────────────────────────────────
if not os.path.exists('social_media_data.csv'):
    df = gen_data()
else:
    df = pd.read_csv('social_media_data.csv')

df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.to_period('M').astype(str)
df['Week'] = df['Date'].dt.isocalendar().week

print(f"\n{'='*55}")
print("  SOCIAL MEDIA ANALYTICS — PODCAST GROWTH REPORT")
print(f"{'='*55}")
print(f"  Total Posts Analysed : {len(df):,}")
print(f"  Date Range           : {df['Date'].min().date()} → {df['Date'].max().date()}")
print(f"  Platforms            : {', '.join(df['Platform'].unique())}")
print(f"{'='*55}\n")

# ── KPIs ───────────────────────────────────────────────────────────────────────
total_reach       = df['Reach'].sum()
total_likes       = df['Likes'].sum()
total_shares      = df['Shares'].sum()
total_comments    = df['Comments'].sum()
avg_eng_rate      = df['Engagement_Rate'].mean()
total_followers   = df['New_Followers'].sum()

print("📊 KEY PERFORMANCE INDICATORS")
print(f"   Total Reach        : {total_reach:>12,}")
print(f"   Total Likes        : {total_likes:>12,}")
print(f"   Total Shares       : {total_shares:>12,}")
print(f"   Total Comments     : {total_comments:>12,}")
print(f"   Avg Engagement Rate: {avg_eng_rate:>11.2f}%")
print(f"   New Followers Gained:{total_followers:>11,}")

# ── Analysis 1 : Engagement by Content Format ─────────────────────────────────
fmt_stats = (df.groupby('Content_Format')
               .agg(Avg_Engagement=('Engagement_Rate', 'mean'),
                    Total_Reach=('Reach', 'sum'),
                    Post_Count=('Date', 'count'))
               .sort_values('Avg_Engagement', ascending=False))

print("\n📌 BEST-PERFORMING CONTENT FORMATS (by Avg Engagement Rate)")
print(fmt_stats.to_string())

fig, axes = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle('Content Format Performance', fontsize=15, fontweight='bold')

fmt_stats['Avg_Engagement'].sort_values().plot(kind='barh', ax=axes[0], color=PALETTE[:len(fmt_stats)])
axes[0].set_xlabel('Avg Engagement Rate (%)')
axes[0].set_title('Avg Engagement by Format')

fmt_stats['Total_Reach'].sort_values().plot(kind='barh', ax=axes[1], color=PALETTE[:len(fmt_stats)])
axes[1].set_xlabel('Total Reach')
axes[1].set_title('Total Reach by Format')

plt.tight_layout()
plt.savefig('charts/01_content_format_performance.png', dpi=150)
plt.close()

# ── Analysis 2 : Platform Comparison ──────────────────────────────────────────
plat_stats = (df.groupby('Platform')
                .agg(Avg_Engagement=('Engagement_Rate', 'mean'),
                     Total_Reach=('Reach', 'sum'),
                     Avg_Followers=('New_Followers', 'mean'))
                .sort_values('Avg_Engagement', ascending=False))

print("\n📌 PLATFORM COMPARISON")
print(plat_stats.to_string())

fig, axes = plt.subplots(1, 3, figsize=(16, 5))
fig.suptitle('Platform Performance Comparison', fontsize=15, fontweight='bold')
colors = PALETTE[:len(plat_stats)]

plat_stats['Avg_Engagement'].plot(kind='bar', ax=axes[0], color=colors, rot=30)
axes[0].set_title('Avg Engagement Rate (%)')
axes[0].set_ylabel('%')

plat_stats['Total_Reach'].plot(kind='bar', ax=axes[1], color=colors, rot=30)
axes[1].set_title('Total Reach')

plat_stats['Avg_Followers'].plot(kind='bar', ax=axes[2], color=colors, rot=30)
axes[2].set_title('Avg New Followers per Post')

plt.tight_layout()
plt.savefig('charts/02_platform_comparison.png', dpi=150)
plt.close()

# ── Analysis 3 : Optimal Posting Time ─────────────────────────────────────────
day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
heatmap_data = (df.groupby(['Day_of_Week', 'Post_Hour'])['Engagement_Rate']
                  .mean()
                  .unstack(fill_value=0))
heatmap_data = heatmap_data.reindex([d for d in day_order if d in heatmap_data.index])

fig, ax = plt.subplots(figsize=(14, 6))
sns.heatmap(heatmap_data, cmap='YlOrRd', annot=True, fmt='.1f',
            linewidths=0.5, ax=ax, cbar_kws={'label': 'Avg Engagement Rate (%)'})
ax.set_title('Optimal Posting Times — Engagement Rate Heatmap', fontsize=14, fontweight='bold')
ax.set_xlabel('Hour of Day')
ax.set_ylabel('Day of Week')
plt.tight_layout()
plt.savefig('charts/03_optimal_posting_times.png', dpi=150)
plt.close()

best_day_hour = df.groupby(['Day_of_Week', 'Post_Hour'])['Engagement_Rate'].mean().idxmax()
print(f"\n📌 OPTIMAL POSTING TIME: {best_day_hour[0]} at {best_day_hour[1]}:00")

# ── Analysis 4 : High-Engagement Themes ───────────────────────────────────────
theme_stats = (df.groupby('Theme')
                 .agg(Avg_Engagement=('Engagement_Rate', 'mean'),
                      Total_Reach=('Reach', 'sum'),
                      Avg_Followers=('New_Followers', 'mean'))
                 .sort_values('Avg_Engagement', ascending=False))

print("\n📌 HIGH-ENGAGEMENT THEMES")
print(theme_stats.to_string())

fig, ax = plt.subplots(figsize=(12, 6))
theme_stats['Avg_Engagement'].sort_values(ascending=True).plot(
    kind='barh', ax=ax, color=sns.color_palette("flare", len(theme_stats)))
ax.set_title('Theme Performance — Avg Engagement Rate', fontsize=14, fontweight='bold')
ax.set_xlabel('Avg Engagement Rate (%)')
for bar in ax.patches:
    ax.text(bar.get_width() + 0.05, bar.get_y() + bar.get_height() / 2,
            f'{bar.get_width():.2f}%', va='center', fontsize=9)
plt.tight_layout()
plt.savefig('charts/04_theme_engagement.png', dpi=150)
plt.close()

# ── Analysis 5 : Monthly Growth Trend ─────────────────────────────────────────
monthly = (df.groupby('Month')
             .agg(Total_Reach=('Reach', 'sum'),
                  Avg_Engagement=('Engagement_Rate', 'mean'),
                  New_Followers=('New_Followers', 'sum'))
             .reset_index())

fig, axes = plt.subplots(3, 1, figsize=(14, 10), sharex=True)
fig.suptitle('Monthly Growth Trends', fontsize=15, fontweight='bold')

axes[0].plot(monthly['Month'], monthly['Total_Reach'], marker='o', color='steelblue')
axes[0].fill_between(range(len(monthly)), monthly['Total_Reach'], alpha=0.2, color='steelblue')
axes[0].set_ylabel('Total Reach')
axes[0].set_title('Monthly Reach')

axes[1].plot(monthly['Month'], monthly['Avg_Engagement'], marker='s', color='darkorange')
axes[1].set_ylabel('Avg Engagement (%)')
axes[1].set_title('Monthly Avg Engagement Rate')

axes[2].bar(range(len(monthly)), monthly['New_Followers'], color='mediumseagreen')
axes[2].set_ylabel('New Followers')
axes[2].set_title('Monthly New Followers Gained')
axes[2].set_xticks(range(len(monthly)))
axes[2].set_xticklabels(monthly['Month'], rotation=45, ha='right')

plt.tight_layout()
plt.savefig('charts/05_monthly_growth_trends.png', dpi=150)
plt.close()

# ── Analysis 6 : Watch Time for Video Formats ─────────────────────────────────
video_df = df[df['Watch_Time_Min'] > 0]
fig, ax = plt.subplots(figsize=(10, 5))
sns.boxplot(data=video_df, x='Content_Format', y='Watch_Time_Min',
            palette='Set3', ax=ax)
ax.set_title('Watch Time Distribution by Video Format', fontsize=14, fontweight='bold')
ax.set_ylabel('Watch Time (minutes)')
plt.tight_layout()
plt.savefig('charts/06_watch_time_distribution.png', dpi=150)
plt.close()

# ── Summary Report ─────────────────────────────────────────────────────────────
top_format  = fmt_stats['Avg_Engagement'].idxmax()
top_platform = plat_stats['Avg_Engagement'].idxmax()
top_theme   = theme_stats['Avg_Engagement'].idxmax()

report = f"""
SOCIAL MEDIA ANALYTICS — SUMMARY REPORT
=========================================
Generated: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M')}

KPIs
----
Total Reach        : {total_reach:,}
Total Likes        : {total_likes:,}
Total Shares       : {total_shares:,}
Total Comments     : {total_comments:,}
Avg Engagement Rate: {avg_eng_rate:.2f}%
New Followers Gained: {total_followers:,}

ACTIONABLE INSIGHTS
-------------------
✅ Best Content Format  : {top_format}  (Avg Engagement: {fmt_stats.loc[top_format,'Avg_Engagement']:.2f}%)
✅ Best Platform        : {top_platform} (Avg Engagement: {plat_stats.loc[top_platform,'Avg_Engagement']:.2f}%)
✅ Best Theme           : {top_theme}
✅ Optimal Posting Time : {best_day_hour[0]} at {best_day_hour[1]}:00

RECOMMENDATIONS
---------------
1. Prioritise {top_format} content — highest average engagement.
2. Invest more in {top_platform} — best platform for audience engagement.
3. Create more '{top_theme}' themed posts — resonates most with audience.
4. Schedule posts on {best_day_hour[0]}s at {best_day_hour[1]}:00 for peak reach.
5. Track watch time monthly to optimise video length strategy.

Charts saved to: ./charts/
"""

with open('summary_report.txt', 'w') as f:
    f.write(report)

print(report)
print("✅ All charts saved to ./charts/")
print("✅ summary_report.txt written")

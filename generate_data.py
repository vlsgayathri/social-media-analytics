import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

random.seed(42)
np.random.seed(42)

platforms = ['Instagram', 'YouTube', 'Twitter', 'LinkedIn', 'Facebook']
content_formats = ['Reel/Short', 'Carousel', 'Static Image', 'Long Video', 'Story', 'Text Post']
themes = ['Guest Interview', 'Solo Episode Highlight', 'Tips & Tricks', 'Behind the Scenes',
          'Q&A Session', 'Episode Teaser', 'Fan Spotlight', 'Industry News']
days_of_week = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']


def gen_data(n=500):
    rows = []
    base_date = datetime(2023, 1, 1)
    for _ in range(n):
        platform = random.choice(platforms)
        fmt = random.choice(content_formats)
        theme = random.choice(themes)
        post_day = random.choice(days_of_week)
        date = base_date + timedelta(days=random.randint(0, 364))
        hour = random.choice([7, 8, 9, 12, 13, 17, 18, 19, 20, 21])

        reach = int(np.random.lognormal(8, 1.2))
        likes = int(reach * random.uniform(0.03, 0.15))
        shares = int(reach * random.uniform(0.005, 0.04))
        comments = int(reach * random.uniform(0.002, 0.03))
        watch_time = round(random.uniform(0.5, 12.0), 2) if fmt in ['Reel/Short', 'Long Video'] else 0.0
        eng_rate = round((likes + shares + comments) / max(reach, 1) * 100, 2)
        new_followers = int(eng_rate * random.uniform(0.5, 3.0))

        rows.append([date.strftime('%Y-%m-%d'), platform, fmt, theme, post_day, hour,
                     reach, likes, shares, comments, watch_time, eng_rate, new_followers])

    df = pd.DataFrame(rows, columns=[
        'Date', 'Platform', 'Content_Format', 'Theme', 'Day_of_Week', 'Post_Hour',
        'Reach', 'Likes', 'Shares', 'Comments', 'Watch_Time_Min', 'Engagement_Rate', 'New_Followers'
    ])
    df.to_csv('social_media_data.csv', index=False)
    print(f"Generated {len(df)} rows -> social_media_data.csv")
    return df


if __name__ == '__main__':
    gen_data()

import pandas as pd


def parse_time_to_hours(value):
    if pd.isna(value):
        return pd.NA
    if isinstance(value, str) and ':' in value:
        parts = value.split(':')
        if len(parts) == 2:
            try:
                hours = int(parts[0])
                minutes = int(parts[1])
                return hours + minutes / 60
            except ValueError:
                return pd.NA
    try:
        return float(value)
    except (ValueError, TypeError):
        return pd.NA


df = pd.read_csv('data/social_media_vs_productivity.csv', sep=',')

print(df.shape)
print(df.head())
print(df.info())
print(df.describe())

print(df.isnull().sum())

df['daily_social_media_time'] = df['daily_social_media_time'].fillna(df['daily_social_media_time'].median())

df['perceived_productivity_score'] = df['perceived_productivity_score'].fillna(df['perceived_productivity_score'].median())

df['actual_productivity_score'] = df['actual_productivity_score'].fillna(df['actual_productivity_score'].median())

df['stress_level'] = df['stress_level'].fillna(df['stress_level'].median())

df['sleep_hours'] = df['sleep_hours'].apply(parse_time_to_hours)

df['screen_time_before_sleep'] = df['screen_time_before_sleep'].apply(parse_time_to_hours)

df['work_hours_per_day'] = df['work_hours_per_day'].apply(parse_time_to_hours)

df['sleep_hours'] = df['sleep_hours'].fillna(df['sleep_hours'].median())

df['screen_time_before_sleep'] = df['screen_time_before_sleep'].fillna(df['screen_time_before_sleep'].median())

df['job_satisfaction_score'] = df['job_satisfaction_score'].fillna(df['job_satisfaction_score'].median())

print(df.isnull().sum())

print(df['gender'].value_counts())
print(df['job_type'].value_counts())
print(df['social_platform_preference'].value_counts())

df['daily_social_media_time'] = df['daily_social_media_time'].round(2)
df['work_hours_per_day'] = df['work_hours_per_day'].round(2)
df['perceived_productivity_score'] = df['perceived_productivity_score'].round(2)
df['actual_productivity_score'] = df['actual_productivity_score'].round(2)
df['sleep_hours'] = df['sleep_hours'].round(2)
df['screen_time_before_sleep'] = df['screen_time_before_sleep'].round(2)
df['weekly_offline_hours'] = df['weekly_offline_hours'].round(2)
df['job_satisfaction_score'] = df['job_satisfaction_score'].round(2)

print(df.duplicated().sum())

df = df.drop_duplicates().copy()

df.to_csv('data/social_media_vs_productivity_clean.csv', index=False)
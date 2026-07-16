import pandas as pd 

df = pd.read_csv('social_media_vs_productivity.csv', sep=',')

print(df.shape)
print(df.head())
print(df.info())
print(df.describe())

print(df.isnull().sum())

df['daily_social_media_time'] = df['daily_social_media_time'].fillna(df['daily_social_media_time'].mean())

df['perceived_productivity_score'] = df['perceived_productivity_score'].fillna(df['perceived_productivity_score'].mean())

df['actual_productivity_score'] = df['actual_productivity_score'].fillna(df['actual_productivity_score'].mean())

df['stress_level'] = df['stress_level'].fillna(df['stress_level'].mean())

df['sleep_hours'] = df['sleep_hours'].fillna(df['sleep_hours'].mean())

df['screen_time_before_sleep'] = df['screen_time_before_sleep'].fillna(df['screen_time_before_sleep'].mean())

df['job_satisfaction_score'] = df['job_satisfaction_score'].fillna(df['job_satisfaction_score'].mean())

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

df['work_hours_per_day'] = (df['work_hours_per_day'].astype(int)).astype(str).str.zfill(2) + ':' + ((df['work_hours_per_day'] % 1 * 60).round(0).astype(int)).astype(str).str.zfill(2)
df['sleep_hours'] = (df['sleep_hours'].astype(int)).astype(str).str.zfill(2) + ':' + ((df['sleep_hours'] % 1 * 60).round(0).astype(int)).astype(str).str.zfill(2)
df['screen_time_before_sleep'] = (df['screen_time_before_sleep'].astype(int)).astype(str).str.zfill(2) + ':' + ((df['screen_time_before_sleep'] % 1 * 60).round(0).astype(int)).astype(str).str.zfill(2)
df['weekly_offline_hours'] = (df['weekly_offline_hours'].astype(int)).astype(str).str.zfill(2) + ':' + ((df['weekly_offline_hours'] % 1 * 60).round(0).astype(int)).astype(str).str.zfill(2)

print(df.duplicated().sum())

df = df.drop_duplicates().copy()

df.to_csv("social_media_vs_productivity_clean.csv", index=False)
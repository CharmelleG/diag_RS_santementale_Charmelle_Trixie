import pandas as pd
import numpy as np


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

print("Shape initial :", df.shape)
print(df.head())
print(df.describe())
print(df.isna().sum())
print(df.duplicated())

df['daily_social_media_time'] = df['daily_social_media_time'].fillna(df['daily_social_media_time'].median())
df['perceived_productivity_score'] = df['perceived_productivity_score'].fillna(df['perceived_productivity_score'].median())
df['actual_productivity_score'] = df['actual_productivity_score'].fillna(df['actual_productivity_score'].median())
df['stress_level'] = df['stress_level'].fillna(df['stress_level'].median())

df['sleep_hours'] = df['sleep_hours'].apply(parse_time_to_hours)
df['screen_time_before_sleep'] = df['screen_time_before_sleep'].apply(parse_time_to_hours)
df['work_hours_per_day'] = df['work_hours_per_day'].apply(parse_time_to_hours)

df['sleep_hours'] = pd.to_numeric(df['sleep_hours'], errors='coerce')
df['screen_time_before_sleep'] = pd.to_numeric(df['screen_time_before_sleep'], errors='coerce')
df['work_hours_per_day'] = pd.to_numeric(df['work_hours_per_day'], errors='coerce')

df['sleep_hours'] = df['sleep_hours'].fillna(df['sleep_hours'].median())
df['screen_time_before_sleep'] = df['screen_time_before_sleep'].fillna(df['screen_time_before_sleep'].median())
df['job_satisfaction_score'] = df['job_satisfaction_score'].fillna(df['job_satisfaction_score'].median())

# SELECTION ET NETTOYAGE DES COLONNES NUMERIQUES VIA IQR (SANS ERREUR)
num_cols = [
    'daily_social_media_time', 'work_hours_per_day', 'stress_level', 
    'sleep_hours', 'screen_time_before_sleep', 'actual_productivity_score', 
    'job_satisfaction_score', 'weekly_offline_hours'
]

for col in num_cols:
    if col in df.columns:
        # Calcul des quartiles en ignorant les valeurs manquantes temporaires
        q_data = df[col].dropna()
        if not q_data.empty:
            Q1 = q_data.quantile(0.25)
            Q3 = q_data.quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR
            # Application du filtre uniquement si les bornes sont valides
            df = df[(df[col] >= lower_bound) & (df[col] <= upper_bound)]

print("Shape après filtrage des valeurs aberrantes (IQR) :", df.shape)

df['daily_social_media_time'] = df['daily_social_media_time'].round(2)
df['work_hours_per_day'] = df['work_hours_per_day'].round(2)
df['perceived_productivity_score'] = df['perceived_productivity_score'].round(2)
df['actual_productivity_score'] = df['actual_productivity_score'].round(2)
df['sleep_hours'] = df['sleep_hours'].round(2)
df['screen_time_before_sleep'] = df['screen_time_before_sleep'].round(2)
df['weekly_offline_hours'] = df['weekly_offline_hours'].round(2)
df['job_satisfaction_score'] = df['job_satisfaction_score'].round(2)

df = df.drop_duplicates().copy()

df.to_csv('data/social_media_vs_productivity_clean.csv', index=False)
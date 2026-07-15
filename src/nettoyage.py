import pandas as pd

df = pd.read_csv("data/social_media_vs_productivity.csv", sep=",")
print(df.head())
print(df.shape)
print(df.info())
print(df.describe())
print(df.isna().sum())
print(f"Nombre de doublons : {df.duplicated().sum()}")

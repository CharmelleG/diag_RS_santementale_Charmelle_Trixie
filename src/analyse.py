import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# Configuration du style de nos graphiques
sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

df = pd.read_csv("data/social_media_vs_productivity_clean.csv")

print(df.head())
print(df.shape)
print(df.isna().sum())


# 1 - STATISTIQUES DESCRIPTIVES GLOBALES
print(f"Nombre total de personnes sondées : {len(df)}")
print(f"Age moyen de la population : {df['age'].mean():.1f} ans")
print(f"Temps de travail journalier moyen : {df['work_hours_per_day'].mean():.2f} heures")
print(f"Moyenne du temps d'écran sur les RS par jour : {df['daily_social_media_time'].mean():.2f} heures")
print(f"Niveau de stress moyen de 0 à 10 : {df['stress_level'].mean():.2f} /10")
print(f"Moyenne de sommeil par nuit : {df['sleep_hours'].mean():.2f} heures")
print(f"Moyenne de temps passés sur l'écran avant le coucher : {df['screen_time_before_sleep'].mean():.2f} heures")
print(f"Score de productivité réelle percu : {df['actual_productivity_score'].mean():.2f} /10")
print(f"Moyenne de satisfaction au travail : {df['job_satisfaction_score'].mean():.2f} /10")


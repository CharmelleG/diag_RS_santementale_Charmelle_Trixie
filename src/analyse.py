import pandas as pd
import numpy as np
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

# Heatmap de corrélation pour déterminer l’impact général
plt.figure(figsize=(10, 8))
colonnes_cibles = [
    "daily_social_media_time",
    "actual_productivity_score",
    "perceived_productivity_score",
    "stress_level",
    "sleep_hours",
    "screen_time_before_sleep",
    "job_satisfaction_score",
    "weekly_offline_hours",
    "breaks_during_work",
    "coffee_consumption_per_day"
]
correlation_subset = df[colonnes_cibles].corr()

sns.heatmap(
    correlation_subset,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5,
    vmin=-1,
    vmax=1
)
plt.title("Matrice de corrélation des indicateurs de vie et de travail", fontsize=14, pad=15)
plt.tight_layout()
plt.savefig("Matrice de corrélation.png")

sns.scatterplot(data=df, x="daily_social_media_time", y="actual_productivity_score")


# COMPARAISON PAR TRANCHE D'AGE vs TEMPS D'ECRAN
df["age_group"] = pd.cut(df["age"], bins=[0, 25, 40, 60, 100], labels=["18-25", "26-40", "41-60", "61+"])
plt.figure(figsize=(10, 6))
sns.boxplot(data=df, x="age_group", y="daily_social_media_time")
plt.title("Temps de navigation sur les réseaux sociaux par tranche d'âge", fontsize=14)
plt.xlabel("Tranche d'âge")
plt.ylabel("Temps de navigation (heures)")
plt.tight_layout()
plt.savefig("daily_social_media_time_by_age_group.png")

# APPLICATION UTILISEES PAR TANCHE D'AGE
plt.figure(figsize=(12, 6))
sns.countplot(data=df, x="social_platform_preference", hue="age_group")
plt.title("Préférence des plateformes sociales par tranche d'âge", fontsize=14)
plt.xlabel("Plateforme sociale")
plt.ylabel("Nombre d'utilisateurs")
plt.legend(title="Tranche d'âge")
plt.tight_layout()
plt.savefig("social_platform_preference_by_age_group.png")


# TEMPS D'ECRAN vs PRODUCTIVITE REELLE
job_type_analyse = df.groupby("job_type")[["daily_social_media_time", "actual_productivity_score"]].mean().reset_index()

# Graphique : temps d'écran et productivité par type de métier
job_type_melted = pd.melt(
    job_type_analyse,
    id_vars="job_type",
    value_vars=["daily_social_media_time", "actual_productivity_score"],
    var_name="Indicateur",
    value_name="Valeur moyenne"
)

job_type_melted["Indicateur"] = job_type_melted["Indicateur"].replace({
    "daily_social_media_time": "Temps d'écran moyen (h)",
    "actual_productivity_score": "Score de productivité (/10)"
})

plt.figure(figsize=(12, 6))
sns.barplot(
    data=job_type_melted,
    x="job_type",
    y="Valeur moyenne",
    hue="Indicateur",
    palette="Set2"
)
plt.title("Temps d'écran et productivité par type de métier", fontsize=14)
plt.xlabel("Type de métier")
plt.ylabel("Valeurs moyennes")
plt.legend(title="Indicateurs")
plt.tight_layout()
plt.savefig("daily_social_media_time_and_productivity_by_job_type.png")

# ECRAN vs SANTE MENTALE
print ( "IMPACT DES ECRANS SUR LE SOMMEIL : est-ce que la durée de connexion avant le coucher impacte la durée de sommeil?")
corr_som_ecr = df['screen_time_before_sleep'].corr(df['sleep_hours'])
print(f"Corrélation entre le temps d'écran avant le coucher et la durée de sommeil : {corr_som_ecr:.2f}")

# Score de stress moyen selon qu'on passe plus ou moins de 2 heures sur les réseaux sociaux par jour
df['usage_intense_rs']= df['daily_social_media_time'] > 2
stress_mean = df.groupby('usage_intense_rs')['stress_level'].mean()
print(f"Score de stress moyen pour les utilisateurs intensifs des RS : {stress_mean[True]:.2f}")
print(f"Score de stress moyen pour les utilisateurs non-intensifs des RS : {stress_mean[False]:.2f}")

# graphique : temps d'écran avant le coucher vs heures de sommeil
plt.figure(figsize=(10, 6))
sns.regplot(data=df, x="screen_time_before_sleep", y="sleep_hours", scatter_kws={"s": 50}, line_kws={"color": "red"})
plt.title("Relation entre le temps d'écran avant le coucher et la durée de sommeil", fontsize=14)
plt.xlabel("Temps d'écran avant le coucher (heures)")
plt.ylabel("Durée de sommeil (heures)")
plt.tight_layout()
plt.savefig("screen_time_vs_sleep_hours.png")

# graphique : temps d'écran vs score de stress
plt.figure(figsize=(10, 6))
sns.regplot(data=df, x="daily_social_media_time", y="stress_level", scatter_kws={"s": 50}, line_kws={"color": "red"})
plt.title("Relation entre le temps d'écran avant le coucher et le niveau de stress", fontsize=14)
plt.xlabel("Temps d'écran (heures)")
plt.ylabel("Niveau de stress (0-10)")
plt.tight_layout()
plt.savefig("daily_social_media_time_vs_stress_level.png")

# UTILISATION DES OUTILS DE REGULATIION : "focus"/wellbeing apps

col_wellbeing = "has_digital_wellbeing_enabled"
col_focus = "uses_focus_apps"
if col_wellbeing in df.columns and col_focus in df.columns:
    wellbeing_mean = df.groupby(col_wellbeing)['stress_level'].mean()
    focus_mean = df.groupby(col_focus)['stress_level'].mean()
    print(f"Score de stress moyen pour les utilisateurs d'applications de bien-être : {wellbeing_mean[True]:.2f}")
    print(f"Score de stress moyen pour les non-utilisateurs d'applications de bien-être : {wellbeing_mean[False]:.2f}")
    print(f"Score de stress moyen pour les utilisateurs d'applications de concentration : {focus_mean[True]:.2f}")
    print(f"Score de stress moyen pour les non-utilisateurs d'applications de concentration : {focus_mean[False]:.2f}")

# Graphique : score de stress moyen selon l'utilisation d'applications de bien-être et de concentration
if col_wellbeing in df.columns and col_focus in df.columns:
    stress_mean_df = pd.DataFrame({
        'Type d\'application': ['Bien-être', 'Bien-être', 'Concentration', 'Concentration'],
        'Utilisation': ['Oui', 'Non', 'Oui', 'Non'],
        'Score de stress moyen': [wellbeing_mean[True], wellbeing_mean[False], focus_mean[True], focus_mean[False]]
    })

    plt.figure(figsize=(10, 6))
    sns.barplot(data=stress_mean_df, x='Type d\'application', y='Score de stress moyen', hue='Utilisation')
    plt.title("Score de stress moyen selon l'utilisation d'applications de bien-être et de concentration", fontsize=14)
    plt.xlabel("Type d'application")
    plt.ylabel("Score de stress moyen (0-10)")
    plt.legend(title="Utilisation")
    plt.tight_layout()
    plt.savefig("stress_level_by_app_usage.png")


# ANALYSE DU BURNOUT PAR TYPE DE MÉTIER
if 'days_feeling_burnout_per_month' in df.columns:
    plt.figure(figsize=(12, 6))
    burnout_by_job = df.groupby("job_type")["days_feeling_burnout_per_month"].mean().sort_values(ascending=False).reset_index()

    sns.barplot(
        data=burnout_by_job, 
        x="job_type", 
        y="days_feeling_burnout_per_month", 
        hue="job_type",
        palette="Oranges_r",
        legend=False
    )
    plt.title("Nombre moyen de jours de burnout ressentis par mois selon le métier", fontsize=14)
    plt.xlabel("Type de métier")
    plt.ylabel("Jours de burnout par mois (moyenne)")
    plt.tight_layout()
    plt.savefig("burnout_by_job_type.png")


# COMPARAISON ENTRE CAFÉ ET SOMMEIL
print("\n--- ANALYSE CAFÉ VS SOMMEIL ---")
col_cafe = "coffee_consumption_per_day"
col_sommeil = "sleep_hours"

if col_cafe in df.columns and col_sommeil in df.columns:
    # Calcul de la corrélation
    corr_cafe_sommeil = df[col_cafe].corr(df[col_sommeil])
    print(f"Corrélation entre consommation de café et heures de sommeil : {corr_cafe_sommeil:.2f}")
    
# Graphique : Café vs Sommeil 
    plt.figure(figsize=(10, 6))
    sns.boxplot(
        data=df, 
        x=col_cafe, 
        y=col_sommeil, 
        hue=col_cafe, 
        palette="YlOrBr", 
        legend=False
    )
    plt.title("Relation entre la consommation de café quotidienne et le temps de sommeil", fontsize=14)
    plt.xlabel("Nombre de tasses de café par jour")
    plt.ylabel("Heures de sommeil (h)")
    plt.tight_layout()
    plt.savefig("cafe_vs_sommeil.png")
    

# IMPACT DES NOTIFICATIONS (CONCENTRATION ET CONNEXION)
print("\n--- ANALYSE DES NOTIFICATIONS ---")
col_notifs = "number_of_notifications"
col_connexion = "daily_social_media_time"

col_focus = "uses_focus_app" if "uses_focus_app" in df.columns else ("uses_focus_apps" if "uses_focus_apps" in df.columns else None)

if col_notifs in df.columns:
    # Notifications vs Temps de connexion
    if col_connexion in df.columns:
        corr_notif_connexion = df[col_notifs].corr(df[col_connexion])
        print(f"Corrélation entre notifications et temps d'écran RS : {corr_notif_connexion:.2f}")
        
        plt.figure(figsize=(10, 6))
        sns.regplot(data=df, x=col_notifs, y=col_connexion, scatter_kws={"alpha": 0.3}, line_kws={"color": "red"})
        plt.title("Relation entre le nombre de notifications et le temps d'écran quotidien", fontsize=14)
        plt.xlabel("Nombre de notifications par jour")
        plt.ylabel("Temps passé sur les RS (heures)")
        plt.tight_layout()
        plt.savefig("notifications_vs_temps_connexion.png")
        
    # Notifications vs Applications de Concentration
    if col_focus:
        notifs_by_focus = df.groupby(col_focus)[col_notifs].mean()
        print(f"Notifications moyennes pour les utilisateurs d'app de focus : {notifs_by_focus.get(True, 0):.1f}")
        print(f"Notifications moyennes pour les non-utilisateurs : {notifs_by_focus.get(False, 0):.1f}")
        
        labels_focus = notifs_by_focus.index.map({True: 'Oui', False: 'Non'})
        plt.figure(figsize=(8, 6))
        sns.barplot(
            x=labels_focus, 
            y=notifs_by_focus.values, 
            hue=labels_focus, 
            palette="Set2", 
            legend=False
        )
        plt.title("Nombre moyen de notifications reçues selon l'usage d'applications de concentration", fontsize=12)
        plt.xlabel("Utilise une application de concentration ?")
        plt.ylabel("Nombre moyen de notifications par jour")
        plt.tight_layout()
        plt.savefig("notifications_vs_concentration_apps.png")
        
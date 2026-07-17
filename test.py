import os
import sqlite3
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "sante_travail.db")
CSV_PATH = os.path.join(BASE_DIR, "data", "social_media_vs_productivity_clean.csv")

conn = sqlite3.connect(DB_PATH)

# Activer le support des clés étrangères dans SQLite
conn.execute("PRAGMA foreign_keys = ON;")

df = pd.read_csv(CSV_PATH)

rename_map = {
    "age": "Age",
    "gender": "Gender",
    "job_type": "job_type",
    "daily_social_media_time": "daily_social_media_time",
    "social_platform_preference": "social_platform",
    "number_of_notifications": "number_of_notifications",
    "work_hours_per_day": "work_hours_per_day",
    "perceived_productivity_score": "perceived_productivity",
    "actual_productivity_score": "actual_productivity",
    "stress_level": "stress_level",
    "sleep_hours": "sleep_hours",
    "screen_time_before_sleep": "screen_time_before_sleep",
    "breaks_during_work": "breaks_during_work",
    "uses_focus_apps": "uses_focus_apps",
    "has_digital_wellbeing_enabled": "has_digital_wellbeing_apps",
    "coffee_consumption_per_day": "coffee_consumption",
    "days_feeling_burnout_per_month": "days_feeling_burnout",
    "weekly_offline_hours": "weekly_offline_hours",
    "job_satisfaction_score": "job_satisfaction_score",
}

df = df.rename(columns=rename_map)
df.insert(0, "id", range(1, len(df) + 1))

for col in ["uses_focus_apps", "has_digital_wellbeing_apps"]:
    if col in df.columns:
        df[col] = df[col].astype(str).str.strip().str.lower().map({"yes": 1, "no": 0, "1": 1, "0": 0})

# Suppression dans l'ordre pour éviter les conflits de clés étrangères
conn.execute("DROP TABLE IF EXISTS Productivity")
conn.execute("DROP TABLE IF EXISTS Individu")
conn.execute("DROP TABLE IF EXISTS Platform")
conn.execute("DROP TABLE IF EXISTS Job_Type")

# Création des tables avec les relations intégrées
conn.execute("CREATE TABLE Job_Type (Job_id INTEGER PRIMARY KEY AUTOINCREMENT, Job_Type TEXT NOT NULL UNIQUE)")
conn.execute("CREATE TABLE Platform (Platform_id INTEGER PRIMARY KEY AUTOINCREMENT, social_platform TEXT NOT NULL UNIQUE)")

conn.execute("""
CREATE TABLE Individu (
    id INTEGER PRIMARY KEY, 
    Age REAL, 
    Gender TEXT, 
    Job_id INTEGER, 
    Platform_id INTEGER,
    FOREIGN KEY (Job_id) REFERENCES Job_Type(Job_id) ON DELETE SET NULL,
    FOREIGN KEY (Platform_id) REFERENCES Platform(Platform_id) ON DELETE SET NULL
)
""")

conn.execute("""
CREATE TABLE Productivity (
    Productivity_id INTEGER PRIMARY KEY,
    daily_social_media_time REAL,
    number_of_notifications INTEGER,
    work_hours_per_day REAL,
    perceived_productivity REAL,
    actual_productivity REAL,
    stress_level REAL,
    sleep_hours REAL,
    screen_time_before_sleep REAL,
    breaks_during_work INTEGER,
    uses_focus_apps INTEGER,
    has_digital_wellbeing_apps INTEGER,
    coffee_consumption REAL,
    days_feeling_burnout INTEGER,
    weekly_offline_hours REAL,
    job_satisfaction_score REAL,
    FOREIGN KEY (Productivity_id) REFERENCES Individu(id) ON DELETE CASCADE
)
""")

job_df = pd.DataFrame({"Job_Type": df["job_type"].dropna().astype(str).unique()})
platform_df = pd.DataFrame({"social_platform": df["social_platform"].dropna().astype(str).unique()})

job_df.to_sql("Job_Type", con=conn, if_exists="append", index=False)
platform_df.to_sql("Platform", con=conn, if_exists="append", index=False)

jobs_db = pd.read_sql_query("SELECT * FROM Job_Type", conn)
platforms_db = pd.read_sql_query("SELECT * FROM Platform", conn)

job_map = dict(zip(jobs_db["Job_Type"], jobs_db["Job_id"]))
platform_map = dict(zip(platforms_db["social_platform"], platforms_db["Platform_id"]))

individu_df = pd.DataFrame({
    "id": df["id"],
    "Age": df["Age"],
    "Gender": df["Gender"],
    "Job_id": df["job_type"].map(job_map),
    "Platform_id": df["social_platform"].map(platform_map),
})
individu_df.to_sql("Individu", con=conn, if_exists="append", index=False)

# Nettoyage du doublon involontaire sur perceived_productivity
productivity_df = pd.DataFrame({
    "Productivity_id": df["id"],
    "daily_social_media_time": df["daily_social_media_time"],
    "number_of_notifications": df["number_of_notifications"],
    "work_hours_per_day": df["work_hours_per_day"],
    "perceived_productivity": df["perceived_productivity"],
    "actual_productivity": df["actual_productivity"],
    "stress_level": df["stress_level"],
    "sleep_hours": df["sleep_hours"],
    "screen_time_before_sleep": df["screen_time_before_sleep"],
    "breaks_during_work": df["breaks_during_work"],
    "uses_focus_apps": df["uses_focus_apps"],
    "has_digital_wellbeing_apps": df["has_digital_wellbeing_apps"],
    "coffee_consumption": df["coffee_consumption"],
    "days_feeling_burnout": df["days_feeling_burnout"],
    "weekly_offline_hours": df["weekly_offline_hours"],
    "job_satisfaction_score": df["job_satisfaction_score"],
})
productivity_df.to_sql("Productivity", con=conn, if_exists="append", index=False)

conn.commit()
conn.close()

print(f"Toutes les tables ont été recréées avec leurs relations et alimentées dans : {DB_PATH}")
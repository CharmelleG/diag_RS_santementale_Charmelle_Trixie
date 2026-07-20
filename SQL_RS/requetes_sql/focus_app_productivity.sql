-- REQUÊTE : corrélation bien-être numérique (impact des applications de focus)
-- Objectif : comparer les profils utilisant ou non des applications de concentration.
SELECT 
    CASE 
        WHEN prod.uses_focus_apps = 1 THEN 'Avec App Focus'
        ELSE 'Sans App Focus'
    END AS accompagnement_numerique,
    COUNT(*) AS nombre_profils,
    ROUND(AVG(prod.stress_level), 2) AS niveau_stress_moyen,
    ROUND(AVG(prod.days_feeling_burnout_per_month), 2) AS jours_burnout_moyen,
    ROUND(AVG(prod.actual_productivity_score), 2) AS productivite_reelle_moyenne
FROM Productivity prod
GROUP BY prod.uses_focus_apps;
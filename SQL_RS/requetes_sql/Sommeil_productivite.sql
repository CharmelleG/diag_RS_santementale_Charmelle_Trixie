-- REQUÊTE : impact du temps d'écran sur la productivité
-- Objectif : analyser si une forte exposition quotidienne aux réseaux sociaux
-- est mathématiquement corrélée à une baisse de la productivité réelle.
SELECT
    CASE 
        WHEN daily_social_media_time < 2 THEN 'Moins de 2 h'
        WHEN daily_social_media_time BETWEEN 2 AND 4 THEN '2 à 4 h'
        WHEN daily_social_media_time BETWEEN 4 AND 6 THEN '4 à 6 h'
        ELSE 'Plus de 6 h'
    END AS tranche_temps_reseaux,
    ROUND(AVG(actual_productivity_score), 2) AS productivite_reelle_moyenne,
    COUNT(Productivity_id) AS nombre_employes
FROM Productivity
GROUP BY tranche_temps_reseaux
ORDER BY AVG(daily_social_media_time);

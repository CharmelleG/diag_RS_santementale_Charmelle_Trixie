--  REQUÊTE : analyse des usages par secteur professionnel
-- Objectif : identifier quels secteurs cumulent le plus grand temps d'écran et mesurer l'impact sur la satisfaction globale au travail.
SELECT 
    j.Job_Type AS profession,
    COUNT(*) AS effectif_echantillon,
    ROUND(AVG(prod.daily_social_media_time), 2) AS temps_moyen_RS_heures,
    ROUND(AVG(prod.job_satisfaction_score), 2) AS score_satisfaction_moyen
FROM Productivity prod
JOIN Individu i ON prod.Productivity_id = i.id
JOIN Job_Type j ON i.Job_id = j.Job_id
GROUP BY j.Job_Type
ORDER BY temps_moyen_RS_heures DESC;
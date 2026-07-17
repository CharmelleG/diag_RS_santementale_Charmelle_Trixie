-- REQUÊTE : vue d'ensemble filtrée avec JOINTURES (identification des profils à risque)
SELECT 
    i.id AS profil_id,
    i.age AS Age,
    i.gender AS Gender,
    j.Job_Type AS profession,
    p.Social_Platform AS plateforme_principale,
    prod.stress_level AS niveau_stress,
    prod.days_feeling_burnout_per_month AS jours_burnout_mensuel
FROM Individu i
JOIN Job_Type j ON i.Job_id = j.Job_id
JOIN Platform p ON i.Platform_id = p.Platform_id
JOIN Productivity prod ON i.id = prod.Productivity_id
WHERE prod.days_feeling_burnout_per_month > 10
ORDER BY prod.days_feeling_burnout_per_month DESC;
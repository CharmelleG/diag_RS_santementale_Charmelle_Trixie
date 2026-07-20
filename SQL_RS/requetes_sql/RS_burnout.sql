-- REQUÊTE : vue d'ensemble filtrée avec jointures
-- Objectif : Identifier et cartographier les profils socioprofessionnels les plus exposés 
-- aux risques psycho-sociaux en ciblant les individus souffrant d'un niveau de burnout 
-- critique (plus de 10 jours par mois), afin d'analyser les corrélations avec leur secteur
-- d'activité et leur plateforme de prédilection.
SELECT 
    i.id AS profil_id,
    i.Age,
    i.Gender,
    j.Job_Type AS profession,
    p.social_platform AS plateforme_principale,
    prod.stress_level AS niveau_stress,
    prod.days_feeling_burnout_per_month AS jours_burnout_mensuel
FROM Individu i
JOIN Job_Type j ON i.Job_id = j.Job_id
JOIN Platform p ON i.Platform_id = p.Platform_id
JOIN Productivity prod ON i.id = prod.Productivity_id
WHERE prod.days_feeling_burnout_per_month > 10
ORDER BY prod.days_feeling_burnout_per_month DESC;
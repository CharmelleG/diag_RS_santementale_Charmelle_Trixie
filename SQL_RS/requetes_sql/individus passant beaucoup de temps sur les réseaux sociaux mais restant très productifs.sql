 --- : Requête :Nombre de personnes ayant une productivité égal ou plus de 7 avec une utilisation des Réseaux Sociaux de 
 --- plus de 5 heures sur une echantillons d'environ 29000 individus

SELECT COUNT(*) as nb_individus
FROM productivity
WHERE daily_social_media_time > 5
  AND actual_productivity_score >= 7

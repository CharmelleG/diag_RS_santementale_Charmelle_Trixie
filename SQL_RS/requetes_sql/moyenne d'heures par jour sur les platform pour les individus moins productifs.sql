--- Requête : Moyenne d'heure par jour sur les Reseaux Sociaux chez les personnes ayant une productivité de moins ou égal a 7
SELECT avg(daily_social_media_time) AS total_heures
FROM Productivity
WHERE actual_productivity_score <= 7;

--- Requête : Productivité moyenne de chaque métier
SELECT
    j.Job_Type,
    AVG(p.actual_productivity_score) AS productivite_moyenne
FROM Productivity p
JOIN Individu i
    ON p.Productivity_id = i.id
JOIN Job_Type j
    ON i.Job_id = j.Job_id
GROUP BY j.Job_Type;

## Breaf 11 : Impact des RS sur la oproductivité et le bien-être au travail

Ce projet de diagnostic pré-ML étudie la relation entre l'usage des outils numériques, la productivité et la santé mentale des actifs (18-65 ans) pour la SG. Nous nettoyons avec Pandas et structurons un dataset de 30 000 utilisateurs afin de révéler les facteurs clés qui déclenchent le burnout et nuisent à la productivité.

# Contexte Métier

**Client** : La Direction des RH de la SG

**Problématique** : Dans quelle mesure l'hyperconnexion et l'exposition aux notifications numériques altèrent-elles la productivité réelle des actifs et favorisent-elles le burnout ? Comment ce diagnostic peut-il aider les entreprises à concevoir des politiques de prévention à la détox digitale ?

**Source dataset** : https://www.kaggle.com/datasets/mahdimashayekhi/social-media-vs-productivity

# Structure du Projet

* `analyse.py` : Script d'analyse exploratoire et de visualisation.
* `nettoyage.py` : Pipeline de nettoyage du dataset brut.
* `requirements.txt` : Dépendances du projet.
* `plan_repartition.md` : Organisation et rôles au sein du binôme.
* `suivi.md` : Journal de bord et arbitrages du projet.

## Etape 2 - Stratégie et exécution du nettoyage (sur le CSV brut)

Nous avons choisi de conserver toutes les colonnes, car elles pouvaient toutes apporter des informations utiles pour répondre à la problématique.

La décision la plus discutable concernait le traitement des valeurs manquantes. Nous les avons remplacées par la moyenne afin de conserver toutes les observations. Cependant, la moyenne est sensible aux valeurs extrêmes et peut donc biaiser les résultats. Nous avons envisagé d'utiliser les valeurs précédentes, mais cette méthode n'était pas adaptée puisque chaque ligne correspond à un individu différent. La médiane aurait été un meilleur choix, car elle est moins influencée par les valeurs extrêmes et aurait permis d'obtenir un diagnostic plus fiable.

Nous avons également arrondi les valeurs numériques à deux décimales afin d'améliorer la lisibilité, sans impact significatif sur les analyses. En revanche, nous avons choisi de conserver les heures sous forme décimale plutôt que de les convertir au format HH:MM, afin de préserver leur utilisation pour les calculs statistiques (moyennes, corrélations, régressions).

Enfin, concernant les valeurs aberrantes, nous pensions au départ qu'il n'y en avait pas après une inspection visuelle des données. Cependant, les premières analyses ont montré que certaines valeurs extrêmes pouvaient influencer les résultats. Nous avons donc décidé de les détecter et de les supprimer à l'aide de la méthode de l'IQR (Interquartile Range). Cette méthode, basée sur les quartiles, est plus robuste que les approches utilisant la moyenne et l'écart-type. Elle permet de limiter l'influence des valeurs extrêmes et d'obtenir des analyses statistiques et des modèles plus fiables.


## Analyse Exploratoire & Limites du Dataset

### 1. Analyse des résultats & problématique métier
La problématique initiale visait à mesurer l'impact de l'exposition aux écrans sur la productivité et la santé mentale (sommeil, stress, burnout). 

Après application d'un pipeline complet de nettoyage (filtrage des valeurs aberrantes par la méthode IQR, suppression des doublons, formatage des types, conversions des minutes), les croisements de variables révèlent les résultats suivants :

* **Absence d'impact des écrans sur la santé :** Le temps d'écran quotidien n'a aucune influence sur la durée du sommeil. La tendance reste plate à 6,5 heures de sommeil en moyenne, peu importe l'exposition. Il en va de même pour le niveau de stress.
* **Uniformité des profils professionnels :** Qu'il s'agisse de la productivité moyenne (~5/10) ou du sentiment de burnout (16 jours/mois), les scores sont strictement identiques d'un métier à un autre (Finance, IT, Santé, Éducation, Sans-emploi, Étudiant).
* **Neutralité des outils de régulation :** L'usage d'applications de concentration ou de bien-être ne montre aucune réduction mesurable du stress moyen, qui reste figé à 5,5/10 dans tous les groupes. De même, recevoir de nombreuses notifications quotidiennes n'influence pas l'adoption de ces outils.
* **Le seul signal réel (La perception) :** Seule la productivité réelle montre une forte cohérence avec la productivité perçue (corrélation de 0,90) et la satisfaction au travail (corrélation de 0.81).

### 2. Posture Critique & Reformulation de la Problématique

Bien que notre démarche réponde directement à la problématique posée, l'analyse exploratoire nous amène à formuler une conclusion critique sur le jeu de données lui-même. 

Plusieurs résultats statistiques nous amènent à déduire que ce dataset est artificiel (synthétique) et généré de façon aléatoire, sans reproduire de réels comportements humains :

1. **Les corrélations nulles sur des facteurs physiologiques :** La caféine n'a aucune influence sur le sommeil (corrélation de 0.01), et le nombre de notifications n'est pas lié au temps passé en ligne.

2. **La distribution symétrique parfaite :** Le nuage de points comparant le temps d'écran et les notifications montre une répartition géométrique parfaite centrée autour de 60 notifications/jour. Dans la réalité, le temps d'écran et les notifications reçues vont de pair : plus on est sur nos écrans, plus on génère d'interactions et de notifications. Dans notre dataset, nous observons des aberrations physiques : des profils qui ne passent pas une seule minute sur les réseaux reçoivent pourtant 80 notifications par jour.

### Conclusion
Notre analyse répond à la problématique en démontrant qu'il n'existe aucun lien mesurable entre l'exposition numérique et la dégradation de la santé mentale ou de la productivité dans ce jeu de données. Nous allons quand même appliquer nos modèles de Machine Learning dessus pour voir si des algorithmes plus complexes (non-linéaires) arrivent à déceler des relations cachées que de simples corrélations n'ont pas pu voir.

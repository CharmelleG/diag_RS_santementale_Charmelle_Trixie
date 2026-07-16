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

# Etape 2 - Stratégie et exécution du nettoyage (sur le CSV brut)

Nous avons choisi de conserver toutes les colonnes, car elles pouvaient toutes apporter des informations utiles pour répondre à la problématique.

La décision la plus discutable concernait le traitement des valeurs manquantes. Nous les avons remplacées par la moyenne afin de conserver toutes les observations. Cependant, la moyenne est sensible aux valeurs extrêmes et peut donc biaiser les résultats. Nous avons envisagé d'utiliser les valeurs précédentes, mais cette méthode n'était pas adaptée puisque chaque ligne correspond à un individu différent. La médiane aurait été un meilleur choix, car elle est moins influencée par les valeurs extrêmes et aurait permis d'obtenir un diagnostic plus fiable.

Nous avons également arrondi les valeurs numériques à deux décimales afin d'améliorer la lisibilité, sans impact significatif sur les analyses. En revanche, nous avons choisi de conserver les heures sous forme décimale plutôt que de les convertir au format HH:MM, afin de préserver leur utilisation pour les calculs statistiques (moyennes, corrélations, régressions).

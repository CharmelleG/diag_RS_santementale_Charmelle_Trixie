## Breaf 11 : Impact des RS sur la oproductivité et le bien-être au travail

Ce projet de diagnostic pré-ML étudie la relation entre l'usage des outils numériques, la productivité et la santé mentale des actifs (18-65 ans) pour Numeris Conseil. Nous nettoyons avec Pandas et structurons un dataset de 30 000 utilisateurs afin de révéler les facteurs clés qui déclenchent le burnout et nuisent à la productivité.

# Contexte Métier

**Client** : La Direction des RH de Numeris Conseil 
[text](../../../AppData/Roaming/DBeaverData/workspace6/General/Scripts/requetes_sql)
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

* **Absence d'impact des écrans sur la santé :** le temps d'écran quotidien n'a aucune influence sur la durée du sommeil. La tendance reste plate à 6,5 heures de sommeil en moyenne, peu importe l'exposition. Il en va de même pour le niveau de stress.

* **Uniformité des profils professionnels :** qu'il s'agisse de la productivité moyenne (~5/10) ou du sentiment de burnout (16 jours/mois), les scores sont strictement identiques d'un métier à un autre (Finance, IT, Santé, Éducation, Sans-emploi, Étudiant).
* **Neutralité des outils de régulation :** L'usage d'applications de concentration ou de bien-être ne montre aucune réduction mesurable du stress moyen, qui reste figé à 5,5/10 dans tous les groupes. De même, recevoir de nombreuses notifications quotidiennes n'influence pas l'adoption de ces outils.

* **Le seul signal réel (La perception) :** seule la productivité réelle montre une forte cohérence avec la productivité perçue (corrélation de 0,90) et la satisfaction au travail (corrélation de 0.81).

## 2. Posture Critique & Reformulation de la Problématique

**De l'imaginaire collectif à la réalité des données**

Au lancement de ce projet, notre démarche était guidée par une intuition forte: l'idée que l'usage intensif des réseaux sociaux dégrade notre santé mentale, notre sommeil et augmente notre consommation de café, avec des disparités selon l'âge ou le métier. Nous étions persuadées que les chiffres nous donneraient raison.

Toutefois, l'analyse exploratoire a révélé une surprise majeure : les données contredisent totalement ces réalités biologiques et sociologiques attendues.

Face à ce décalage, nous avons adopté une posture critique. Plutôt que de forcer les données à confirmer nos biais, nous avons choisi de pivoter. Une reformulation de notre problématique s'est donc imposée :

**Formulation Initiale du Projet** :  Dans quelle mesure l'hyperconnexion et l'exposition aux notifications numériques altèrent-elles la productivité réelle des actifs et favorisent-elles le burnout ? Comment ce diagnostic peut-il aider les entreprises à concevoir des politiques de prévention à la détox digitale ? 

**Nouvelle formulation**: Dans quelle mesure les données d'un dataset peuvent-elles contredire l'imaginaire collectif et les réalités biologiques ? Ce décalage est-il le reflet d'une résilience humaine insoupçonnée, ou la preuve technique d'un jeu de données synthétique et déconnecté des comportements réels ?

**Les Faits & Constats Statistiques**
Initialement, nous voulions conserver l’intégralité des données. Face aux premiers résultats aberrants, nous avons changé de stratégie en restreignant le jeu de données à des plages réalistes : entre 3 et 10 heures de sommeil et 8 heures maximum de temps d'écran par jour.

Malgré ce nettoyage ciblé, le constat reste identique et confirme les limites du dataset :

**Rupture des lois physiologiques**: la consommation de caféine n’a aucun impact sur le sommeil (corrélation de 0,01), et le stress est totalement indépendant du temps d'écran.

**Distribution artificielle des notifications** : au lieu d'augmenter avec le temps d'écran, les notifications forment une courbe symétrique parfaite bloquée autour de 60 par jour. On y trouve même des profils impossibles (0 minute d'écran pour 80 notifications).

L'échec du nettoyage à faire émerger des tendances logiques valide scientifiquement notre hypothèse : ce dataset est purement synthétique.

**Arbitrage du Cabinet Conseil**

**Situation** : impossibilité de prouver un lien de cause à effet entre les réseaux sociaux et la santé mentale avec ces données.

**Décision** : pivot de la mission vers un audit critique de la qualité de la donnée.

**Justification**: notre rôle d'analystes est d'alerter le client sur le fait que ses données terrain sont artificielles, plutôt que de les forcer à dire ce qu'il veut entendre.

**Conclusion & Crash Test Machine Learning**
L'analyse exploratoire prouve qu'il n'existe aucun lien linéaire mesurable dans ce jeu de données.

**Pourquoi continuer vers le Machine Learning ?**
Nous allons utiliser ce dataset comme un crash test. L'objectif sera de vérifier si des algorithmes avancés non-linéaires parviennent à détecter des micro-relations et des patterns complexes cachés là où les statistiques traditionnelles ne voient que du bruit aléatoire.


## Questions d'analyses SQL
**Justification du choix du schéma relationnel : modèle en étoile**
Initialement, toutes les informations étaient écrites sur une seule ligne pour chaque personne. Avec ce schéma, on a séparé les informations dans plusieurs petits tableaux. C'est beaucoup plus simple à manipuler pour trois raisons :

***Pouréviter les répétitions*** : Au lieu d'écrire 500 fois "RH" ou "Instagram" en toutes lettres dans la base de données, on l'écrit une seule fois dans un tableau dédié. On le relie à l'ID de l'invidu concerné. La base de données est beaucoup plus légère et prend moins de place.

***Garantir l'ntégrité des données*** : Pour faciliter les modifications, si on veut corriger le nom d'un métier (par exemple, transformer "Data Analyst" en "Analyste de données"), on change la ligne une seule fois dans le tableau des métiers. l'action se fait en une seule manipulation dans la table dédiée. Cela supprime les risques d'incohérence et les fautes de frappe sur des milliers de profils.

***Modularité des requêtes*** : modèle permet de ne charger en mémoire que les données nécessaires. L'analyse des tranches de temps d'écran s'exécute par exemple de manière isolée sur la table Productivity, sans avoir à mobiliser inutilement les données d'identité des individus.

**Arguments en faveur du maintien d'une table unique**
Bien que le modèle relationnel soit plus rigoureux, le choix de conserver une table unique aurait pu se justifier par les arguments suivants :

***Suppression du coût des jointures*** : Les opérations de JOIN sont complexes et nécessitent beaucoup ressources de calcul. Sur des volumes des milliers de données, une table unique évite ces liaisons et permet des lectures directes et rapides.

***Adéquation avec les outils de Data Science et de Business Intelligence*** : Les bibliothèques d'analyse (comme Pandas en Python) ou les logiciels de dashboarding (Power BI, Tableau) consomment nativement des fichiers plats. Garder une table unique évite d'avoir à ré-assembler les dimensions via SQL avant d'alimenter les visualisations.

***Simplicité et rapidité de mise en œuvre*** : Pour un jeu de données de taille restreinte, la création des clés étrangères et la configuration des contraintes via l'interface graphique représentent une charge de travail qui dépasse parfois le gain réel d'espace de stockage.

**Analyse et hiérarchisation des requêtes**

Nos requêtes se divisent en deux catégories bien distinctes : les analyses indispensables au diagnostic et les analyses secondaires de contexte.

***Les requêtes indispensables au diagnostic (Cœur du sujet)*** : Ce sont les requêtes opérationnelles, celles qui permettent de comprendre le problème et de proposer des plans d'action ciblés.

****La corrélation bien-être numérique (impact des applications de focus)**** :C'est la plus importante pour l'aide à la décision. En comparant le stress et la productivité selon l'utilisation ou non d'outils de concentration, elle permet de valider scientifiquement si les solutions de bien-être numérique fonctionnent. Elle dicte directement les recommandations RH.

****La vue d'ensemble filtrée sur les profils à risque**** : Elle sert de système d'alerte. En isolant uniquement les individus en situation de crise absolue (plus de 10 jours de burnout par mois), elle cartographie précisément les populations en souffrance (âge, sexe, métier, plateforme) pour permettre des interventions managériales urgentes.

****La productivité moyenne par métier**** : Indispensable pour la segmentation de l'entreprise. C'est elle qui met en valeur l'utilité de notre schéma relationnel puisqu'elle fusionne trois tables (Productivity, Individu et Job_Type) pour identifier précisément quels secteurs d'activité affichent les baisses de performance les plus critiques.

***Les requêtes secondaires*** : Ce sont des requêtes utiles pour introduire le sujet ou apporter des nuances, mais elles ne permettent pas de poser un diagnostic d'action direct.

****L'analyse des usages généraux par secteur professionnel****: Elle permet de dresser un panorama global en montrant qui passe le plus de temps sur les écrans (comme le secteur IT). Cependant, elle reste en surface car elle mesure une satisfaction générale plutôt que des indicateurs de détresse psychologique profonde.

****L'impact du temps d'écran par tranches**** : Cette requête montre que la productivité reste quasiment identique pour tous les profils, balayant ainsi l'idée reçue qu'une forte exposition aux écrans ferait chuter les performances. Elle met en évidence que le temps quotidien passé sur les réseaux sociaux n'est pas un facteur déterminant pour expliquer les variations de productivité dans l'échantillon.

****Le nombre de personnes très productives malgré plus de 5h d'écrans**** : Elle est intéressante pour chercher les "exceptions" (ceux qui résistent très bien à la surexposition numérique), mais elle ne donne pas une tendance générale exploitable pour la majorité des salariés.

**Conclusion**: Contrairement aux idées reçues, l'analyse croisée des données révèle que le burnout et les baisses de productivité ne sont pas mathématiquement corrélés à la surexposition numérique ou au temps d'écran quotidien. L'ensemble des requêtes démontre ainsi que la détresse psychologique dépend de facteurs bien plus complexes que le simple usage des réseaux sociaux, invitant à chercher d'autres leviers pour expliquer les risques psycho-sociaux.


## Question d'analyse pilotage de mission

L'arbitrage sur lequel nous avons le plus hésité concernait le choix de conserver ou non notre Dataset. Lors de nos analyses exploratoires réalisées avec Python, nous nous sommes rendu compte que les résultats obtenus ne permettaient pas de répondre clairement à notre problématique initiale. Par exemple, nous n'avons pas observé de différences significatives de productivité selon les différentes heures d'utilisation des réseaux sociaux.

Nous avons donc envisagé de changer de Dataset. Cependant, après avoir échangé avec notre formatrice, celle-ci nous a confirmé que cette situation était normale et que d'autres groupes rencontraient les mêmes difficultés. Nous avons donc décidé de conserver notre Dataset, mais de modifier notre problématique afin qu'elle soit en adéquation avec les résultats observés. Ce choix nous a permis de maintenir un travail cohérent tout en nous appuyant sur les données disponibles.
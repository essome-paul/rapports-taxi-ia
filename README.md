# rapports-taxi-ia
## Le problème 

  Le gérant d'une petite flotte de taxis la dirige à distance, depuis un autre pays. Il reçoit chaque fin de semaine des photos des rapports manuscrits établis par les chauffeurs des voitures. Il a du mal à suivre les entrées et les sorties de sa petite entreprise à la fin du mois. 

## La solution 

  Une application qui analyse de façon autonome l'ensemble des images qu'il a reçues au cours d'un mois, et qui ensuite renvoie directement dans un fichier Google Sheets un bilan de synthèse sur les entrées et les sorties de son entreprise. 

## Fonctionnement de l'application 

  1. Le gérant charge dans l'application les photos des rapports hebdomadaires manuscrits et précise le mois considéré.
  2. Gemini, l'IA de Google intégrée dans l'application, lit l'ensemble des données présentes sur chacune des images entrées. 
  3. Elle renvoie un rapport mensuel donnant un récapitulatif sur les entrées (recette mensuelle), les sorties (les dépenses mensuelles et leurs catégories) et des données annexes (le nombre de jours de  travail des chauffeurs).
  4. Elle consigne ensuite ces données dans un fichier Google Sheets.

## Feuille de route 

- [x] Palier 0 : Présentation du projet.
- [x] Palier 1 : Bilan calculé depuis le fichier JSON.
- [x] Palier 2 : Tests automatiques.
![Tests](https://github.com/essome-paul/rapports-taxi-ia/actions/workflows/tests.yml/badge.svg)
- [ ] Palier 3 : Écriture dans Google Sheets.
- [ ] Palier 4 : Lecture de la photo par Gemini.
- [ ] Palier 5 : Interface Streamlit.
- [ ] Palier 6 : Mesure de la fiabilité. 

# Mesures de la vision

Indicateurs P3 du tableau des indicateurs (rapport final, chapitre 5). Objectifs fixés avant la mesure : exigences EX-03 et EX-15 (23/09/2026), budget d'erreur de EX-01 (objectif final du 01/12/2026).

| N° | Indicateur | Objectif | Fichier de données | Résultat | Nature |
|---|---|---|---|---|---|
| 4 | Latence de la vision, capture → résultat | < 100 ms, ≥ 10 images/s | `latence.csv` | à mesurer | mesuré |
| 5 | Taux de détection de l'ArUco | ≥ 95 % | `detection.csv` | à mesurer | mesuré |
| 6 | Erreur sur l'écart mesuré par la vision | ≤ 5 cm à 1,5 m | `ecart.csv` | à mesurer | mesuré |

Une ligne par mesure dans chaque CSV. Colonnes communes : `date`, `operateur`, `commit` (version testée), `calibration` (dossier utilisé), puis les colonnes propres à la mesure (voir `docs/protocoles.md`).

Vidéos et images : sur le Drive, lien ici.

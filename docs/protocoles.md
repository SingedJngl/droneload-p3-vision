# Protocoles d'essai de la vision

Écrits avant les mesures. Un tiers doit pouvoir refaire chaque essai avec ce texte seul. Annexe C du rapport final.

Conditions communes : caméra montée sur le drone, réglages figés du README, calibration du dossier `calibration/` indiquée dans chaque ligne de mesure, version testée = hash du commit.

## Indicateur 4 : latence et cadence

- **Objectif** : < 100 ms de la capture au résultat, ≥ 10 images/s (EX-15).
- **Montage** : drone posé, ArUco 0 dans le champ à 1 m, éclairage de la salle.
- **Procédure** : 1 000 images consécutives. Pour chaque image, horodatage de capture (métadonnée `SensorTimestamp` de Picamera2) et horodatage du résultat. Latence = résultat − capture.
- **Résultat** : médiane et 95e centile de la latence, cadence moyenne. Une ligne dans `mesures/latence.csv`.
- **Acceptation** : médiane et 95e centile < 100 ms, cadence ≥ 10 images/s.

## Indicateur 5 : taux de détection

- **Objectif** : ≥ 95 % (EX-03), aucun faux positif sur l'ID 0.
- **Montage** : ArUco 0 au sol, caméra de 0,3 à 2 m, deux éclairages (salle allumée, lumière réduite).
- **Procédure** : au moins 200 images où le marqueur est entièrement dans le champ, réparties sur les hauteurs et les éclairages. Compter les images où l'ID 0 est détecté, et les détections d'un autre ID ou hors marqueur.
- **Résultat** : une ligne par hauteur et éclairage dans `mesures/detection.csv`. Taux global = détectées / total.
- **Acceptation** : taux ≥ 95 %, 0 faux positif. Avec 200 images, l'incertitude est d'environ ± 3 points : la donner avec le résultat.

## Indicateur 6 : erreur sur l'écart cible-drone

- **Objectif** : ≤ 5 cm à 1,5 m (budget d'erreur de EX-01).
- **Montage** : drone tenu à plat à 0,5, 1,0 et 1,5 m (hauteur caméra-sol au mètre ruban). Repère au sol à la verticale de la caméra (fil à plomb).
- **Procédure** : ArUco 0 décalé de 0, 10, 25 et 50 cm du repère, en X puis en Y, mesuré au mètre ruban. Relever l'écart donné par la vision (moyenne sur 2 s).
- **Résultat** : une ligne par position dans `mesures/ecart.csv`. Erreur = distance entre décalage réel et décalage mesuré.
- **Acceptation** : erreur ≤ 5 cm sur toutes les positions à 1,5 m.

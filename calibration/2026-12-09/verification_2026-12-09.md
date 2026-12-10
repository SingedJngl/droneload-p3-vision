# Vérification de la calibration IMX708 Wide sur le drone (09/12/2026)

Statut : **corrigé, vérifié partiellement**. La calibration est bonne et la distance ArUco est juste à 2 cm près à 1 m. La scène de référence (1,80 m) et la scène des 75 cm ne sont pas encore refaites.

Fichiers :
- `calibration_imx708_2026-12-09.yaml` : copie de `~/calib_imx708_v2/calibration.yaml` sur le Pi.
- `sortie_calibrer_2026-12-09.txt` : sortie complète de `calibrer_camera.py calibrer`.

## Calibration

- Capture : `calibrer_camera.py capturer --dossier ~/calib_imx708_v2`. Mode capteur 2304 × 1296, plein champ, lentille fixe à 0,8 dioptrie, images en 1536 × 864.
- Damier 9 × 6 coins, cases de 34 mm. 15 vues capturées, 14 gardées (`vue_009` rejetée comme aberrante).
- 9 vues inclinées de plus de 20°, 30° au maximum.
- Modèle retenu : `plumb_bob`. Erreur RMS de 0,144 px, validation croisée de 0,156 px.
- fx = 639,5 px à 1536 px de large, soit −2 % par rapport à la fiche (655 px). Champ de 101,1° × 68,8°.
- Couverture de l'image de 42 %. Une fois la caméra montée, les coins de droite sont masqués par le train d'atterrissage et les câbles.

## Mesures de distance

| Scène | Lu par la caméra | Mètre ruban | Écart | Critère | Atteint |
|---|---|---|---|---|---|
| Damier au centre de l'image | 0,943 m | 0,95 m | −0,7 % | ± 1 % | oui |
| Damier à 36° de l'axe | 1,163 m | non relevé | — | ± 1 % | hauteur et distance au sol jugées bonnes à l'œil, chiffres non relevés |
| ArUco à 23° de l'axe, caméra à 0,94 m | 1,021 m | 1,04 m | −1,9 cm | ± 3 cm | oui |

ArUco : `DICT_4X4_50`, ID 1, carré noir de **228 mm** (6 cases de 38 mm). Commande : `vision_aruco.py --calibration ~/calib_imx708_v2/calibration.yaml --taille 0.228 --sans-ecran`. Lecture stable à ± 1 mm sur 40 images. Le ruban part de l'avant de l'objectif ; le centre optique est quelques mm derrière.

Contrôle croisé : la profondeur lue sur l'ArUco (94,0 cm) et celle lue sur le damier (94,4 cm) concordent à 4 mm près. Les deux mesures sont indépendantes. Cela confirme la taille de 228 mm.

## Critères d'acceptation

| Critère | Mesuré | Atteint |
|---|---|---|
| Validation croisée < 0,5 px | 0,156 px | oui |
| fx à ± 10 % de 655 px | 639,5 px (−2 %) | oui |
| Champ horizontal ≈ 102° | 101,1° | oui |
| Au moins 5 vues inclinées de plus de 20° (15 visées) | 9 | minimum oui, objectif non |
| Quatre coins de l'image couverts | 42 % de l'image | **non** |
| Damier à ± 1 % du ruban | −0,7 % | oui |
| ArUco à ± 3 cm de 1,80 m | scène non faite ; −1,9 cm à 1,04 m | **non fait** |

## Causes des erreurs du point 7

- **2,05 m au lieu de 1,80 m** : focale codée en dur pour la Camera Module 3 standard (3386 px au lieu d'environ 1964 px à 4608 px), sans correction de la distorsion, avec l'autofocus continu. Après calibration, la distance est juste à 2 % près. La scène à 1,80 m reste à refaire pour le prouver.
- **16 cm au lieu de 75 cm** : cause probable, la taille du marqueur. « 38 mm » est le côté d'**une case** de l'ArUco de test, pas du marqueur entier (6 × 38 = 228 mm). `--taille 0.038` divise toute distance par 6. Le rapport observé était de 0,21 et non de 0,17 : sans la commande exacte de ce jour-là, ce n'est pas prouvé comme seule cause.

## Reste à faire

1. Scène de référence : caméra à 1,50 m, ArUco au sol à 1 m devant, 1,80 m attendus.
2. Scène des 75 cm, avec `--taille 0.228`.
3. Une capture qui couvre aussi les bords de l'image, si le montage le permet.
4. Tests hors ROS (`pytest` absent du Pi).
5. Faire confirmer par Tom la taille de l'ArUco de test (228 mm, pas 38 mm) et corriger `CLAUDE.md` en conséquence.

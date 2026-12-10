# Calibration du 09/12/2026

Caméra montée sur le drone. Détail complet : `verification_2026-12-09.md`. Sortie brute : `sortie_calibrer_2026-12-09.txt`. Fichier de calibration : `calibration_imx708_2026-12-09.yaml`.

| Grandeur | Valeur | Critère | Atteint |
|---|---|---|---|
| Vues gardées | 14 sur 15 (`vue_009` rejetée) | | |
| Vues inclinées de plus de 20° | 9 (30° au plus) | au moins 5, 15 visées | minimum oui, objectif non |
| Modèle retenu | `plumb_bob` | | |
| Erreur RMS de reprojection | 0,144 px | | |
| Validation croisée | 0,156 px | < 0,5 px | oui |
| fx à 1536 px | 639,5 px, soit −2 % de la fiche (655 px) | ± 10 % | oui |
| Champ H × V | 101,1° × 68,8° | ≈ 102° en H | oui |
| Couverture de l'image | 42 % | quatre coins couverts | non |

Réglages : mode capteur 2304 × 1296 plein champ (ScalerCrop 4608 de large), lentille fixe à 0,8 dioptrie, images en 1536 × 864.

Contrôle de distance du 09/12 : damier à 0,943 m pour 0,95 m au ruban (−0,7 %) ; ArUco ID 1 à 1,021 m pour 1,04 m (−1,9 cm). Suite le 10/12 : `mesures/2026-12-10/`.

Scène de référence (caméra à 1,50 m, ArUco au sol à 1 m devant, 1,80 m attendus) : non faite.

# Calibrations de la caméra

Un sous-dossier par calibration : `AAAA-MM-JJ/` avec `calibration.yaml`, l'image de contrôle brute et redressée, et `notes.md`.

`notes.md` donne : date, opérateur, caméra montée sur le drone ou non, nombre de vues (dont inclinées > 20°), modèle retenu (standard, rationnel, fisheye), erreur de validation croisée (cible < 0,5 px), focale fx comparée à la fiche (≈ 655 px à 1536 px de large), résultat du contrôle de distance (ArUco à 1 m devant, caméra à 1,50 m : attendu 1,80 m ± 3 cm).

Procédure : annexe B du rapport, et `scripts/vision_pi/CLAUDE.md` du dépôt P4.

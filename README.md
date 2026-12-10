# DroneLoad P3 : vision

Dépôt du pôle P3 (vision) de l'équipe ECE Paris, PPE DroneLoad 2026-2027. Il garde le code, les calibrations et les mesures de la vision. Chaque membre de P3 pousse ses propres commits : l'historique montre qui a fait quoi.

## Ce qui est ici, ce qui est ailleurs

| Dans ce dépôt | Dans [droneload-p4-navigation](https://github.com/SingedJngl/droneload-p4-navigation) |
|---|---|
| Programmes de test de la vision sur le Pi 5 (`scripts/`) | Nœud ROS 2 `/vision`, intégré au paquet `droneload_mission` |
| Fichiers de calibration de la caméra (`calibration/`) | Code de calibration `calibration_camera.py` (branche `feat/calibration-camera`) |
| Mesures brutes et résultats des indicateurs P3 (`mesures/`) | Contrat d'interface `docs/interface-vision-mission.md` |
| Protocoles d'essai de la vision (`docs/protocoles.md`) | Machine à états `/mission`, simulation |

Raison du découpage : le nœud `/vision` est lancé avec `/mission` par le même launch file et testé avec lui. Le déplacer à deux jours du rendu casserait l'intégration. Ce dépôt reçoit le travail propre à P3.

## Matériel et réglages figés

- Raspberry Pi 5, Camera Module 3 **Wide** (IMX708, 2,75 mm, 102° × 67°), Picamera2.
- Mode capteur 2304 × 1296 plein champ. Le mode 1536 × 864 natif est recadré au centre : interdit.
- Mise au point fixe à 0,8 dioptrie. L'autofocus continu déplace la focale : interdit.
- Exposition fixe à 10 ms (10 000 µs). Raison : à 4 ms, l'éclairage à 50 Hz fait varier la luminosité entre images et le gain sature (mesure du 10/12, `mesures/2026-12-10/`).
- ArUco `DICT_4X4_50`. Marqueurs de test : 6 cases de 38 mm, carré noir de 228 mm (23 cm), `--taille 0.228`. Marqueurs du règlement : 20 cm.
- Caméra montée à l'avant, objectif à 13 cm devant le centre du drone (Tom, 10/12), pointée vers le sol.
- Calibration en service : `calibration/2026-12-09/calibration_imx708_2026-12-09.yaml` (à copier sur le Pi et à donner à `--calibration` ou à `fichier_calibration` du nœud `/vision`).
- Toute modification de ces réglages impose de recalibrer.

## Arborescence

```
scripts/       programmes de test sur le Pi (détection ArUco, mesure de latence…)
calibration/   calibration.yaml et image de contrôle, un sous-dossier par calibration datée
mesures/       données brutes (CSV) et résultats des indicateurs 4, 5 et 6
docs/          protocoles d'essai
```

## Conventions

- Un commit par étape, message en français à l'infinitif : « Ajouter la mesure de latence du 10/12 ».
- Chacun commite son propre travail, chaque jour de travail.
- Une mesure sans protocole, sans date ni version testée ne compte pas.
- Pas d'images lourdes ni de vidéos dans le dépôt : un lien vers le Drive dans `mesures/README.md`.

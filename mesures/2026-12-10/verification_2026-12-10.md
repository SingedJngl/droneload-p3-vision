# Vérification de la distance ArUco avec la calibration v2 (10/12/2026)

Statut : **écart constaté de ± 1 cm au mètre ruban sur deux positions, dont une à 45,7° de l'axe**. Les valeurs au ruban sont sur les photos de Tom (écran et mètre ruban) : elles restent à reporter dans le tableau et à ajouter au dossier `photos_2026-12-10/`.

Fichiers :
- `mesures_aruco_2026-12-10.log` : sortie brute de `vision_aruco.py` (lignes de calibration, de mode capteur et de mesure).
- `diagnostic_exposition_2026-12-10.json` : résultats de `diagnostic_exposition.py`.
- `calibration_imx708_2026-12-09.yaml` : calibration utilisée, détaillée dans `verification_2026-12-09.md`.

## Matériel et réglages

- Raspberry Pi 5, Camera Module 3 Wide (IMX708), caméra montée sur le drone.
- Calibration v2 du 09/12 : modèle `plumb_bob`, validation croisée de 0,156 px. fx vaut 639,5 px à 1536 px de large, soit 959,2 px à 2304 px, pour un champ de 101,1° × 68,8°.
- Mode capteur 2304 × 1296, plein champ. Le ScalerCrop lu est `(16, 24, 4608, 2592)` : le champ n'est pas recadré.
- Mise au point fixe à 0,8 dioptrie, la même que pendant la calibration. L'autofocus déplacerait la focale.
- ArUco `DICT_4X4_50`, ID 0. Le carré noir mesure 230 mm à la règle d'après Tom ; `--taille 0.228` a été donné au programme (voir « Limites »).
- Exposition fixée à **10 ms** au lieu de 4 ms, pour la raison donnée à la section suivante.

Commande :

```
cd scripts/vision_pi
python3 vision_aruco.py --calibration ~/calib_imx708_v2/calibration.yaml --taille 0.228 --exposition-us 10000
```

`vision_aruco.py` est la version du dépôt. La copie de `~/droneload-vision-pi2` n'a pas servi : avec un `calibration.yaml` au format de `calibrer_camera`, elle importe le `calibrer_camera.py` de son propre dossier. Ce fichier est un ancien script de calibration en 1280 × 720 sans `if __name__ == "__main__"`, qui démarre une capture dès l'import.

## Diagnostic de l'exposition

Avec l'exposition de 4 ms par défaut, la détection de l'ID 0 décrochait alors que le marqueur était net à l'écran. Le programme affichait aussi un faux ID 17 et un faux ID 37. `diagnostic_exposition.py` capture 100 images par réglage, scène fixe, et mesure la luminosité moyenne de chaque image.

| Exposition | Luminosité moyenne | Écart-type entre images | Min – max | Gain analogique |
|---|---|---|---|---|
| 4 ms | 108,3 | **6,86** | 92,6 – 113,9 | **14,4 – 16,0** |
| 10 ms | 113,6 | 0,13 | 113,3 – 114,0 | 5,6 |
| 20 ms | 113,5 | 0,16 | 113,3 – 113,9 | 2,8 |
| automatique | 113,9 | 0,14 | 113,5 – 114,1 | 2,8 (20 ms choisis) |

À 4 ms, la luminosité varie environ 50 fois plus qu'à 10 ms. L'éclairage de la salle scintille à 100 Hz (secteur à 50 Hz) : une exposition plus courte qu'une période de 10 ms capte une part variable du cycle, et l'obturateur déroulant peut faire passer des bandes sur le marqueur. Le capteur compense aussi l'exposition courte en montant le gain à son maximum, ce qui ajoute du bruit au seuillage adaptatif de la détection.

J'ai retenu 10 ms. C'est la durée la plus courte qui couvre une période entière, donc qui supprime le scintillement en limitant le flou de bougé du drone. 20 ms et l'automatique donnent la même image fixe, mais doublent le flou en mouvement.

Limite du diagnostic : l'ArUco n'était pas dans le champ pendant les 400 images. Le diagnostic prouve le scintillement et le gain, pas directement la baisse du taux de détection.

## Mesures

Le programme affiche une mesure toutes les 10 images, à 27 images/s en médiane. Une ligne du log vaut donc environ 0,4 s.

| Position | Lignes | Distance lue (moyenne) | Écart-type | Min – max | Angle à l'axe | X / Y / Z moyens | Mètre ruban | Écart |
|---|---|---|---|---|---|---|---|---|
| 1 | 20 | 186,1 cm | 0,9 cm | 184,6 – 187,1 cm | 20,0 – 22,2° | 52 / 43 / 174 cm | photo | ± 1 cm (constaté par Tom) |
| 2, bord de l'objectif | 247 | 138,1 cm | 0,19 cm | 137,4 – 138,7 cm | 45,7° | −98 / 17 / 96 cm | photo | ± 1 cm (constaté par Tom) |

La position 1 se découpe en deux paliers de 185,1 cm puis de 186,8 cm. Le marqueur a sans doute été légèrement déplacé entre les deux.

La position 2 est la plus probante. À 45,7° de l'axe, le marqueur est près du bord de l'image, là où la distorsion du grand angle est la plus forte. Sans correction de la distorsion, la distance y serait fausse de plusieurs centimètres. L'écart de ± 1 cm montre que le modèle `plumb_bob` corrige bien cette zone, alors que la calibration ne couvre que 42 % de l'image. La lecture y est aussi stable à ± 0,7 cm sur environ 100 s.

Le ruban part de l'avant de l'objectif, le centre optique est quelques millimètres derrière. Cet écart reste sous le centimètre.

## Critères d'acceptation

| Critère | Mesuré | Atteint |
|---|---|---|
| ArUco à ± 3 cm du mètre ruban | ± 1 cm sur les deux positions | oui, valeurs à reporter depuis les photos |
| Mesure valable au bord de l'image | ± 1 cm à 45,7° de l'axe | oui |
| Lecture stable | écart-type de 0,19 cm à 1,38 m | oui |
| Scène de référence : caméra à 1,50 m, ArUco au sol à 1 m devant, 1,80 m attendus | non faite telle quelle ; 186 cm lus à 21° | **non fait** |

## Limites

- **Taille du marqueur.** Tom mesure 230 mm à la règle, le programme a reçu 228 mm. La distance est proportionnelle à la taille donnée. Avec 230 mm, les distances seraient 0,9 % plus grandes : 187,7 cm au lieu de 186,1 cm, 139,3 cm au lieu de 138,1 cm. Le 09/12, le contrôle croisé avec le damier concordait à 4 mm près avec 228 mm. Il faut trancher en mesurant le carré noir au pied à coulisse, puis comparer les deux hypothèses aux valeurs des photos.
- **Fausses détections.** Le programme a encore lu trois fois un ID 17, vers 1,35 m et 7° de l'axe, qui n'existe pas dans la scène. `minMarkerPerimeterRate` est abaissé à 0,015 dans `vision_aruco.py`, ce qui accepte des motifs plus petits. La mission devra filtrer par ID attendu.
- **Deux positions seulement.** Elles ne couvrent ni la scène de référence à 1,80 m, ni la scène des 75 cm.

## Reste à faire

1. Reporter les valeurs du ruban depuis les photos et ajouter les photos dans `photos_2026-12-10/`.
2. Trancher la taille du marqueur, 228 ou 230 mm.
3. Passer l'exposition par défaut de `vision_aruco.py` à 10 000 µs, et vérifier le réglage du nœud ROS `/vision`.
4. Faire la scène de référence à 1,80 m et la scène des 75 cm.
5. Corriger ou supprimer la copie de `vision_aruco.py` dans `~/droneload-vision-pi2`.

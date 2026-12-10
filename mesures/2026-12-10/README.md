# Vérifications de la vision du 10/12/2026

Mesures faites avant la rédaction complète des protocoles des indicateurs 4 à 6. Elles ne remplissent pas `latence.csv`, `detection.csv` ni `ecart.csv` : elles ne suivent pas ces protocoles.

- `verification_2026-12-10.md` : compte rendu (distances ArUco, exposition, limites).
- `mesures_aruco_2026-12-10.log` : sortie brute de `vision_aruco.py`, une ligne toutes les 10 images.
- `diagnostic_exposition_2026-12-10.json` : sortie de `scripts/vision_pi/diagnostic_exposition.py`, 100 images par exposition. L'ArUco n'était pas dans le champ : les taux de détection à 0 ne mesurent rien.

Ce qui est mesuré : distance à l'ArUco 0 à ± 1 cm du mètre ruban (constat de Tom, valeurs du ruban sur photos non reportées) à 186 cm et 21° de l'axe, puis à 138 cm et 45,7° ; scintillement à 4 ms d'exposition ; cadence de 22 à 31 images/s (27 en médiane) ; 3 lignes sur 308 avec un faux ID 17.

Ce qui n'est pas mesuré : taux de détection, latence capture-résultat, écart latéral au sol, scène de référence à 1,80 m.

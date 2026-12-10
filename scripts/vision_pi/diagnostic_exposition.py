#!/usr/bin/env python3
"""Diagnostic de détection ArUco : même config caméra que vision_aruco.py, plusieurs expositions.

Pour chaque exposition (4, 10, 20 ms, auto) : 100 images, taux de détection de l'ID 0 avec les
réglages de vision_aruco.py et ceux d'OpenCV par défaut, variation de luminosité entre images
(scintillement de l'éclairage à 50 Hz), gain. Arrêter avant tout programme qui tient la caméra.

    python3 diagnostic_exposition.py ~/diag_aruco
"""
import json, os, sys, time
import cv2, numpy as np
from picamera2 import Picamera2
from libcamera import controls

SORTIE = sys.argv[1]
N = 100
os.makedirs(SORTIE, exist_ok=True)

def detecteur(vision):
    dico = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)
    p = cv2.aruco.DetectorParameters()
    if vision:   # réglages exacts de vision_aruco.py
        p.cornerRefinementMethod = cv2.aruco.CORNER_REFINE_NONE
        p.adaptiveThreshWinSizeMin, p.adaptiveThreshWinSizeMax = 3, 33
        p.adaptiveThreshWinSizeStep = 10
        p.minMarkerPerimeterRate = 0.015
    return cv2.aruco.ArucoDetector(dico, p)

det_v, det_d = detecteur(True), detecteur(False)
resultats = {}
for expo in (4000, 10000, 20000, 0):
    nom = f"expo_{expo}us" if expo else "expo_auto"
    cam = Picamera2()
    cfg = cam.create_video_configuration(
        main={"size": (2304, 1296), "format": "YUV420"},
        lores={"size": (1536, 864), "format": "YUV420"},
        raw={"size": (2304, 1296)}, controls={"FrameRate": 30.0}, buffer_count=4)
    cam.configure(cfg)
    ctrl = {"Sharpness": 1.5, "AfMode": controls.AfModeEnum.Manual, "LensPosition": 0.8}
    if expo:
        ctrl["ExposureTime"] = expo
    cam.set_controls(ctrl)
    cam.start()
    time.sleep(1.5)
    ids_v, ids_d, ids_hd, lum, expos, gains = [], [], [], [], [], []
    img_ok = img_ko = None
    for k in range(N):
        req = cam.capture_request()
        md = req.get_metadata()
        hd = req.make_array("main")[:1296, :2304].copy()
        lo = req.make_array("lores")[:864, :1536].copy()
        req.release()
        _, i_v, _ = det_v.detectMarkers(lo)
        _, i_d, _ = det_d.detectMarkers(lo)
        _, i_h, _ = det_d.detectMarkers(hd)
        f = lambda i: sorted(int(x) for x in i.ravel()) if i is not None else []
        ids_v.append(f(i_v)); ids_d.append(f(i_d)); ids_hd.append(f(i_h))
        lum.append(float(lo.mean())); expos.append(md.get("ExposureTime")); gains.append(md.get("AnalogueGain"))
        if 0 in ids_v[-1] and img_ok is None:
            img_ok = lo
        if 0 not in ids_v[-1] and img_ko is None:
            img_ko = lo
    cam.stop(); cam.close()
    if img_ok is not None: cv2.imwrite(os.path.join(SORTIE, f"{nom}_detecte.png"), img_ok)
    if img_ko is not None: cv2.imwrite(os.path.join(SORTIE, f"{nom}_rate.png"), img_ko)
    taux = lambda L: round(100 * sum(0 in x for x in L) / N)
    autres = sorted({i for x in ids_v for i in x if i != 0})
    lum = np.array(lum)
    r = dict(taux_id0_vision=taux(ids_v), taux_id0_defaut=taux(ids_d), taux_id0_defaut_pleine_res=taux(ids_hd),
             faux_ids_vision=autres, luminosite_moy=round(lum.mean(), 1),
             luminosite_ecart_type=round(lum.std(), 2), luminosite_min_max=[round(lum.min(), 1), round(lum.max(), 1)],
             exposition_us=[min(expos), max(expos)], gain=[round(min(gains), 2), round(max(gains), 2)])
    resultats[nom] = r
    print(nom, json.dumps(r, ensure_ascii=False), flush=True)
json.dump(resultats, open(os.path.join(SORTIE, "resultats.json"), "w"), indent=2, ensure_ascii=False)

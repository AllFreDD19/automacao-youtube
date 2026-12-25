"""Mede a câmera de um vídeo em TODOS os trechos: zoom e deslocamento entre quadros (a cada 0,1 s), por ORB + afim.

python3 modelos/nuvem/camera_video.py <video.mp4> [saida.json]
Resumo: % do tempo com a câmera andando (zoom ou pan), velocidade média do zoom, % do tempo com a imagem
INTEIRA parada (nem câmera nem elemento), duração média das "tomadas" (trechos entre cortes/fusões).
"""
import json
import subprocess
import sys

import cv2
import numpy as np

W, H, FPS = 480, 270, 10
video = sys.argv[1]
bruto = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-vf", f"fps={FPS},scale={W}:{H},format=gray",
                        "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
fr = np.frombuffer(bruto, np.uint8).reshape(-1, H, W)
orb = cv2.ORB_create(600)
bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
kp = [orb.detectAndCompute(f, None) for f in fr]
lin = []
for i in range(1, len(fr)):
    d = float(np.abs(fr[i].astype(np.int16) - fr[i - 1]).mean())
    esc, tx, ty, ok = 1.0, 0.0, 0.0, False
    (k1, d1), (k2, d2) = kp[i - 1], kp[i]
    if d1 is not None and d2 is not None and len(k1) > 12 and len(k2) > 12:
        m = bf.match(d1, d2)
        if len(m) > 12:
            a = np.float32([k1[x.queryIdx].pt for x in m])
            b = np.float32([k2[x.trainIdx].pt for x in m])
            M, inl = cv2.estimateAffinePartial2D(a, b, ransacReprojThreshold=2.0)
            if M is not None and inl is not None and inl.sum() > 0.5 * len(m):
                esc, tx, ty, ok = float(np.hypot(M[0, 0], M[1, 0])), float(M[0, 2]), float(M[1, 2]), True
    lin.append({"t": round(i / FPS, 1), "dif": round(d, 2), "zoom": round(esc - 1, 5), "pan": round(float(np.hypot(tx, ty) if ok else 0), 2), "ok": ok})
z = np.array([abs(x["zoom"]) for x in lin if x["ok"]])
camera = np.array([x["ok"] and (abs(x["zoom"]) > 0.0004 or x["pan"] > 0.25) for x in lin])
parado = np.array([x["dif"] < 0.15 for x in lin])
cortes = [x["t"] for x in lin if x["dif"] > 18]
# trechos contínuos totalmente parados
runs, ini = [], None
for x, p in zip(lin, parado):
    if p and ini is None:
        ini = x["t"]
    if not p and ini is not None:
        runs.append(round(x["t"] - ini, 1)); ini = None
res = {"video": video, "dur_s": round(len(fr) / FPS, 1), "camera_andando_pct": round(100 * camera.mean(), 1),
       "zoom_medio_por_s_pct": round(100 * FPS * float(np.median(z[z > 0.0004])) if (z > 0.0004).any() else 0, 2),
       "imagem_toda_parada_pct": round(100 * parado.mean(), 1),
       "parado_mais_de_2s": sum(1 for r in runs if r >= 2), "parado_mais_de_5s": sum(1 for r in runs if r >= 5),
       "maior_parado_s": max(runs or [0]), "cortes_secos": len(cortes)}
print(json.dumps(res, ensure_ascii=False))
if len(sys.argv) > 2:
    json.dump({"resumo": res, "quadros": lin}, open(sys.argv[2], "w"))

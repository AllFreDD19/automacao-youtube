"""Recorta objetos desenhados em fundo branco liso (arte_ia): só o branco LIGADO À BORDA some; o branco de dentro (espuma,
vela, camiseta) fica, porque o contorno de tinta segura. Uso: python recortar_hq.py [--topo|--tudo] a.png b.png -> a_rec.png"""
import sys

import cv2
import numpy as np

topo = "--topo" in sys.argv    # ondas: tira só o branco ligado ao alto e corta a sobra branca de baixo
tudo = "--tudo" in sys.argv    # navio: tira TODO branco puro (entre cordas e mastros)
for arq in [a for a in sys.argv[1:] if not a.startswith("--")]:
    im = cv2.imread(arq)
    if topo:
        br = (im.min(axis=2) > 235).mean(axis=1)
        fim = np.where(br[im.shape[0] // 2:] > .9)[0]
        im = im[:im.shape[0] // 2 + int(fim[0]) - 6] if len(fim) else im
    h, w = im.shape[:2]
    claro = (im.min(axis=2) > 222).astype("uint8")
    _, rot = cv2.connectedComponents(claro)
    borda = rot[0] if topo else np.concatenate([rot[0], rot[-1], rot[:, 0], rot[:, -1]])
    fora = np.isin(rot, np.unique(borda[borda > 0])).astype("uint8")
    if tudo:
        fora = (im.min(axis=2) > 214).astype("uint8")
    alfa = 255 - cv2.dilate(fora, np.ones((3, 3), "uint8")) * 255
    alfa = cv2.GaussianBlur(alfa, (0, 0), .9)
    ys, xs = np.where(alfa > 40)
    rec = np.dstack([im, alfa])[ys.min():ys.max() + 1, (0 if topo else xs.min()):(w if topo else xs.max() + 1)]
    cv2.imwrite(arq.replace(".png", "_rec.png"), rec)
    print(arq, rec.shape, f"fora {fora.mean():.0%}")

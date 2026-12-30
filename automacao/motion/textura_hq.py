"""Textura da Terra em desenho de HQ (2026-12-30): a imagem da NASA vira tinta (contorno preto no litoral, 4 tons chapados por
continente, ondas de hachura no mar). O globo gira de verdade porque o traço está na TEXTURA, não num filtro por quadro.
Uso: python -m automacao.motion.textura_hq   ->  biblioteca/globo/hq.png (R=tom da terra, G=máscara de terra, B=tinta)."""
import cv2
import numpy as np
from pathlib import Path

B = Path(__file__).resolve().parents[2] / "biblioteca" / "globo"


def main():
    im = cv2.imread(str(B / "dia.jpg"))
    im = cv2.resize(im, (4096, 2048), interpolation=cv2.INTER_CUBIC)
    b, g, r = [c.astype("float32") for c in cv2.split(cv2.bilateralFilter(im, 9, 40, 9))]
    lum = .3 * r + .59 * g + .11 * b
    mar = ((b > r + 12) & (b > g + 4) & (lum < 120)).astype("uint8") * 255
    mar = cv2.medianBlur(mar, 11)
    terra = 255 - mar
    n, rot, est, _ = cv2.connectedComponentsWithStats(terra)
    for i in range(1, n):  # ilhotas minúsculas viram sujeira no desenho
        if est[i, cv2.CC_STAT_AREA] < 140:
            terra[rot == i] = 0
    l2 = cv2.GaussianBlur(lum, (0, 0), 5)
    tom = np.digitize(l2, [48, 78, 115, 175]).astype("uint8") * 60   # 5 tons: mata, campo, savana, deserto, gelo
    tom = cv2.medianBlur(tom, 9)
    ink = cv2.morphologyEx(terra, cv2.MORPH_GRADIENT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    dentro = cv2.morphologyEx(tom, cv2.MORPH_GRADIENT, np.ones((3, 3), "uint8"))
    ink = np.maximum(ink, ((dentro > 20) & (terra > 0)).astype("uint8") * 120)
    ink = cv2.GaussianBlur(ink, (0, 0), 1.0)
    d = cv2.distanceTransform(255 - terra, cv2.DIST_L2, 5)
    onda = ((np.sin(d * .42) > .72) & (d > 6) & (d < 46)).astype("uint8") * 70  # linhas d'água em volta do litoral
    cv2.imwrite(str(B / "hq.png"), cv2.merge([np.maximum(ink, 0), cv2.GaussianBlur(terra, (0, 0), 1.2), np.where(terra > 0, tom, onda).astype("uint8")]))


if __name__ == "__main__":
    main()

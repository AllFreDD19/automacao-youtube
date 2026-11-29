"""Deixa as 48 poses do Disciple prontas para thumb (pedido do dono em 2026-11-29: "vamos usar as 48").

Para cada biblioteca/disciple/referencias/poses/gradeN_MM.jpg:
  1. amplia 4x com IA (automacao.ampliar, Real-ESRGAN) -> modelos_ia/poses_4x/<pose>_4x.png (fora do git);
  2. acha o rosto (detector Haar do OpenCV) e grava em biblioteca/disciple/referencias/poses.json a posição
     horizontal do rosto (0 = esquerda, 1 = direita) e o lado bom para o texto (o lado oposto ao rosto);
  3. monta biblioteca/disciple/referencias/poses_folha.jpg com as 48 numeradas, para escolher.
Pode ser interrompido e rodado de novo: pula o que já está pronto.
"""
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))
from PIL import Image, ImageDraw  # noqa: E402

from automacao.ampliar import ampliar  # noqa: E402

POSES = RAIZ / "biblioteca/disciple/referencias/poses"
SAIDA = RAIZ / "modelos_ia/poses_4x"
INFO = RAIZ / "biblioteca/disciple/referencias/poses.json"


def rosto_x(img):
    import cv2
    import numpy as np
    cinza = cv2.cvtColor(np.asarray(img.convert("RGB")), cv2.COLOR_RGB2GRAY)
    det = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    caras = det.detectMultiScale(cinza, 1.1, 5, minSize=(cinza.shape[1] // 12, cinza.shape[1] // 12))
    if len(caras) == 0:
        det = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_profileface.xml")
        caras = det.detectMultiScale(cinza, 1.1, 4, minSize=(cinza.shape[1] // 12, cinza.shape[1] // 12))
    if len(caras) == 0:
        return None
    x, y, w, h = max(caras, key=lambda c: c[2] * c[3])
    return round((x + w / 2) / cinza.shape[1], 3)


def main():
    SAIDA.mkdir(parents=True, exist_ok=True)
    info = json.loads(INFO.read_text()) if INFO.exists() else {}
    for f in sorted(POSES.glob("grade*.jpg")):
        dest = SAIDA / f"{f.stem}_4x.png"
        if not dest.exists():
            tmp = dest.with_suffix(".parcial.png")
            ampliar(Image.open(f)).save(tmp)
            tmp.rename(dest)  # só vira "pronto" inteiro (reinício da máquina no meio não deixa arquivo quebrado)
        if f.stem not in info:
            x = rosto_x(Image.open(dest))
            info[f.stem] = {"rosto_x": x, "lado_texto": None if x is None else ("direita" if x < 0.5 else "esquerda")}
            INFO.write_text(json.dumps(info, indent=1, ensure_ascii=False))
        print(f.stem, info[f.stem], flush=True)
    # folha numerada
    fs = sorted(POSES.glob("grade*.jpg"))
    folha = Image.new("RGB", (8 * 300, 6 * 225 + 6 * 24), (15, 15, 15))
    d = ImageDraw.Draw(folha)
    for i, f in enumerate(fs):
        im = Image.open(SAIDA / f"{f.stem}_4x.png").convert("RGB").resize((300, 225))
        x, y = (i % 8) * 300, (i // 8) * 249
        folha.paste(im, (x, y + 24))
        lado = info[f.stem]["lado_texto"] or "?"
        d.text((x + 4, y + 4), f"{f.stem[5:]}  texto: {lado}", fill="yellow")
    folha.save(RAIZ / "biblioteca/disciple/referencias/poses_folha.jpg", quality=88)
    print("folha pronta")


if __name__ == "__main__":
    main()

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
    """Posição horizontal do maior rosto (0..1) com o YuNet do OpenCV (MIT; o Haar não existe no OpenCV 5)."""
    import cv2
    import numpy as np
    from huggingface_hub import hf_hub_download
    modelo = hf_hub_download("opencv/face_detection_yunet", "face_detection_yunet_2023mar.onnx",
                             cache_dir=str(RAIZ / "modelos_ia" / "hf"))
    bgr = cv2.cvtColor(np.asarray(img.convert("RGB")), cv2.COLOR_RGB2BGR)
    h, w = bgr.shape[:2]
    escala = 640 / w
    bgr = cv2.resize(bgr, (640, round(h * escala)))
    det = cv2.FaceDetectorYN_create(modelo, "", (bgr.shape[1], bgr.shape[0]), 0.6)
    _, caras = det.detect(bgr)
    if caras is None or len(caras) == 0:
        return None
    x, y, cw, ch = max(caras, key=lambda c: c[2] * c[3])[:4]
    return round(float((x + cw / 2) / bgr.shape[1]), 3)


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

"""vida.py (2026-12-30): acha rosto e olhos de cada desenho (YuNet, OpenCV Zoo, MIT) para o motor fazer o personagem PISCAR,
respirar e mexer a cabeça sem precisar de desenho novo. Grava <imagem>_vida.json ao lado; em 0..1 da imagem.
  olhos = [[x, y, meia-largura], ...] (até 2 rostos = 4 olhos); cabeca = [x, y, raio]  (raio e meia-largura em fração da LARGURA)"""
import json

from automacao import config

MODELO = config.RAIZ / "modelos_ia" / "rosto" / "yunet.onnx" if hasattr(config, "RAIZ") else None
FONTE = "https://huggingface.co/opencv/face_detection_yunet/resolve/main/face_detection_yunet_2023mar.onnx"


def _modelo():
    from pathlib import Path
    arq = MODELO or Path(__file__).resolve().parents[2] / "modelos_ia" / "rosto" / "yunet.onnx"
    if not arq.exists():
        import requests
        arq.parent.mkdir(parents=True, exist_ok=True)
        r = requests.get(FONTE, headers={"User-Agent": config.USER_AGENT}, timeout=60)
        r.raise_for_status()
        arq.write_bytes(r.content)
    return str(arq)


def vida(arq):
    saida = arq.with_name(arq.stem + "_vida.json")
    if saida.exists() and saida.stat().st_mtime >= arq.stat().st_mtime:
        d = json.loads(saida.read_text())
        if d.get("v") == 2:
            return d
    d = {"olhos": [], "cabeca": None, "v": 2}
    try:
        import cv2
        import numpy as np
        from PIL import Image
        im = Image.open(arq).convert("RGBA")
        fundo = Image.new("RGBA", im.size, (90, 90, 100, 255))
        fundo.alpha_composite(im)
        a = np.asarray(fundo.convert("RGB"))[:, :, ::-1].copy()
        h, w = a.shape[:2]
        e = 640 / max(h, w)
        b = cv2.resize(a, (int(w * e), int(h * e)))
        _, F = cv2.FaceDetectorYN.create(_modelo(), "", (b.shape[1], b.shape[0]), 0.72).detect(b)
        for f in sorted(F if F is not None else [], key=lambda f: -f[2] * f[3])[:2]:
            x, y, fw, fh, dx, dy, ex, ey, nx, ny = [float(v) / e for v in f[:10]]
            dist = ((dx - ex) ** 2 + (dy - ey) ** 2) ** .5
            if d["cabeca"] is None:
                d["cabeca"] = [round((x + fw / 2) / w, 4), round((y + fh / 2) / h, 4), round(fw * .95 / w, 4)]
            # nariz longe do meio dos olhos = rosto virado: a pálpebra cairia fora do olho (visto em 2026-12-31)
            frente = abs((nx - (dx + ex) / 2) * (ex - dx) + (ny - (dy + ey) / 2) * (ey - dy)) / max(dist, 1) ** 2 < .3
            if frente and dist > .3 * fw and fw > 60:  # de perfil ou pequeno demais: não pisca
                d["olhos"] += [[round(px / w, 4), round(py / h, 4), round(dist * .27 / w, 4)] for px, py in ((dx, dy), (ex, ey))]
    except Exception as erro:
        print(f"  aviso: sem rosto em {arq.name} ({erro})")
    saida.write_text(json.dumps(d))
    return d

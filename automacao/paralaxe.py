"""Movimento 3D (paralaxe) para imagens paradas: uma IA local estima a profundidade da imagem (Depth Anything V2
small, ONNX, ~27 MB, roda no processador) e a câmera se desloca devagar, com o que está perto andando mais que o
fundo. Grátis e sem internet depois do primeiro download (pedido do dono em 2026-11-28: mais movimento nas
animações, para a passagem de animação para foto não ficar estranha).

Uso:  python -m automacao.paralaxe <imagem> <saida.mp4> [duracao]
"""
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from automacao import config  # noqa: E402

MODELO = config.RAIZ / "modelos_ia" / "depth_small_q.onnx"
URL = "https://huggingface.co/onnx-community/depth-anything-v2-small/resolve/main/onnx/model_quantized.onnx"
LARGURA, ALTURA, FPS = 1920, 1080, 30
_sessao = [None]


def _modelo():
    if _sessao[0] is None:
        import onnxruntime as ort
        if not MODELO.exists():
            import requests
            MODELO.parent.mkdir(exist_ok=True)
            MODELO.write_bytes(requests.get(URL, timeout=300).content)
        _sessao[0] = ort.InferenceSession(str(MODELO), providers=["CPUExecutionProvider"])
    return _sessao[0]


def profundidade(im):
    """Mapa 0..1 (1 = perto) do tamanho da imagem."""
    s = _modelo()
    x = np.asarray(im.convert("RGB").resize((518, 518), Image.BICUBIC), dtype=np.float32) / 255.0
    x = (x - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]
    x = x.transpose(2, 0, 1)[None].astype(np.float32)
    d = s.run(None, {s.get_inputs()[0].name: x})[0].squeeze()
    d = (d - d.min()) / (d.max() - d.min() + 1e-6)
    d = np.asarray(Image.fromarray((d * 255).astype(np.uint8)).resize(im.size, Image.BILINEAR), dtype=np.float32) / 255
    import cv2
    return cv2.GaussianBlur(d, (0, 0), 6)  # bordas suaves: menos "rasgos" no recorte


def quadros(im, duracao, lado=1, forca=0.035, zoom=0.06, extra=None):
    """Gera os quadros (np.uint8 HxWx3) com câmera que desliza e aproxima; perto anda mais que longe.
    extra(q, quadro) -> quadro: para desenhar partículas por cima."""
    import cv2
    base = im.convert("RGB").resize((LARGURA, ALTURA), Image.LANCZOS)
    img = np.asarray(base)
    d = profundidade(base)
    xs, ys = np.meshgrid(np.arange(LARGURA, dtype=np.float32), np.arange(ALTURA, dtype=np.float32))
    n = max(1, int(duracao * FPS))
    for q in range(n):
        t = q / max(1, n - 1)
        s = t * t * (3 - 2 * t)
        z = 1.0 + zoom * s + 0.02  # sempre um pouco ampliado: esconde as bordas
        dx = lado * forca * LARGURA * (s - 0.5)
        dy = -0.012 * ALTURA * (s - 0.5)
        cx, cy = LARGURA / 2, ALTURA / 2
        mx = (xs - cx) / z + cx - dx * d
        my = (ys - cy) / z + cy - dy * d
        f = cv2.remap(img, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        yield extra(q, f) if extra else f


def renderizar(imagem, destino, duracao, lado=1, extra=None):
    ff = subprocess.Popen([config.ffmpeg(), "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                           "-s", f"{LARGURA}x{ALTURA}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
                           "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", str(destino)],
                          stdin=subprocess.PIPE)
    try:
        for f in quadros(Image.open(imagem), duracao, lado, extra=extra):
            ff.stdin.write(np.ascontiguousarray(f).tobytes())
    finally:
        ff.stdin.close()
        ff.wait()
    return destino


if __name__ == "__main__":
    renderizar(sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 6)

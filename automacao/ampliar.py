"""Amplia imagens pequenas 4x com IA (Real-ESRGAN x4, BSD-3, roda na CPU).

Uso: python -m automacao.ampliar <entrada> [saida]
Feito para as poses do Disciple (414x310, cortadas das grades do dono) virarem base de thumb 1280x720 nítida.
O modelo (~64 MB) baixa sozinho do Hugging Face (ai-forever/Real-ESRGAN) para modelos_ia/hf.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

from . import config

RAIZ = Path(__file__).resolve().parents[1]
_modelo = None


def _carregar():
    global _modelo
    if _modelo is None:
        import torch
        from huggingface_hub import hf_hub_download
        from spandrel import ModelLoader
        arq = hf_hub_download("ai-forever/Real-ESRGAN", "RealESRGAN_x4.pth", cache_dir=str(RAIZ / "modelos_ia" / "hf"))
        sd = torch.load(arq, map_location="cpu")
        sd = sd.get("params_ema", sd.get("params", sd))
        _modelo = ModelLoader().load_from_state_dict(sd).eval()
        torch.set_num_threads(min(4, config.NUCLEOS))
    return _modelo


def ampliar(im: Image.Image, bloco=256) -> Image.Image:
    """Devolve a imagem 4x maior. Processa em blocos com sobreposição para caber na memória."""
    import torch
    m = _carregar()
    a = np.asarray(im.convert("RGB")).astype(np.float32) / 255.0
    h, w, _ = a.shape
    s, pad = 4, 16
    saida = np.zeros((h * s, w * s, 3), np.float32)
    for y in range(0, h, bloco):
        for x in range(0, w, bloco):
            y0, x0 = max(y - pad, 0), max(x - pad, 0)
            y1, x1 = min(y + bloco + pad, h), min(x + bloco + pad, w)
            t = torch.from_numpy(a[y0:y1, x0:x1].transpose(2, 0, 1)).unsqueeze(0)
            with torch.no_grad():
                r = m(t).squeeze(0).clamp(0, 1).numpy().transpose(1, 2, 0)
            yy, xx = (y - y0) * s, (x - x0) * s
            hh, ww = min(bloco, h - y) * s, min(bloco, w - x) * s
            saida[y * s:y * s + hh, x * s:x * s + ww] = r[yy:yy + hh, xx:xx + ww]
    return Image.fromarray((saida * 255).round().astype(np.uint8))


if __name__ == "__main__":
    ent = Path(sys.argv[1])
    sai = Path(sys.argv[2]) if len(sys.argv) > 2 else ent.with_name(ent.stem + "_4x.png")
    ampliar(Image.open(ent)).save(sai)
    print(sai)

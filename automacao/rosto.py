"""Restaura o rosto de uma imagem ampliada para ficar com aparência de foto (pele, olhos, barba).

Pedido do dono (2026-12-09): as thumbs do Disciple estavam boas, mas "dá para ficar mais real". As poses são
pequenas (414x310) e a ampliação 4x (Real-ESRGAN) deixa a pele com textura de pintura. Aqui o rosto passa pelo
GFPGAN 1.4 (Apache-2.0, ONNX, roda na CPU) e volta para a imagem com borda esfumada.
Detector de rosto: YuNet (OpenCV Zoo, MIT). Modelos em modelos_ia/rosto/ (fora do git):
  gfpgan_1.4.onnx  (Hugging Face: facefusion/models-3.0.0)
  yunet.onnx       (github.com/opencv/opencv_zoo, face_detection_yunet_2023mar.onnx)

Uso: python -m automacao.rosto <entrada> [saida] [forca 0-1]
"""
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from automacao import config

PASTA = Path(__file__).resolve().parents[1] / "modelos_ia" / "rosto"
# pontos do rosto (olho dir., olho esq., nariz, boca dir., boca esq.) no recorte 512x512 que o GFPGAN espera
MODELO_512 = np.array([[192.98, 239.94], [318.90, 240.19], [256.63, 314.02], [201.26, 371.41], [313.09, 371.15]],
                      np.float32)
_sessao = None


def _gfpgan():
    global _sessao
    if _sessao is None:
        import onnxruntime as ort
        _sessao = ort.InferenceSession(str(PASTA / "gfpgan_1.4.onnx"), providers=["CPUExecutionProvider"],
                                       sess_options=config.opcoes_onnx(ort))
    return _sessao


def _rostos(bgr):
    h, w = bgr.shape[:2]
    det = cv2.FaceDetectorYN.create(str(PASTA / "yunet.onnx"), "", (w, h), 0.6, 0.3, 5000)
    _, faces = det.detect(bgr)
    return [] if faces is None else faces


def restaurar(im: Image.Image, forca=0.75) -> Image.Image:
    """Devolve a imagem com cada rosto restaurado. forca: 1 = só o GFPGAN; 0.75 mantém um pouco do original
    (a identidade do personagem não muda)."""
    bgr = cv2.cvtColor(np.asarray(im.convert("RGB")), cv2.COLOR_RGB2BGR)
    escala = 1.0
    if max(bgr.shape[:2]) > 1600:  # o detector acha melhor em imagem menor
        escala = 1600 / max(bgr.shape[:2])
    peq = cv2.resize(bgr, None, fx=escala, fy=escala) if escala < 1 else bgr
    saida = bgr.astype(np.float32)
    for f in _rostos(peq):
        pts = (f[4:14].reshape(5, 2) / escala).astype(np.float32)
        M, _ = cv2.estimateAffinePartial2D(pts, MODELO_512, method=cv2.LMEDS)
        recorte = cv2.warpAffine(bgr, M, (512, 512), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        x = cv2.cvtColor(recorte, cv2.COLOR_BGR2RGB).astype(np.float32) / 255.0
        x = ((x - 0.5) / 0.5).transpose(2, 0, 1)[None]
        y = _gfpgan().run(None, {"input": x})[0][0].transpose(1, 2, 0)
        y = np.clip((y + 1) / 2, 0, 1) * 255
        y = cv2.cvtColor(y.astype(np.uint8), cv2.COLOR_RGB2BGR).astype(np.float32)
        y = forca * y + (1 - forca) * recorte.astype(np.float32)
        Mi = cv2.invertAffineTransform(M)
        h, w = bgr.shape[:2]
        volta = cv2.warpAffine(y, Mi, (w, h), flags=cv2.INTER_LANCZOS4)
        mascara = np.zeros((512, 512), np.float32)
        cv2.ellipse(mascara, (256, 270), (205, 240), 0, 0, 360, 1, -1)
        mascara = cv2.GaussianBlur(mascara, (0, 0), 25)
        m = cv2.warpAffine(mascara, Mi, (w, h))[..., None]
        saida = saida * (1 - m) + volta * m
    return Image.fromarray(cv2.cvtColor(np.clip(saida, 0, 255).astype(np.uint8), cv2.COLOR_BGR2RGB))


if __name__ == "__main__":
    ent = Path(sys.argv[1])
    sai = Path(sys.argv[2]) if len(sys.argv) > 2 else ent.with_name(ent.stem + "_rosto.png")
    forca = float(sys.argv[3]) if len(sys.argv) > 3 else 0.75
    restaurar(Image.open(ent), forca).save(sai)
    print(sai)

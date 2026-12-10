"""Thumbs do canal coreano (밤의 철학자).

Composição (psicologia das cores + 오방색): fundo = obra/foto real do tema, escurecida e tingida na cor do vídeo;
foco = retrato real do filósofo (pintura, gravura, busto) ou o objeto da metáfora (ex.: 달항아리), recortado;
texto = 1-2 linhas curtas e enormes em Black Han Sans, com contorno; a palavra-chave na cor de destaque;
selo vermelho (낙관) do canal no canto; série e número em NanumMyeongjo.

Uso:
  from canal_coreano.thumb_ko import thumb
  thumb("saida.jpg", fundo="obra.jpg", foco="retrato.jpg", linhas=["왜 얻어도", "*공허할까*"], serie="쇼펜하우어의 인생론 1부",
        cor="noite")
Palavras entre *asteriscos* saem na cor de destaque.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))
from canal_coreano.identidade import selo  # noqa: E402

F = RAIZ / "fontes"
L, A = 1280, 720
# cor do fundo (tinta), cor do destaque e emoção. 오방색 + psicologia das cores.
CORES = {
    "noite": {"tinta": (14, 24, 52), "destaque": (255, 214, 120), "texto": (250, 246, 238)},     # 흑·청: calma, mistério
    "jade": {"tinta": (16, 52, 44), "destaque": (255, 232, 150), "texto": (250, 248, 240)},      # 녹: harmonia, Tao
    "ouro": {"tinta": (70, 46, 16), "destaque": (255, 226, 120), "texto": (255, 250, 240)},      # 황: sabedoria, outono
    "carmim": {"tinta": (70, 12, 14), "destaque": (255, 210, 90), "texto": (255, 248, 240)},     # 적: paixão, coragem
    "branco": {"tinta": (60, 62, 68), "destaque": (190, 30, 40), "texto": (255, 255, 255)},      # 백: luto, clareza
}


def _cobrir(im, w, h):
    r = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.LANCZOS)
    return im.crop(((im.width - w) // 2, (im.height - h) // 2, (im.width - w) // 2 + w, (im.height - h) // 2 + h))


def _recortar(caminho, area=None):
    im = Image.open(caminho).convert("RGB")
    if area:  # (x0, y0, x1, y1) em frações: tira a margem de papel das gravuras antes de recortar
        im = im.crop((int(area[0] * im.width), int(area[1] * im.height), int(area[2] * im.width), int(area[3] * im.height)))
    try:
        from rembg import remove
        im = remove(im)
    except Exception:  # noqa: BLE001
        im = im.convert("RGBA")
    return im.crop(im.getbbox() or (0, 0, im.width, im.height))


def _texto_com_contorno(d, xy, txt, fonte, cor, contorno=(0, 0, 0), largura=8):
    d.text(xy, txt, font=fonte, fill=cor, stroke_width=largura, stroke_fill=contorno)


def thumb(destino, fundo, linhas, foco=None, serie=None, cor="noite", lado_texto="esquerda", recortar_foco=True,
          area_foco=None):
    c = CORES[cor]
    base = _cobrir(Image.open(fundo).convert("RGB"), L, A)
    base = ImageEnhance.Color(base).enhance(0.35).filter(ImageFilter.GaussianBlur(2))
    base = Image.blend(base, Image.new("RGB", (L, A), c["tinta"]), 0.55).convert("RGBA")
    # vinheta e luz do lado do foco
    v = Image.radial_gradient("L").resize((L, A)).point(lambda x: int(min(255, x * 1.2)))
    base = Image.composite(Image.new("RGBA", (L, A), (0, 0, 0, 255)), base, v.point(lambda x: int(x * 0.55)))
    if foco:
        f = _recortar(foco, area_foco) if recortar_foco else Image.open(foco).convert("RGBA")
        f.thumbnail((int(L * 0.42), int(A * 0.9)))
        x = L - f.width - 30 if lado_texto == "esquerda" else 30
        brilho = Image.new("RGBA", (L, A), (0, 0, 0, 0))
        ImageDraw.Draw(brilho).ellipse([x - 40, 60, x + f.width + 40, A + 80], fill=c["destaque"] + (70,))
        base = Image.alpha_composite(base, brilho.filter(ImageFilter.GaussianBlur(80)))
        base.alpha_composite(f, (x, A - f.height))
    d = ImageDraw.Draw(base)
    largura_max = int(L * 0.56)
    tam = 150
    fonte = lambda t: ImageFont.truetype(str(F / "BlackHanSans-Regular.ttf"), t)
    limpas = [ln.replace("*", "") for ln in linhas]
    while tam > 60 and max(d.textlength(ln, font=fonte(tam)) for ln in limpas) > largura_max:
        tam -= 6
    y = int(A * 0.5 - len(linhas) * tam * 0.58)
    x0 = 60 if lado_texto == "esquerda" else L - largura_max - 60
    for ln in linhas:
        x = x0
        for k, parte in enumerate(ln.split("*")):
            if not parte:
                continue
            corp = c["destaque"] if k % 2 else c["texto"]
            _texto_com_contorno(d, (x, y), parte, fonte(tam), corp)
            x += d.textlength(parte, font=fonte(tam))
        y += int(tam * 1.12)
    if serie:
        fs = ImageFont.truetype(str(F / "NanumMyeongjo-ExtraBold.ttf"), 40)
        _texto_com_contorno(d, (x0, y + 10), serie, fs, (235, 225, 205), largura=5)
    base.alpha_composite(selo(110), (L - 130, 20) if lado_texto == "esquerda" else (20, 20))
    base.convert("RGB").save(destino, quality=93)
    pequena = base.convert("RGB").resize((320, 180), Image.LANCZOS)
    pequena.save(str(destino).replace(".jpg", "_celular.png"))
    return destino

"""Thumb "forte" (2026-12-23, depois de comparar com os canais grandes de história e de estoicismo):
texto ENORME (Anton, 2-4 palavras, contorno preto grosso, amarelo/branco + cor de destaque), um sujeito grande
recortado com luz de contorno (rosto/figura = foco), fundo da cena com a cor da MENSAGEM do vídeo (as 7 paletas) e
vinheta. Três layouts para não ficarem todas iguais: "lado" (sujeito de um lado, texto do outro), "baixo" (texto
embaixo, faixa escura) e "centro" (palavra-chave gigante no meio, sujeito atrás).

Uso:
  from automacao import thumb_forte as tf
  tf.forte("thumb_1.jpg", fundo=Image.open(...), linhas=[("NADIE LLORÓ", "branco"), ("SU CAÍDA", "amarelo")],
           sujeito=tf.recortar(Image.open(...)), paleta="epico", layout="lado")
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

RAIZ = Path(__file__).resolve().parents[1]
L, A = 1920, 1080
ANTON = str(RAIZ / "fontes" / "Anton-Regular.ttf")
# cor dominante (tinta do fundo) e cor de destaque do texto por paleta (mesma psicologia das animações)
PALETAS = {
    "investigacao": ((70, 8, 12), (255, 70, 60)),
    "reflexao": ((80, 50, 15), (255, 196, 70)),
    "aprendizado": ((10, 40, 95), (90, 200, 255)),
    "natureza": ((10, 60, 35), (140, 235, 150)),
    "misterio": ((40, 20, 85), (190, 160, 255)),
    "melancolia": ((35, 45, 60), (170, 200, 235)),
    "epico": ((75, 45, 10), (255, 190, 50)),
}
CORES = {"amarelo": (255, 222, 40), "branco": (255, 255, 255)}


def recortar(im):
    """Recorta o sujeito com o modelo leve do thumb_impacto (isnet, ~180 MB). NUNCA o modelo padrão do rembg novo
    (bria-rmbg, 1 GB: baixá-lo matou a fila de animações por falta de memória em 2026-12-23)."""
    from automacao.thumb_impacto import recortar as rec
    return rec(im.convert("RGB")).convert("RGBA")


def _cobrir(im, foco_x=0.5):
    im = im.convert("RGB")
    r = max(L / im.width, A / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x = int((im.width - L) * foco_x)
    y = (im.height - A) // 2
    return im.crop((x, y, x + L, y + A))


def _tingir(im, cor, forca=0.35):
    cinza = ImageOps.grayscale(im)
    tinta = ImageOps.colorize(cinza, (0, 0, 0), tuple(min(255, c * 3) for c in cor), mid=cor)
    return Image.blend(im, tinta, forca)


def _vinheta(im, lado=None, forca=0.75):
    m = Image.new("L", (L, A), 0)
    d = ImageDraw.Draw(m)
    for i in range(60):  # escurece as bordas
        a = int(255 * forca * (1 - i / 60) ** 2)
        d.rectangle((i * 8, i * 5, L - i * 8, A - i * 5), outline=a, width=9)
    if lado in ("esquerda", "direita"):  # e o lado do texto, para ele ler bem
        g = Image.linear_gradient("L").rotate(90 if lado == "esquerda" else -90).resize((L, A))
        m = Image.composite(Image.new("L", (L, A), 255), m, g.point(lambda v: int(v * 0.85)))
    if lado == "baixo":
        g = Image.linear_gradient("L").resize((L, A))
        m = Image.composite(Image.new("L", (L, A), 255), m, g.point(lambda v: max(0, int((v - 110) * 1.8))))
    return Image.composite(Image.new("RGB", (L, A), (0, 0, 0)), im, m)


def _fonte(t):
    return ImageFont.truetype(ANTON, t)


def _bloco(linhas, larg_max, alt_max, destaque):
    """Escolhe o tamanho de cada linha (a maior palavra cabe em larg_max) e encolhe o bloco até caber em alt_max."""
    tams = []
    for txt, _ in linhas:
        t = 400
        while t > 40 and _fonte(t).getbbox(txt)[2] > larg_max:
            t -= 6
        tams.append(t)
    alt = sum(int(t * 1.02) for t in tams)
    if alt > alt_max:
        f = alt_max / alt
        tams = [int(t * f) for t in tams]
    cores = [CORES.get(c, destaque) if c != "destaque" else destaque for _, c in linhas]
    return tams, cores


def _escrever(tela, linhas, caixa, destaque, alinhar="centro"):
    x0, y0, x1, y1 = caixa
    tams, cores = _bloco(linhas, x1 - x0, y1 - y0, destaque)
    alt = sum(int(t * 1.02) for t in tams)
    y = y0 + ((y1 - y0) - alt) // 2
    sombra = Image.new("RGBA", tela.size, (0, 0, 0, 0))
    ds = ImageDraw.Draw(sombra)
    d = ImageDraw.Draw(tela)
    pos = []
    for (txt, _), t, cor in zip(linhas, tams, cores):
        f = _fonte(t)
        w = f.getbbox(txt)[2]
        x = x0 + ((x1 - x0) - w) // 2 if alinhar == "centro" else x0
        pos.append((x, y, txt, f, cor, t))
        ds.text((x + 10, y + 14), txt, font=f, fill=(0, 0, 0, 200), stroke_width=max(8, t // 14), stroke_fill=(0, 0, 0, 200))
        y += int(t * 1.02)
    tela.paste(Image.alpha_composite(tela.convert("RGBA"), sombra.filter(ImageFilter.GaussianBlur(12))).convert("RGB"))
    d = ImageDraw.Draw(tela)
    for x, y, txt, f, cor, t in pos:
        d.text((x, y), txt, font=f, fill=cor, stroke_width=max(8, t // 14), stroke_fill=(0, 0, 0))


def _sujeito(tela, suj, lado, destaque, altura=1.0):
    h = int(A * altura)
    suj = suj.resize((round(suj.width * h / suj.height), h), Image.LANCZOS)
    x = L - suj.width + int(suj.width * 0.04) if lado == "direita" else -int(suj.width * 0.04)
    if lado == "centro":
        x = (L - suj.width) // 2
    a = suj.split()[3]
    brilho = Image.new("RGBA", suj.size, destaque + (0,))
    brilho.putalpha(a.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(18)).point(lambda v: int(v * 0.8)))
    base = tela.convert("RGBA")
    base.alpha_composite(brilho, (x, A - h))
    base.alpha_composite(suj, (x, A - h))
    return base.convert("RGB")


def forte(destino, fundo, linhas, sujeito=None, paleta="epico", layout="lado", lado_sujeito="direita", foco_x=0.5,
          tinta=0.35):
    """linhas: [(texto, "branco"|"amarelo"|"destaque"), ...] — 2 a 4 palavras no total, a palavra-chave em amarelo."""
    cor, destaque = PALETAS.get(paleta, PALETAS["epico"])
    tela = _cobrir(fundo, foco_x)
    tela = ImageEnhance.Contrast(ImageEnhance.Color(tela).enhance(1.25)).enhance(1.12)
    tela = _tingir(tela, cor, tinta)
    lado_texto = {"direita": "esquerda", "esquerda": "direita"}.get(lado_sujeito, "esquerda")
    if layout == "lado":
        tela = _vinheta(tela, lado_texto)
        if sujeito is not None:
            tela = _sujeito(tela, sujeito, lado_sujeito, destaque)
        caixa = (70, 90, 1020, 990) if lado_texto == "esquerda" else (900, 90, 1850, 990)
        _escrever(tela, linhas, caixa, destaque)
    elif layout == "baixo":
        tela = _vinheta(tela, "baixo")
        if sujeito is not None:
            tela = _sujeito(tela, sujeito, lado_sujeito, destaque, altura=0.95)
        _escrever(tela, linhas, (80, 610, 1840, 1040), destaque)
    else:  # centro
        tela = _vinheta(tela, None, 0.9)
        if sujeito is not None:
            tela = _sujeito(tela, sujeito, "centro", destaque, altura=0.9)
        _escrever(tela, linhas, (80, 120, 1840, 960), destaque)
    final = tela.convert("RGB")
    final.save(destino, quality=95)
    final.resize((168, 94), Image.LANCZOS).save(Path(destino).with_name(Path(destino).stem + "_celular.png"))
    return destino

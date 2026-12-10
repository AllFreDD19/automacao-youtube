"""Identidade do canal coreano: selo vermelho (낙관), foto de perfil e banner. Uso: python canal_coreano/identidade.py"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
RAIZ = Path(__file__).resolve().parents[1]
F = RAIZ / "fontes"
OUT = RAIZ / "canal_coreano" / "identidade"
ARTE = RAIZ / "projetos" / "coreano-acervo-arte" / "museus_acervo"
VERMELHO = (178, 34, 34)
NOITE = (12, 20, 38)
OURO = (226, 190, 120)


def selo(lado=400, texto=("밤의", "철학"), cor=VERMELHO):
    """Carimbo vermelho tradicional: quadrado com borda irregular e texto em 2 colunas lidas de cima para baixo."""
    im = Image.new("RGBA", (lado, lado), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    m = int(lado * 0.04)
    d.rounded_rectangle([m, m, lado - m, lado - m], radius=int(lado * 0.06), fill=cor + (255,))
    f = ImageFont.truetype(str(F / "SongMyung-Regular.ttf"), int(lado * 0.36))
    # colunas da direita para a esquerda, como nos selos: 밤의 | 철학
    letras = [list(texto[0]), list(texto[1])]
    for c, col in enumerate(letras):
        x = lado * (0.70 - c * 0.42)
        for r, ch in enumerate(col):
            y = lado * (0.27 + r * 0.44)
            d.text((x, y), ch, font=f, fill=(250, 240, 225, 255), anchor="mm")
    # textura de tinta gasta
    a = np.array(im)
    rng = np.random.default_rng(7)
    ruido = rng.random(a.shape[:2])
    a[..., 3] = np.where((ruido > 0.965) & (a[..., 3] > 0), 0, a[..., 3])
    im = Image.fromarray(a).filter(ImageFilter.GaussianBlur(0.6))
    return im


def gradiente(w, h, c1, c2):
    g = np.linspace(0, 1, h)[:, None, None]
    a = np.array(c1)[None, None, :] * (1 - g) + np.array(c2)[None, None, :] * g
    return Image.fromarray(np.repeat(a, w, axis=1).astype(np.uint8))


def lua(tamanho, cor=OURO):
    im = Image.new("RGBA", (tamanho * 2, tamanho * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([tamanho // 2, tamanho // 2, tamanho * 3 // 2, tamanho * 3 // 2], fill=cor + (255,))
    brilho = im.filter(ImageFilter.GaussianBlur(tamanho // 4))
    return Image.alpha_composite(brilho, im)


def perfil():
    """800x800: o 달항아리 (jarro da lua) brilhando como a lua cheia sobre a noite azul, e o selo."""
    w = 800
    base = gradiente(w, w, (8, 14, 30), (22, 36, 66)).convert("RGBA")
    jarro = Image.open(ARTE / "047.jpg").convert("RGB")
    try:
        from rembg import remove
        jarro = remove(jarro)
    except Exception:
        jarro = jarro.convert("RGBA")
    jarro = jarro.crop(jarro.getbbox())
    jarro.thumbnail((500, 500))
    halo = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(halo).ellipse([150, 120, 650, 620], fill=(240, 215, 160, 120))
    base = Image.alpha_composite(base, halo.filter(ImageFilter.GaussianBlur(70)))
    base.alpha_composite(jarro, ((w - jarro.width) // 2, 400 - jarro.height // 2))
    s = selo(150)
    base.alpha_composite(s, (w - 210, w - 230))
    base.convert("RGB").save(OUT / "perfil_800.png")


def banner():
    """2560x1440 (área segura central 1546x423): paisagem a tinta de um biombo coreano, noite azul, lua e nome."""
    W, H = 2560, 1440
    pais = Image.open(ARTE / "007.jpg").convert("RGB")
    r = max(W / pais.width, H / pais.height)
    pais = pais.resize((int(pais.width * r), int(pais.height * r)), Image.LANCZOS)
    pais = pais.crop(((pais.width - W) // 2, (pais.height - H) // 2, (pais.width - W) // 2 + W, (pais.height - H) // 2 + H))
    cinza = ImageEnhance.Color(pais).enhance(0.2)
    noite = Image.blend(cinza, Image.new("RGB", (W, H), NOITE), 0.62)
    base = noite.convert("RGBA")
    base.alpha_composite(lua(140), (W // 2 + 430, H // 2 - 330))
    d = ImageDraw.Draw(base)
    f1 = ImageFont.truetype(str(F / "NanumMyeongjo-ExtraBold.ttf"), 150)
    f2 = ImageFont.truetype(str(F / "GowunBatang-Bold.ttf"), 54)
    for dx, cor in ((4, (0, 0, 0, 160)), (0, (245, 236, 220, 255))):
        d.text((W // 2 - 40 + dx, H // 2 - 40 + dx), "밤의 철학자", font=f1, fill=cor, anchor="mm")
        d.text((W // 2 - 40 + dx, H // 2 + 85 + dx), "잠들기 전, 한 철학자의 이야기", font=f2, fill=cor, anchor="mm")
    base.alpha_composite(selo(130), (W // 2 + 380, H // 2 - 120))
    base.convert("RGB").save(OUT / "banner_2560x1440.jpg", quality=93)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    selo(600).save(OUT / "selo.png")
    perfil()
    banner()
    print("ok", sorted(p.name for p in OUT.iterdir()))

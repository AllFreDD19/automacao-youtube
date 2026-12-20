"""Thumbs do Impérios — Sudán (fotos reais do acervo: campo de Darfur, Hemedti, refinaria em chamas)."""
import sys; sys.path.insert(0, '.')
from PIL import Image, ImageEnhance, ImageFilter
from automacao import thumb_impacto as t
P = 'projetos/imperios-sudan'
a = lambda n: Image.open(f'{P}/acervo/{n:03d}.jpg')
def calmo(im, x0=0.5):
    im = im.convert('RGB'); w, h = im.size
    if w / h < 16 / 9:
        nh = int(w * 9 / 16); y = (h - nh) // 3; im = im.crop((0, y, w, y + nh)); w, h = im.size
    c = int(w * x0)
    lado = im.crop((c, 0, w, h)).filter(ImageFilter.GaussianBlur(14))
    lado = ImageEnhance.Brightness(lado).enhance(0.45); im.paste(lado, (c, 0)); return im
t.epico(P + '/thumb_epica_1.jpg', '', '13 MILLONES...', ['HUYERON', 'DE SUS CASAS'], imagem=calmo(a(19)), estilo='sangue')
t.epico(P + '/thumb_epica_2.jpg', '', 'DOS GENERALES...', ['UN PAÍS ROTO'], imagem=calmo(a(25), 0.55), estilo='fogo')
t.epico(P + '/thumb_epica_3.jpg', '', 'SUDÁN 2026', ['EXPLICADO'], imagem=calmo(a(22), 0.55), estilo='manchete')
print('ok')

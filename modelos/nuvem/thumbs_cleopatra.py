"""Thumbs do Impérios — Cleopatra (obras de museu do acervo)."""
import sys; sys.path.insert(0, '.')
from PIL import Image
from automacao import thumb_impacto as t
P = 'projetos/imperios-cleopatra'
from PIL import ImageEnhance, ImageFilter
m = lambda n: Image.open(f'{P}/museus_acervo/{n:03d}.jpg')
def calmo(im, x0=0.45):
    im = im.convert('RGB'); w, h = im.size
    if w / h < 16 / 9:
        nh = int(w * 9 / 16); y = (h - nh) // 3; im = im.crop((0, y, w, y + nh)); w, h = im.size
    c = int(w * x0)
    lado = im.crop((c, 0, w, h)).filter(ImageFilter.GaussianBlur(14))
    lado = ImageEnhance.Brightness(lado).enhance(0.45); im.paste(lado, (c, 0)); return im
t.epico(P + '/thumb_epica_1.jpg', '', 'MÁS CERCA DE TI...', ['QUE DE LAS', 'PIRÁMIDES'], imagem=m(166), estilo='fogo')
t.epico(P + '/thumb_epica_2.jpg', '', '¿UNA SERPIENTE?...', ['NADIE', 'LO SABE'], imagem=calmo(Image.open(P + '/visuais/cena_068.jpg'), 0.55), estilo='sangue')
t.epico(P + '/thumb_epica_3.jpg', '', 'LA ÚLTIMA REINA', ['CLEOPATRA'], imagem=calmo(m(62), 0.55), estilo='classico')
print('ok')

"""Thumbs do Impérios — Asiria."""
import sys; sys.path.insert(0, '.')
from PIL import Image, ImageEnhance, ImageFilter
from automacao import thumb_impacto as t
P = 'projetos/imperios-asiria'
a = lambda n: Image.open(f'{P}/acervo/{n:03d}.jpg')
def calmo(im, x0=0.5):
    im = im.convert('RGB'); w, h = im.size
    if w / h < 16 / 9:
        nh = int(w * 9 / 16); y = (h - nh) // 3; im = im.crop((0, y, w, y + nh)); w, h = im.size
    c = int(w * x0)
    lado = im.crop((c, 0, w, h)).filter(ImageFilter.GaussianBlur(14))
    lado = ImageEnhance.Brightness(lado).enhance(0.45); im.paste(lado, (c, 0)); return im
def encaixar(im, x=0.05):
    im = im.convert('RGB'); W, H = 1920, 1080
    fundo = ImageEnhance.Brightness(im.resize((W, int(W * im.height / im.width))).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(30))).enhance(0.35)
    fg = im.resize((int(im.width * H / im.height), H)); fundo.paste(fg, (int(W * x), 0)); return fundo
m = lambda n: Image.open(sorted(__import__('glob').glob(f'{P}/museus_acervo/{n:03d}*'))[0])
v = lambda n: Image.open(f'{P}/visuais/cena_{n:03d}.jpg')
def placa(im):
    import numpy as np
    g = np.asarray(im.convert('L')).astype(float)
    cols = np.where(g.mean(0) < 95)[0]; rows = np.where(g.mean(1) < 95)[0]
    return im.crop((cols.min() + 8, rows.min() + 8, cols.max() - 8, rows.max() - 8))
t.epico(P + '/thumb_epica_1.jpg', '', '¿EL ARCA...', ['ESTÁ AQUÍ?'], imagem=calmo(a(1), 0.6), estilo='fogo')
t.epico(P + '/thumb_epica_1.jpg', '', 'NADIE LLORÓ...', ['SU CAÍDA'], imagem=encaixar(m(84), 0.02), estilo='fogo')
t.epico(P + '/thumb_epica_2.jpg', '', 'EL IMPERIO...', ['DEL TERROR'], imagem=encaixar(ImageEnhance.Contrast(m(83).crop((int(m(83).width*0.05),int(m(83).height*0.05),int(m(83).width*0.62),int(m(83).height*0.95)))).enhance(1.4), 0.0), estilo='imperial')
t.epico(P + '/thumb_epica_3.jpg', '', 'TRES MESES...', ['Y NÍNIVE ARDIÓ'], imagem=encaixar(ImageEnhance.Contrast(m(121)).enhance(1.3), 0.03), estilo='sangue')
print('ok')

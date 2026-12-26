"""Thumbs do Impérios — Justiniano."""
import sys; sys.path.insert(0, '.')
from PIL import Image, ImageEnhance, ImageFilter
from automacao import thumb_impacto as t
P = 'projetos/imperios-justiniano'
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
v = lambda n: Image.open(f'{P}/visuais/cena_{n:03d}_r.jpg') if __import__('os').path.exists(f'{P}/visuais/cena_{n:03d}_r.jpg') else Image.open(f'{P}/visuais/cena_{n:03d}.jpg')
t.epico(P + '/thumb_epica_1.jpg', '', 'NO HUIRÉ...', ['DIJO ELLA'], imagem=calmo(v(1), 0.6), estilo='fogo')
t.epico(P + '/thumb_epica_2.jpg', '', 'QUISO...', ['RESUCITAR ROMA'], imagem=calmo(a(1), 0.6), estilo='imperial')
t.epico(P + '/thumb_epica_3.jpg', '', 'LA PESTE...', ['QUE LO DETUVO'], imagem=calmo(v(30), 0.6), estilo='sangue')
print('ok')

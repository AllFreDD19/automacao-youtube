"""Thumbs do Impérios — Mansa Musa."""
import sys; sys.path.insert(0, '.')
from PIL import Image, ImageEnhance, ImageFilter
from automacao import thumb_impacto as t
P = 'projetos/imperios-mansa'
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
t.epico(P + '/thumb_epica_1.jpg', '', '1324...', ['UNA CARAVANA', 'DE ORO'], imagem=calmo(m(36), 0.55), estilo='imperial')
t.epico(P + '/thumb_epica_2.jpg', '', 'EL MÁS RICO...', ['DE LA', 'HISTORIA?'], imagem=calmo((lambda i: i.crop((int(i.width*0.25),0,i.width,i.height)))(a(1)), 0.6), estilo='bronze')
t.epico(P + '/thumb_epica_3.jpg', '', 'TOMBUCTÚ', ['LA CIUDAD', 'DE LOS LIBROS'], imagem=calmo(a(2), 0.55), estilo='classico')
print('ok')

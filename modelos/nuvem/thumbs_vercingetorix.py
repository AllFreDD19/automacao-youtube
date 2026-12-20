"""Thumbs do Impérios — Vercingétorix (obras de museu do acervo)."""
import sys; sys.path.insert(0, '.')
from PIL import Image, ImageEnhance, ImageFilter
from automacao import thumb_impacto as t
P = 'projetos/imperios-vercingetorix'
m = lambda n: Image.open(f'{P}/museus_acervo/{n:03d}.jpg')
def calmo(im, x0=0.5):
    im = im.convert('RGB'); w, h = im.size
    if w / h < 16 / 9:
        nh = int(w * 9 / 16); y = (h - nh) // 3; im = im.crop((0, y, w, y + nh)); w, h = im.size
    c = int(w * x0)
    lado = im.crop((c, 0, w, h)).filter(ImageFilter.GaussianBlur(14))
    lado = ImageEnhance.Brightness(lado).enhance(0.45); im.paste(lado, (c, 0)); return im
t.epico(P + '/thumb_epica_1.jpg', '', 'DOS MURALLAS...', ['UN SOLO', 'DESTINO'], imagem=calmo(Image.open(P + '/visuais/cena_003.jpg'), 0.55), estilo='bronze')
t.epico(P + '/thumb_epica_2.jpg', '', 'VENCIÓ A CÉSAR...', ['Y SE RINDIÓ', 'A SUS PIES'], imagem=calmo(m(105)), estilo='sangue')
est = m(5).convert('RGB').crop((290, 300, 640, 720))
fundo = est.resize((1600, 900)).filter(ImageFilter.GaussianBlur(30)); fundo = ImageEnhance.Brightness(fundo).enhance(0.4)
e2 = est.resize((int(est.width * 900 / est.height), 900)); fundo.paste(e2, (60, 0))
t.epico(P + '/thumb_epica_3.jpg', '', 'VERCINGÉTORIX', ['CONTRA CÉSAR'], imagem=fundo, estilo='imperial')
print('ok')

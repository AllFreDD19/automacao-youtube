"""Thumbs do Impérios — El Nilo en disputa (imagens da NASA do acervo)."""
import sys; sys.path.insert(0, '.')
from PIL import Image, ImageEnhance, ImageFilter
from automacao import thumb_impacto as t
P = 'projetos/imperios-nilo'
a = lambda n: Image.open(f'{P}/acervo/{n:03d}.jpg')
def calmo(im, x0=0.5):
    im = im.convert('RGB'); w, h = im.size
    if w / h < 16 / 9:
        nh = int(w * 9 / 16); y = (h - nh) // 3; im = im.crop((0, y, w, y + nh)); w, h = im.size
    c = int(w * x0)
    lado = im.crop((c, 0, w, h)).filter(ImageFilter.GaussianBlur(14))
    lado = ImageEnhance.Brightness(lado).enhance(0.45); im.paste(lado, (c, 0)); return im
t.epico(P + '/thumb_epica_1.jpg', '', 'LA PRESA...', ['QUE ASUSTA', 'A EGIPTO'], imagem=calmo(Image.open(P + '/visuais/cena_039.jpg'), 0.55), estilo='fogo')
t.epico(P + '/thumb_epica_2.jpg', '', '¿DE QUIÉN ES...', ['EL NILO?'], imagem=calmo(a(31)), estilo='gelo')
t.epico(P + '/thumb_epica_3.jpg', '', 'EGIPTO VS ETIOPÍA', ['LA DISPUTA DEL AGUA'], imagem=calmo(a(27)), estilo='manchete')
print('ok')

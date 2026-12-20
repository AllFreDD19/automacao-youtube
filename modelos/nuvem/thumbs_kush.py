"""Thumbs do Impérios — Kush, os faraós negros (obras de museu + animação das pirâmides de Meroe)."""
import os, sys; sys.path.insert(0, '.')
from PIL import Image, ImageEnhance, ImageFilter
from automacao import thumb_impacto as t
P = 'projetos/imperios-kush'
m = lambda n: Image.open(f'{P}/museus_acervo/{n:03d}.jpg')
def calmo(im, x0=0.5):
    im = im.convert('RGB'); w, h = im.size
    if w / h < 16 / 9:
        nh = int(w * 9 / 16); y = (h - nh) // 3; im = im.crop((0, y, w, y + nh)); w, h = im.size
    c = int(w * x0)
    lado = im.crop((c, 0, w, h)).filter(ImageFilter.GaussianBlur(14))
    lado = ImageEnhance.Brightness(lado).enhance(0.45); im.paste(lado, (c, 0)); return im
t.epico(P + '/thumb_epica_1.jpg', '', 'LOS FARAONES NEGROS', ['DE KUSH'], imagem=calmo(Image.open(P + '/visuais/cena_020.jpg'), 0.55), estilo='bronze')
mer = P + '/visuais/cena_002.jpg'
if os.path.exists(mer):
    t.epico(P + '/thumb_epica_2.jpg', '', '¿MÁS PIRÁMIDES...', ['QUE EGIPTO?'], imagem=calmo(Image.open(mer), 0.55), estilo='fogo')
t.epico(P + '/thumb_epica_3.jpg', '', 'CONQUISTARON EGIPTO...', ['Y NADIE', 'LO RECUERDA'], imagem=calmo(m(35), 0.55), estilo='imperial')
print('ok')

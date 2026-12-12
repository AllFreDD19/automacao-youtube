"""Thumbs do Impérios — El fin de la era Netanyahu (fotos reais: Casa Branca/Flickr, Knéset). Recorta só o Netanyahu."""
import sys; sys.path.insert(0, '.')
from PIL import Image
from automacao import thumb_impacto as t
P = 'projetos/imperios-netanyahu'
def corte(n, x0, x1):
    im = Image.open(f'{P}/acervo/{n:03d}.jpg'); w, h = im.size
    cw = int(w * (x1 - x0)); ch = min(h, int(cw * 9 / 16))
    return im.crop((int(w * x0), 0, int(w * x0) + cw, ch))
t.epico(P + '/thumb_epica_1.jpg', '', 'CASI 20 AÑOS...', ['Y CAYÓ', 'EN UN DÍA'], imagem=corte(19, 0.0, 0.62), estilo='sangue')
t.epico(P + '/thumb_epica_2.jpg', '', '58 CONTRA 50...', ['EL FIN DE', 'UNA ERA'], imagem=Image.open(f'{P}/acervo/004.jpg'), estilo='imperial')
t.epico(P + '/thumb_epica_3.jpg', '', '¿VOLVERÁ?', ['EL HOMBRE QUE', 'NUNCA SE RINDE'], imagem=corte(20, 0.0, 0.62), estilo='manchete')
print('ok')

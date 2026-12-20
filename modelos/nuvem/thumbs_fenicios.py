"""Thumbs do Impérios — Los fenicios (Roberts: porto de Tiro; obras de museu)."""
import sys; sys.path.insert(0, '.')
from PIL import Image
from automacao import thumb_impacto as t
P = 'projetos/imperios-fenicios'
m = lambda n: Image.open(f'{P}/museus_acervo/{n:03d}.jpg')
t.epico(P + '/thumb_epica_1.jpg', '', 'SIN EJÉRCITO...', ['INVENTARON', 'TU ALFABETO'], imagem=m(16), estilo='imperial')
t.epico(P + '/thumb_epica_2.jpg', '', 'EL SOL A LA DERECHA...', ['Y NADIE', 'LES CREYÓ'], imagem=m(18), estilo='gelo')
t.epico(P + '/thumb_epica_3.jpg', '', 'EL PUEBLO PÚRPURA', ['LOS FENICIOS'], imagem=m(17), estilo='sangue')
print('ok')

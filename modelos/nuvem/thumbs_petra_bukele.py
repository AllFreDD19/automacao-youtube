"""Thumbs do Impérios — Petra (litografias de David Roberts) e El Salvador (fotos reais)."""
import sys; sys.path.insert(0, '.')
from PIL import Image
from automacao import thumb_impacto as t
P = 'projetos/imperios-petra'; B = 'projetos/imperios-bukele'
m = lambda n: Image.open(f'{P}/museus_acervo/{n:03d}.jpg')
if len(sys.argv) < 2 or 'petra' in sys.argv:
    t.epico(P + '/thumb_epica_1.jpg', '', 'EL TESORO...', ['NUNCA FUE', 'UN TESORO'], imagem=m(11), estilo='bronze')
    t.epico(P + '/thumb_epica_2.jpg', '', 'OLVIDADA SIGLOS...', ['LA CIUDAD', 'DE ROCA'], imagem=m(2), estilo='fogo')
    t.epico(P + '/thumb_epica_3.jpg', '', 'UN FALSO JEQUE...', ['LA ENCONTRÓ', 'EN 1812'], imagem=m(1), estilo='classico')
if len(sys.argv) < 2 or 'bukele' in sys.argv:
    t.epico(B + '/thumb_epica_1.jpg', '', '93.000 PRESOS...', ['¿EL PRECIO DE', 'LA SEGURIDAD?'], imagem=Image.open(f'{B}/acervo/008.jpg'), estilo='sangue')
    t.epico(B + '/thumb_epica_2.jpg', '', 'DEL PAÍS MÁS VIOLENTO...', ['A LA MAYOR', 'CÁRCEL'], imagem=Image.open(f'{B}/acervo/009.jpg'), estilo='manchete')
    t.epico(B + '/thumb_epica_3.jpg', '', 'EL SALVADOR 2026', ['EXPLICADO'], imagem=Image.open(f'{B}/visuais/cena_054.jpg'), estilo='imperial')
print('ok')

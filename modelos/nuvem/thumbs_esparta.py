"""Thumbs do Impérios — Esparta (foto real das Termópilas + cenas do próprio vídeo)."""
import sys; sys.path.insert(0, '.')
from PIL import Image
from automacao import thumb_impacto as t
P = 'projetos/imperios-esparta'
t.epico(P + '/thumb_epica_1.jpg', '', '8.000 GUERREROS...', ['Y LUEGO', 'MENOS DE 1.000'], imagem=Image.open(f'{P}/visuais/cena_077.jpg'), estilo='bronze')
t.epico(P + '/thumb_epica_2.jpg', '', 'NI PERSIA...', ['NI ATENAS'], imagem=Image.open(f'{P}/acervo/001.jpg'), estilo='sangue')
t.epico(P + '/thumb_epica_3.jpg', '', 'SIN MURALLAS...', ['LA CIUDAD', 'MÁS TEMIDA'], imagem=Image.open(f'{P}/visuais/cena_061.jpg'), estilo='fogo')
print('ok')

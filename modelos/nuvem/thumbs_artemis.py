"""Thumbs do Impérios — nova corrida à Lua (estilo épico com foto real da NASA, domínio público)."""
import sys; sys.path.insert(0, '.')
from PIL import Image
from automacao import thumb_impacto as t
P = 'projetos/imperios-artemis'
t.epico(P + '/thumb_epica_1.jpg', '', '50 AÑOS DESPUÉS...', ['VOLVIMOS', 'A LA LUNA'], imagem=Image.open(P + '/acervo/031.jpg'), estilo='gelo')
t.epico(P + '/thumb_epica_2.jpg', '', 'LA NUEVA CARRERA...', ['EE. UU. CONTRA', 'CHINA'], imagem=Image.open(P + '/acervo/006.jpg'), estilo='imperial')
t.epico(P + '/thumb_epica_3.jpg', '', '4 ASTRONAUTAS...', ['Y UN ESCUDO', 'DE FUEGO'], imagem=Image.open(P + '/acervo/017.jpg'), estilo='fogo')
print('ok')

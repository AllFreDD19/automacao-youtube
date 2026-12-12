"""Thumbs do Impérios — Qin Shi Huang (foto real dos guerreiros de terracota de fundo)."""
import sys; sys.path.insert(0, '.')
from PIL import Image
from automacao import thumb_impacto as t
P = 'projetos/imperios-qin'
t.epico(P + '/thumb_epica_1.jpg', '', '8.000 SOLDADOS...', ['PARA UN', 'SOLO HOMBRE'], imagem=Image.open(P + '/acervo/005.jpg'), estilo='bronze')
t.epico(P + '/thumb_epica_2.jpg', '', 'LA TUMBA...', ['QUE NADIE', 'SE ATREVE A ABRIR'], imagem=Image.open(P + '/acervo/006.jpg'), estilo='sangue')
t.epico(P + '/thumb_epica_3.jpg', '', 'QUISO SER INMORTAL...', ['Y EL MERCURIO', 'LO MATÓ'], imagem=Image.open(P + '/acervo/014.jpg'), estilo='imperial')
print('ok')

"""Thumbs do Impérios — Haití (fotos reais: Cidadela, terremoto de 2010, Porto Príncipe)."""
import sys; sys.path.insert(0, '.')
from PIL import Image
from automacao import thumb_impacto as t
P = 'projetos/imperios-haiti'
t.epico(P + '/thumb_epica_1.jpg', '', 'VENCIÓ A NAPOLEÓN...', ['Y HOY LO', 'DOMINAN BANDAS'], imagem=Image.open(f'{P}/acervo/006.jpg'), estilo='sangue')
t.epico(P + '/thumb_epica_2.jpg', '', 'PAGÓ POR SER LIBRE...', ['LA DEUDA', 'DE HAITÍ'], imagem=Image.open(f'{P}/acervo/004.jpg'), estilo='bronze')
t.epico(P + '/thumb_epica_3.jpg', '', 'HAITÍ 2026', ['LA GUERRA', 'EXPLICADA'], imagem=Image.open(f'{P}/acervo/001.jpg'), estilo='manchete')
print('ok')

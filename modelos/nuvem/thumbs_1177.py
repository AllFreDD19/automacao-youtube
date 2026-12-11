"""Thumbs do Impérios — 1177 a.C. (estilo épico com FOTO REAL de fundo, uma fonte/cor por opção)."""
import sys; sys.path.insert(0, '.')
from PIL import Image
from automacao import thumb_impacto as t
P = 'projetos/imperios-1177'
t.epico(P + '/thumb_epica_1.jpg', '', '1177 A.C.', ['EL AÑO EN QUE', 'TODO CAYÓ'], imagem=Image.open(P + '/acervo/002.jpg'), estilo='fogo')
t.epico(P + '/thumb_epica_2.jpg', '', 'NINGUNA TIERRA...', ['PUDO RESISTIR'], imagem=Image.open(P + '/acervo/009.jpg'), estilo='bronze')
t.epico(P + '/thumb_epica_3.jpg', '', 'UN MUNDO...', ['QUE CAYÓ', 'ENTERO'], imagem=Image.open(P + '/acervo/022.jpg'), estilo='gelo')
print('ok')

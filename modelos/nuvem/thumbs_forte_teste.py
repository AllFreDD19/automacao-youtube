"""Teste do estilo novo de thumb (thumb_forte) nos vídeos Asiria e 7 combats."""
import sys; sys.path.insert(0, '.')
from PIL import Image
from automacao import thumb_forte as tf
D, AS = 'projetos/disciple-combats', 'projetos/imperios-asiria'
md = lambda n: Image.open(f'{D}/museus_acervo/{n:03d}.jpg')
ma = lambda n: Image.open(f'{AS}/museus_acervo/{n:03d}.jpg')
pose = lambda p: tf.recortar(Image.open(f'modelos_ia/poses_4x/{p}_real.png'))
tf.forte(f'{D}/thumb_forte_1.jpg', md(203), [("ARRÊTE", "branco"), ("DE TE", "branco"), ("BATTRE", "amarelo")], pose('grade1_02'), 'investigacao', 'lado')
tf.forte(f'{D}/thumb_forte_2.jpg', md(159), [("ILS VOLENT", "branco"), ("TA PAIX", "amarelo")], pose('grade3_07'), 'reflexao', 'lado', 'direita')
tf.forte(f'{D}/thumb_forte_3.jpg', md(145), [("LÂCHE", "branco"), ("PRISE", "amarelo")], tf.recortar(md(241)), 'aprendizado', 'lado', 'esquerda')
tf.forte(f'{AS}/thumb_forte_1.jpg', ma(32), [("NADIE", "branco"), ("LLORÓ SU", "branco"), ("CAÍDA", "amarelo")], tf.recortar(ma(85)), 'epico', 'lado')
tf.forte(f'{AS}/thumb_forte_2.jpg', ma(83), [("EL IMPERIO", "branco"), ("DEL TERROR", "amarelo")], None, 'investigacao', 'baixo', foco_x=0.2)
tf.forte(f'{AS}/thumb_forte_3.jpg', ma(121), [("3 MESES", "amarelo"), ("Y CAYÓ", "branco")], tf.recortar(ma(84)), 'epico', 'lado', 'esquerda')
print('ok')

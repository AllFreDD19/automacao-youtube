"""Thumbs do lote 12/12-C do canal coreano (세네카)."""
import sys; sys.path.insert(0, '.')
from canal_coreano.thumb_ko import thumb
A = 'projetos/coreano-acervo-arte/museus_acervo'; F = 'projetos/coreano-acervo-filosofos/museus_acervo'
SE = 'projetos/coreano-seneca'
jobs = [
 (SE+'/thumb_ko_1.jpg', A+'/310.jpg', ['인생은', '*짧지 않다*'], dict(foco=F+'/054.jpg', serie='흔들리지 않는 마음 3 · 세네카', cor='branco')),
 (SE+'/thumb_ko_2.jpg', A+'/157.jpg', ['오래 산 게 아니라', '*오래 있었을 뿐*'], dict(foco=F+'/063.jpg', recortar_foco=False, serie='세네카 · 인생의 짧음에 관하여', cor='noite')),
 (SE+'/thumb_ko_3.jpg', A+'/316.jpg', ['내 시간을', '*훔친 사람*'], dict(serie='세네카 · 시간 도둑', cor='ouro')),
]
for d, f, l, k in jobs:
    if len(sys.argv) > 1 and not any(a in d for a in sys.argv[1:]): continue
    try: thumb(d, f, l, **k); print('ok', d, flush=True)
    except Exception as e: print('ERRO', d, e)

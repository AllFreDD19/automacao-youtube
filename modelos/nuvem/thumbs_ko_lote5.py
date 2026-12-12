"""Thumbs do canal coreano: 잠들기 전 철학 명상 2 — 비교하지 않기."""
import sys; sys.path.insert(0, '.')
from canal_coreano.thumb_ko import thumb
A = 'projetos/coreano-acervo-arte/museus_acervo'
MD = 'projetos/coreano-meditacao-2'
jobs = [
 (MD+'/thumb_ko_1.jpg', MD+'/visuais/cena_064.jpg', ['잠들기 전', '*비교하지 않기*'], dict(serie='밤의 명상 2', cor='noite')),
 (MD+'/thumb_ko_2.jpg', MD+'/visuais/cena_006.jpg', ['달은 하나', '*당신 위에도*'], dict(serie='밤의 명상 2 · 수면 명상', cor='branco')),
 (MD+'/thumb_ko_3.jpg', MD+'/visuais/cena_032.jpg', ['나만 뒤처진 것', '*같은 밤*'], dict(serie='밤의 명상 2', cor='jade')),
]
for d, f, l, k in jobs:
    if len(sys.argv) > 1 and not any(a in d for a in sys.argv[1:]): continue
    try: thumb(d, f, l, **k); print('ok', d, flush=True)
    except Exception as e: print('ERRO', d, e)

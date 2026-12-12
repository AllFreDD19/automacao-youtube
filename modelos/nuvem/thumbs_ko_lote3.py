"""Thumbs do lote de 12/12 do canal coreano (Nietzsche 1, 마흔 1)."""
import sys; sys.path.insert(0, '.')
from canal_coreano.thumb_ko import thumb
A = 'projetos/coreano-acervo-arte/museus_acervo'; F = 'projetos/coreano-acervo-filosofos/museus_acervo'
N = 'projetos/coreano-nietzsche-1'; M = 'projetos/coreano-maheun-1'; N2 = 'projetos/coreano-nietzsche-2'; NY = 'projetos/coreano-nonyeo-1'
jobs = [
 (N+'/thumb_ko_1.jpg', A+'/006.jpg', ['너 자신이', '*되어라*'], dict(foco=N+'/museus_acervo/016.jpg', serie='니체, 나를 넘어서는 법 1부', cor='carmim')),
 (N+'/thumb_ko_2.jpg', A+'/028.jpg', ['낙타, 사자,', '*그리고 아이*'], dict(foco=N+'/museus_acervo/023.jpg', serie='니체 · 세 번의 변신', cor='noite')),
 (N+'/thumb_ko_3.jpg', A+'/136.jpg', ['나를 죽이지 못하는 것은', '*나를 강하게*'], dict(serie='니체, 나를 넘어서는 법 1부', cor='ouro')),
 (N2+'/thumb_ko_1.jpg', A+'/084.jpg', ['이 삶을', '*다시 살겠는가*'], dict(foco=N2+'/museus_acervo/011.jpg', recortar_foco=False, serie='니체, 나를 넘어서는 법 2부', cor='noite')),
 (N2+'/thumb_ko_2.jpg', A+'/028.jpg', ['아모르', '*파티*'], dict(serie='니체 · 운명을 사랑하라', cor='carmim')),
 (N2+'/thumb_ko_3.jpg', A+'/184.jpg', ['가장 무거운', '*질문*'], dict(serie='니체 2부 · 영원회귀', cor='branco')),
 (NY+'/thumb_ko_1.jpg', A+'/200.jpg', ['어른의', '*품격*'], dict(foco=F+'/177.jpg', serie='동양의 지혜 3 · 논어', cor='ouro')),
 (NY+'/thumb_ko_2.jpg', A+'/002.jpg', ['네 마음이', '*내 마음*'], dict(serie='논어 · 헤아림의 한 글자', cor='jade')),
 (NY+'/thumb_ko_3.jpg', A+'/003.jpg', ['같지 않아도', '*어울린다*'], dict(serie='논어 · 화이부동', cor='carmim')),
 (M+'/thumb_ko_1.jpg', M+'/museus_acervo/024.jpg', ['왜 마흔은', '*아픈가*'], dict(foco=F+'/177.jpg', serie='마흔의 철학 1', cor='ouro')),
 (M+'/thumb_ko_2.jpg', A+'/058.jpg', ['불혹은', '*숙제다*'], dict(serie='마흔의 철학 1 · 공자', cor='branco')),
 (M+'/thumb_ko_3.jpg', M+'/museus_acervo/019.jpg', ['인생의', '*오후*'], dict(serie='마흔의 철학 1 · 카를 융', cor='carmim')),
]
for d, f, l, k in jobs:
    if len(sys.argv) > 1 and not any(a in d for a in sys.argv[1:]): continue
    try: thumb(d, f, l, **k); print('ok', d, flush=True)
    except Exception as e: print('ERRO', d, e)

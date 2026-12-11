"""Thumbs do lote de 11/12 do canal coreano (meditação 1 e Epicteto). Sem foco recortado (rembg pesa com o gerador local)."""
import sys; sys.path.insert(0, '.')
from canal_coreano.thumb_ko import thumb
A = 'projetos/coreano-acervo-arte/museus_acervo'
MD = 'projetos/coreano-meditacao-1'; EP = 'projetos/coreano-epicteto'
jobs = [
 (MD+'/thumb_ko_1.jpg', A+'/084.jpg', ['잠들기 전', '*내려놓기*'], dict(serie='밤의 명상 1', cor='noite')),
 (MD+'/thumb_ko_2.jpg', A+'/184.jpg', ['생각은 구름', '*당신은 하늘*'], dict(serie='밤의 명상 1 · 수면 명상', cor='jade')),
 (MD+'/thumb_ko_3.jpg', A+'/178.jpg', ['오늘 하루도', '*수고했어요*'], dict(serie='밤의 명상 1', cor='branco')),
 (EP+'/thumb_ko_1.jpg', A+'/058.jpg', ['바람은', '*바람의 일*'], dict(serie='흔들리지 않는 마음 2 · 에픽테토스', cor='ouro')),
 (EP+'/thumb_ko_2.jpg', A+'/028.jpg', ['잃었다 말고', '*돌려주었다*'], dict(serie='에픽테토스의 한 마디', cor='carmim')),
 (EP+'/thumb_ko_3.jpg', A+'/006.jpg', ['노예가 가르친', '*자유*'], dict(serie='흔들리지 않는 마음 2', cor='noite')),
]
for d, f, l, k in jobs:
    try: thumb(d, f, l, **k); print('ok', d)
    except Exception as e: print('ERRO', d, e)

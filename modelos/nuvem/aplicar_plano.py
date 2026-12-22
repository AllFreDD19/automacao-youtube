import json, sys, importlib.util
pasta, plano = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location("p", plano); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
r = json.load(open(f'{pasta}/roteiro.json'))
assert len(r['cenas']) == len(m.P), (len(r['cenas']), len(m.P))
import re
for c in r['cenas']:
    p = m.P[c['id']]
    # cena que já tem foto real (usar/museus/Commons) fica com a foto: antes o plano a apagava (Nietzsche, 2026-11-29)
    if re.search(r'(_[rmwd]\.jpg|_v\.mp4)$', c.get('visual_arquivo', '')):
        if p[0] == 'a' and len(p) > 3:
            c['texto_tela'] = p[3]
        continue
    for k in ('visual','prompt_animacao','efeito','texto_tela','busca_wiki','busca_stock','busca_segura'): c.pop(k, None)
    if p[0] == 'd':  # imagem limpa do Disciple (biblioteca/disciple/limpas)
        import shutil, os
        os.makedirs(f'{pasta}/visuais', exist_ok=True)
        dest = f"visuais/cena_{c['id']:03d}_d.jpg"
        shutil.copy(f"/home/user/automacao-youtube/biblioteca/disciple/limpas/{p[1]}", f'{pasta}/{dest}')
        c.update(visual='stock', visual_arquivo=dest, visual_tipo='imagem')
        if len(p) > 2: c['texto_tela'] = p[2]
    elif p[0] == 'a':
        c.update(visual='animacao', prompt_animacao=p[1], efeito=p[2])
        if len(p) > 3: c['texto_tela'] = p[3]
    else:
        c.update(visual='stock', busca_wiki=p[1], busca_stock=p[2], busca_segura=p[2].split()[-1])
        if len(p) > 3: c['texto_tela'] = p[3]
if getattr(m, 'EPOCA', None):  # época do vídeo para as animações (animacao.EPOCAS): antiga, medieval, moderna, seculo20
    r['epoca'] = m.EPOCA
json.dump(r, open(f'{pasta}/roteiro.json','w'), ensure_ascii=False, indent=1)
print(pasta, sum(c['visual']=='animacao' for c in r['cenas']), 'anim', sum(c['visual']=='stock' for c in r['cenas']), 'fotos', sum('texto_tela' in c for c in r['cenas']), 'textos')
